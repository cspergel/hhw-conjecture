"""Finite checks for RECORDS and EXCESS_BOUND. Synthetic costs are not M."""
import unittest
from math import comb, factorial, prod
from fractions import Fraction
from itertools import combinations_with_replacement


def cost(d, g, c=620, C=1):
    if not d or not g:
        return 0
    if d == 1:
        return g.bit_length()
    s, u = divmod(c*g - 1200*d, 1000)
    s -= C
    z = 1 if s == 0 and u >= 800 else s
    return min(d+g-1-max(0, z),
               min((j+1)*d+(g >> j)-1 for j in range(1, g.bit_length()+1)))


class Checks(unittest.TestCase):
    def test_rules(self):
        for c, C in [(620, 1), (601, 1), (617, 3)]:
            prev = [0]*603
            for d in range(1, 201):
                row = [cost(d, g, c, C) for g in range(603)]
                self.assertEqual(row[1], d)
                for g in range(1, 601):
                    t = row[g]
                    self.assertLessEqual(comb(d+g, d), 1 << t)
                    self.assertLessEqual(prev[g+1], t)
                    self.assertIn(row[g+1]-t, (0, 1))
                    self.assertLessEqual(t, d+g-1-(g > 2*d))
                    if g >= 2:
                        self.assertLessEqual(t, max(1+row[g-2], 2+prev[g]))
                    if t < d+g-1:
                        self.assertLessEqual(prev[g], t-2)
                        self.assertLessEqual(row[g+2], t+1)
                    for j in range(1, g.bit_length()+2):
                        self.assertLessEqual(t, (j+1)*d+(g >> j)-1)
                prev = row

    def test_records(self):
        peak = -1000
        for d in range(1, 10001):
            t = cost(d, 2*d)
            s = 3*d-1-t
            value = 100*s-3*d
            if value > peak and d >= 2500:
                L = 3*d//200
                N = 1+3*L//100
                I = N+L-1
                H = 2*(N+L)
                self.assertTrue(s >= L+1 and d >= H+2 and N >= 2)
                self.assertGreater(cost(d-I, 2*d-2*L), t-2*I-L)
                self.assertLess(cost(d-H, 2*d), t-2*H)
            if d == 10000:
                self.assertGreater(value, peak)
                self.assertEqual((s, L, N, I), (399, 150, 5, 154))
            peak = max(value, peak)

    def test_designations(self):
        for q in range(1, 5):
            for sizes in combinations_with_replacement(range(3, 9), q):
                for free in (0, 1, 7):
                    n = sum(sizes)+free-q
                    for k in range(1, n):
                        count = sum((-1)**mask.bit_count()*comb(
                            n+q-sum(r for i, r in enumerate(sizes) if mask >> i & 1),
                            k+q) for mask in range(1 << q))
                        lower = prod(Fraction(n*r, 2*(n+k*(r-1))) for r in sizes)
                        self.assertGreaterEqual(count, lower*(1 << q)*comb(n, k))
                        E = sum(r-2 for r in sizes)
                        if n >= 6*k and E >= 20:
                            self.assertGreaterEqual(lower, Fraction(E+2, 2*(k+1)))

    def test_batches(self):
        for k in range(1, 51):
            for g in range(k, 1001):
                j = (g//k).bit_length()-1
                h = k*(1+j)+(g >> j)
                self.assertLessEqual((1 << h)*k**k,
                                     factorial(k)*4**k*comb(k+g, k))
