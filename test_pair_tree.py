"""Replay physical OR paths without using search or contraction lemmas."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from unittest import TestCase


def assignments(live, k, pools):
    for group in combinations([1 << j for j in range(26) if live >> j & 1], k):
        x = sum(group)
        if all(q & x for q in pools):
            yield x


def tree(name, live, k, pools, height, size):
    tokens = iter(map(int, Path(__file__).with_name(name).read_text().split()))

    def visit(xs, h):
        q = next(tokens)
        if q == 0:
            if len(xs) != 1:
                raise ValueError("Leaf does not identify exactly one assignment")
            return None
        if h <= 0 or q < 0 or q & ~live:
            raise ValueError("Invalid test or excessive depth")
        return (q, visit([x for x in xs if not x & q], h-1),
                visit([x for x in xs if x & q], h-1))

    xs = list(assignments(live, k, pools))
    result = visit(xs, height)
    if len(xs) != size or next(tokens, None) is not None:
        raise ValueError("Incorrect size or trailing tokens")
    return result


def route(t, x):
    path = ''
    while t:
        hit = bool(t[0] & x)
        path += 'H' if hit else 'M'
        t = t[1+hit]
    return path


all_bits = (1 << 26)-1
pools = (7, 28, 224, 1792, 14336, 114688)
four = 1966080
fresh = 2097152
rest = all_bits ^ four ^ 224 ^ fresh
other = (7, 28, 1792, 14336, 114688)


def miss_policy():
    seven = tree('pair_10260.txt', rest | 128, 7, other, 14, 10260)
    six = tree('pair_3213.txt', rest | 128 | fresh, 6, other, 12, 3213)

    def solve(x):
        base = x & rest
        if not x & (32 | fresh):
            bit = bool(x & 64)
            return ('MH' if bit else 'MM') + route(seven, base | (x & 128 if bit else 0))
        if not x & 192:
            return 'HM' + route(seven, base | (128 if x & fresh else 0))
        a, b = bool(x & 32), bool(x & 64)
        reduced = base | (x & fresh if a else 0) | (x & 128 if b else 0)
        return 'HH' + ('H' if a else 'M') + ('H' if b else 'M') + route(six, reduced)

    return solve


class PairTree(TestCase):
    def test_miss(self):
        solve = miss_policy()
        paths = Counter(solve(x) for x in assignments(all_bits ^ four, 8, pools))
        self.assertEqual((len(paths), max(paths.values()), max(map(len, paths))),
                         (39555, 1, 16))
        self.assertEqual(Counter(p[:2] for p in paths),
                         dict(MM=7884, MH=10260, HM=10260, HH=11151))


def hit_policy():
    live = all_bits ^ 33 ^ 64
    miss = tree('ac_11664.txt', live, 7, (6, 28, *other[2:], four), 14, 11664)
    hit = tree('ac_25488.txt', all_bits, 8, (*pools, four, 33), 15, 25488)

    def solve(x):
        if x & 33:
            return 'H' + route(hit, x)
        if x & 64:
            return 'MH' + route(miss, x & live)
        return 'MM' + route(miss, x & live & ~128)

    return solve


class EntireFamily(TestCase):
    def test_six_hits(self):
        hit, miss = hit_policy(), miss_policy()
        paths = Counter(('H' + hit(x) if x & four else 'M' + miss(x))
                        for x in assignments(all_bits, 8, pools))
        self.assertEqual((len(paths), max(paths.values()), max(map(len, paths))),
                         (86805, 1, 17))
        self.assertEqual(Counter(p[:2] for p in paths),
                         dict(MM=18144, MH=21411, HM=21762, HH=25488))
