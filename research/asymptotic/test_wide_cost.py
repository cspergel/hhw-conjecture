"""Finite checks for WIDE_COST.md."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from unittest import TestCase

from test_wide_timing import mass, K


def multiply(row, poly):
    result = [0]*(len(row)+len(poly)-1)
    for i, x in enumerate(row):
        for j, y in enumerate(poly):
            result[i+j] += x*y
    return result


class WideCost(TestCase):
    def test_constants(self):
        self.assertGreater(Q(3, 2)**50, 2**29)
        y = Q(725, 1000)
        self.assertGreater(y+Q(45,100)*y**2+Q(12,100)*y**3, 1)
        a = Q(58, 100)
        self.assertEqual(a, 8*y/10)
        self.assertGreater(a, Q(8, 14))
        self.assertGreater(a-Q(8, 28), Q(2, 7))

    def test_coefficients(self):
        upper = true = [1]
        for b in range(1, 51):
            upper = multiply(K[0], upper)
            true = multiply((3, 3, 1), true)
            for r, c in enumerate(upper):
                self.assertLessEqual(3**b*c, 4**r*true[r])
                # mass uses the upward-rounded K0 discount.
                self.assertLessEqual(mass(b, r), Q(562, 1000)**b*c)
                if r <= b:
                    self.assertGreaterEqual(true[r], 3)

    def test_shifts(self):
        for b in range(1, 24):
            for r in range(b+1):
                base = comb(4*b, r)
                for w in (1, 3, 10, 14, 28, 100):
                    total = sum(comb(w, j)*comb(4*b-j, r-j)
                                for j in range(min(w, r)+1))
                    if w >= 10:
                        y = Q(w*max(0,r-2), 4*b)
                        self.assertGreaterEqual(total, base*(1+y+Q(45,100)*y**2+Q(12,100)*y**3))
                    self.assertGreaterEqual(total*4*b, base*(4*b+w*r))

    def test_families(self):
        # By relabeling take the tested items first. Enumerate
        # up to two exterior clauses, allowing intersections.
        seen = set()
        for n in range(1, 6):
            for count in range(3):
                for rows in combinations(range(1, 1 << n), count):
                    words = [x for x in range(1 << n) if all(x&q for q in rows)]
                    for b in range(1, 4):
                        for k in range(b, 2*b+n+1):
                            histogram = [0]*(b+1)
                            for x in words:
                                r = k-b-x.bit_count()
                                if 0 <= r <= b:
                                    histogram[r] += 1
                            for w in range(1, n+1):
                                miss = [0]*(b+1)
                                for x in words:
                                    r = k-b-x.bit_count()
                                    if 0 <= r <= b and x % (1 << w) == 0:
                                        miss[r] += 1
                                if not any(miss):
                                    continue
                                key = b, w, tuple(histogram), tuple(miss)
                                if key in seen:
                                    continue
                                seen.add(key)
                                z = sum(v*mass(b,r) for r,v in enumerate(histogram))
                                weights = [v*mass(b,r) for r,v in enumerate(miss)]
                                lower = sum(v*sum(Q(comb(w,j)*comb(r,j),comb(4*b,j))
                                                  for j in range(r+1))
                                            for r,v in enumerate(weights))
                                self.assertGreaterEqual(z, lower)
                                if 2*sum(weights) >= z:
                                    moment = sum(r*v for r,v in enumerate(weights))
                                    self.assertLessEqual(w*moment, 4*b*sum(weights))
        self.assertGreater(len(seen), 100)
