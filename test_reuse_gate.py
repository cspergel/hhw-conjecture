"""Exact local and rate checks for REUSE_GATE.md."""
from fractions import Fraction as F
from unittest import TestCase

from test_reuse_witness import law, lo, m, s, z


def zero(weights, bit):
    return sum(w for i, w in weights.items() if not i & bit)/sum(weights.values())


r = lo[2]/m[2]
v = zero({i:w for i,w in law.items() if not i & 4}, 8)
c = 1/(2+z)
caps = {1:(c,c), 2:(s,0), 8:(v,c)}  # source one, source zero


class Gate(TestCase):
    def test_fibers(self):
        for bit, bounds in caps.items():
            for u, bound in zip((1, 0), bounds):
                fibers = [{i:w for i,w in law.items()
                           if (i & 4) == b and (u or i & 2)} for b in (0, 4)]
                self.assertEqual(max(zero(f, bit) for f in fibers), bound)

    def test_rates(self):
        self.assertLess(c, r)
        self.assertLess(lo[2]/m[2], lo[8]/m[8])
        self.assertLess(s**3, r)
        a = 1-r/s
        y = (v-r)/(v-c)
        self.assertTrue(a < F('.21073') < y < F('.24598'))
        self.assertLess(F('.24598')/r, F('.38490'))
        self.assertLess(F('.24598')/(1-F('.24598'))*(1-r)/r, F('.18424'))

    def test_frozen_exterior(self):
        for q in (r, F(1)):
            for b in (0, 4):
                weights = {i:w*(1 if i & 2 else 1-q)
                           for i,w in law.items() if (i & 4) == b}
                for bit in caps:
                    self.assertLess(zero(weights, bit), F('.614'))
        self.assertLess(F('.614'), r)
        # A wing conditioned only on b has a smaller upper bound.
        p = max(1-zero({i:w for i,w in law.items() if i & 4 == b},2)
                for b in (0,4))
        self.assertLess(p/(p+z),r)
