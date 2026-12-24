"""Check the 27-item certificate using only the Python standard library."""
from array import array
from collections import Counter
import gzip
from itertools import combinations
from math import comb
from pathlib import Path
import sys
from unittest import TestCase


def verify(words, inputs, n, height):
    tokens = iter(words)
    hist = Counter()

    def visit(xs, depth):
        q = next(tokens, None)
        if q is None or not 0 <= q < (1 << n):
            raise ValueError("Missing or invalid mask")
        if not q:
            if len(xs) != 1:
                raise ValueError("Leaf must identify exactly one input")
            hist[depth] += 1
            return
        if depth >= height:
            raise ValueError("Excess depth")
        zeros, ones = [], []
        for x in xs:
            (ones if q & x else zeros).append(x)
        if not zeros or not ones:
            raise ValueError("Redundant query")
        visit(zeros, depth+1)
        visit(ones, depth+1)

    visit(inputs, 0)
    if next(tokens, None) is not None:
        raise ValueError("Trailing data")
    return hist


def certificate():
    data = gzip.decompress(Path(__file__).with_name('hhw_927.bin.gz').read_bytes())
    words = array('I')
    if words.itemsize != 4:
        raise ValueError("Requires 32-bit unsigned int")
    words.frombytes(data)
    if sys.byteorder != 'little':
        words.byteswap()
    xs = [sum(1 << i for i in group) for group in combinations(range(27), 9)]
    return verify(words, xs, 27, 25)


class Certificate(TestCase):
    def test_all_inputs(self):
        hist = certificate()
        self.assertEqual(sum(hist.values()), comb(27, 9))
        self.assertEqual(hist[25], 1936672)
        self.assertEqual(sum(c << (25-d) for d, c in hist.items()), 1 << 25)

    def test_invalid_trees(self):
        for bad in ([], [0], [4, 0, 0], [3, 0, 0], [1, 0], [1, 0, 0, 0]):
            with self.assertRaises(ValueError):
                verify(bad, [1, 2], 2, 1)
        with self.assertRaises(ValueError):
            verify([1, 0, 0], [1, 2], 2, 0)


if __name__ == '__main__':
    counts = certificate()
    print(sorted(counts.items()))
    print('Verified', sum(counts.values()), 'inputs, maximum depth', max(counts))
