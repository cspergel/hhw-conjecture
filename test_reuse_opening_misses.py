"""Exact dual checks for REUSE_OPENING_MISSES.md."""
from fractions import Fraction as F
from unittest import TestCase

from test_reuse_gate import c, v
from test_reuse_pendant import alpha, beta, r, t
from test_reuse_witness import lo, m, s

p = F('.128909')


class OpeningMisses(TestCase):
    def test_pendant(self):
        # One unit of D needs at least lam opening misses.
        lam = m[8]/(1-m[8])
        self.assertEqual(lam*(1-m[8]), m[8])
        self.assertTrue(0 < p < beta < 1)
        j = m[2]**2 * (1-p)/(1-beta)
        self.assertGreater(1-j-p*lam, 0)
        self.assertLess(j-lo[2]-2*p + alpha*(1-j-p*lam), 0)

    def test_combined(self):
        f, g = (v-r)/(r-c), s/r-1
        w0, w1 = ((1-p)*x-p for x in (f, g))
        self.assertTrue(w0 > w1 > 0)
        self.assertLess(2*(1-r/s**2), p)
        k = p-(1-r)*(m[2]*w0+(1-m[2])*w1)
        self.assertTrue(0 < k < min(p, r/s-r, t-r))
        self.assertLess(p/(r+k), F('.179794'))
