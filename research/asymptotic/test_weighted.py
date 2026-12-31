"""Finite checks for WEIGHTED_MIN and POOL_GROWTH."""
from itertools import combinations, product
from unittest import TestCase
from test_two_base import direct


class Weighted(TestCase):
    def test_costs(self):
        # Scale by 2000. B is bounded by its limiting endpoints.
        a = 798
        A = 4000+a
        self.assertGreater(3125**1000, 256**1000 * 2**3601)
        for B in (599, 600, 601):
            self.assertLessEqual(A+4*B, 7202)
            self.assertEqual(-4000+A-a, 0)
            self.assertLess(2*a, 2000)
            self.assertLessEqual(2*B+a, 2000)
            self.assertLessEqual(4*B+2*a, 4000)
            if B == 601:
                continue  # the proof uses e strictly positive
            eta = 2000-3*B
            def floor_at(r):
                return min(a, eta*(r//3))
            self.assertLess(3*a-2000, floor_at(6))
            self.assertLess(3*a-3*B, floor_at(9))
            D = 4*a-2000
            self.assertLess(D+2*B-2000, floor_at(6))
            self.assertLess(D+a, 2000)
            self.assertLess(D-B, floor_at(9))
            self.assertLess(D+a+B-2000, floor_at(9))
            self.assertLess(D+a-2*B, floor_at(12))
            self.assertLess(D+2*a-2000, floor_at(12))

    def test_two_good_examples(self):
        # Ordinary k=2 on n=9,10,11 items, then single-pool problems.
        for n, h in [(9, 6), (10, 6), (11, 7)]:
            self.assertTrue(direct(n, (), h, h))
            self.assertFalse(direct(n, (), h-1, h-1))
        for r in (3, 4):
            self.assertTrue(direct(9, (r,), 7, 7))
            self.assertTrue(direct(11, (r+1,), 8, 8))
        for g in range(4, 101):
            for r in range(3, g+3):
                self.assertGreater(r*(2*g+3-r), 4*r)

    def test_halving(self):
        # Positive four-pool, including multiple defectives.
        for mask in range(1, 16):
            pair = 3 if mask & 3 else 12
            first = pair & -pair
            selected = first if mask & first else pair ^ first
            self.assertTrue(selected & mask)
        for sizes in [(5,), (4, 3), (3, 3, 3)]:
            r = sizes[0]
            self.assertEqual(sum(t-2 for t in sizes+(4,)), 5)
            self.assertGreaterEqual(2*r-2+sum(t-2 for t in sizes[1:]), 6)
            n = sum(sizes)+r
            left, right = set(range(r)), set(range(r, 2*r))
            other = []
            j = 2*r
            for t in sizes[1:]:
                other.append(set(range(j, j+t)))
                j += t
            for weight in range(len(sizes), n+1):
                for v in combinations(range(n), weight):
                    w = set(v)
                    if not w & (left | right) or not all(w & p for p in other):
                        continue
                    if not w & left:
                        w = {i-r if i in right else i for i in w}
                    self.assertEqual(len(w), weight)
                    self.assertTrue(w & left and all(w & p for p in other))

    def test_rise_spacing(self):
        for n in range(2, 15):
            for row in product((0, 1), repeat=n):
                at = [i for i, b in enumerate(row) if b]
                gaps = [j-i for i, j in zip(at, at[1:])]
                if 1 in gaps or any(gaps[i:i+3] == [2]*3 for i in range(len(gaps))):
                    continue
                self.assertTrue(all(sum(gaps[i:i+3]) >= 7
                                    for i in range(len(gaps)-2)))
                self.assertLessEqual(7*len(at), 3*n+7)
