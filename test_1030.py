"""Check every 18-good base case directly from the 30-item physical tree."""
from array import array
from gzip import open as gzopen
from itertools import combinations
from math import comb
from pathlib import Path
import sys
from unittest import TestCase

from test_927 import verify
from test_lower_927 import excluded


class Boundary(TestCase):
    def test_strip(self):
        with gzopen(Path(__file__).with_name('hhw_1030.bin.gz'), 'rb') as f:
            w = array('I')
            self.assertEqual(w.itemsize, 4)
            w.fromfile(f, 2*comb(30, 10)-1)
            self.assertEqual(f.read(1), b'')
        if sys.byteorder != 'little':
            w.byteswap()
        view = memoryview(w)
        i = 0
        # First j pairs and their first members hit. The remaining items
        # are j,...,29, with k=10-j defectives. Take the next pair miss.
        for j in range(10):
            k = 10-j
            self.assertEqual(w[i], 3 << j)
            size = comb(k+18, k)
            singleton = i + 2*size
            self.assertEqual(w[singleton], 1 << j)
            xs = [sum(group) for group in combinations(
                [1 << b for b in range(j+2, 30)], k)]
            depths = verify(view[i+1:singleton], xs, 30, 2*k+7)
            self.assertEqual(sum(depths.values()), size)
            print(f'({k},{k+18})  {size} inputs  depth {max(depths)}', flush=True)
            del xs
            # Singleton miss fixes the partner, leaving k-1 among k+18.
            i = singleton + 2*comb(k+18, k-1)
        self.assertEqual(i, len(w)-1)
        self.assertEqual(w[i], 0)

    def test_lower(self):
        self.assertTrue(excluded(29, 10, (), 26, 10))
        self.assertTrue(excluded(28, 8, (), 23, 11))
