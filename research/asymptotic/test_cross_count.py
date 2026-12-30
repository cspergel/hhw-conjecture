"""Coefficient and overlap checks for CROSS_COUNT.md."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from unittest import TestCase


def poly(pairs, edges):
    # Edge endpoint i in 0..2*pairs-1, pair j occupies 2*j and 2*j+1.
    out = [0]*(pairs+1)
    for state in product((1,2,3), repeat=pairs):
        mask = sum(x<<(2*j) for j,x in enumerate(state))
        if all(mask & ((1<<a)|(1<<b)) for a,b in edges):
            out[state.count(3)] += 1
    return out


def power(n):
    a = [1]
    for _ in range(n):
        a = [3*x+4*y+z for x,y,z in zip(a+[0,0],[0]+a+[0],[0,0]+a)]
    return a


class CrossCount(TestCase):
    def test_matching_minimum(self):
        for k in range(1,4):
            pairs = range(0,4*k,2)
            for edges in combinations_with_replacement(list(combinations(pairs,2)),k):
                got = poly(2*k,edges)
                self.assertTrue(all(a>=b for a,b in zip(got,power(k))),edges)
        # Using opposite endpoints of the same pair can beat the matching.
        self.assertLess(poly(4,[(0,2),(1,4)])[0],power(2)[0])

    def test_constants(self):
        self.assertEqual(power(13)[4],4427218458)
        self.assertGreater(4427218458, 2**32)
        self.assertGreater(4427218458**23, 2**(32*23+1))
        self.assertEqual(sum(power(21)[i]*comb(8,8-i) for i in range(9)),
                         358203351925122174)
        self.assertGreater(358203351925122174**4, 2**(58*4+1))

    def test_conflicts(self):
        self.assertGreater(power(125)[35]*2**5, 2**324)
        # Force pair zero double in every signed two-edge conflict.
        for a,b in product(range(2,8), repeat=2):
            edges = [(0,a),(1,b)]
            lower = [0,6,11,6,1]  # z(2+z)(3+4z+z^2)
            self.assertTrue(all(x>=y for x,y in zip(poly(4,edges),lower)))

    def test_small_cancellation(self):
        family = [v for v in range(512) if v.bit_count()==3 and v&3 and v&12]
        self.assertEqual(len(family),24)
        self.assertEqual(sum(bool(v&10) for v in family),19)

    def test_projection(self):
        # All restrictions on three orientations, with exterior of size 4.
        # Lift words by adding doubles and removing the same number outside.
        for code in range(1,256):
            A = [a for a in range(8) if code>>a&1]
            for d in range(5):
                pred = sum(len({a & ~j for a in A})*comb(4,d-j.bit_count())
                           for j in range(8) if j.bit_count()<=d)
                masks = [sum(1<<(2*i+((a>>i)&1)) for i in range(3)) for a in A]
                actual = sum(comb(4,3+d-x.bit_count()) for x in range(64)
                             if 0 <= 3+d-x.bit_count() <= 4 and
                             any(x&m == m for m in masks))
                self.assertEqual(pred,actual)
