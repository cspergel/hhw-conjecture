"""Exact wing fibers and dual charges in REUSE_WING_SPLIT.md."""
from unittest import TestCase
from fractions import Fraction as F
from test_reuse_gate import zero, c, v, r
from test_reuse_overlap import p, t
from test_reuse_witness import law, m, s


class WingSplit(TestCase):
    def test_local(self):
        self.assertEqual(zero(law, 4), m[2])
        for b in (0, 4):
            native = {i: w for i, w in law.items() if i & 4 == b}
            forced = {i: w for i, w in native.items() if i & 2}
            self.assertEqual(zero(native, 2), s if b else v)
            self.assertEqual(zero(native, 8), c if b else v)
            self.assertEqual(zero(forced, 2), 0)
            self.assertEqual(zero(forced, 8), c)

    def test_charge(self):
        self.assertTrue(c < r < v < s)
        f, g = (v-r)/(r-c), s/r-1
        self.assertGreater(f, v/r-1)
        self.assertGreater(g, -1)
        w0, w1 = ((1-p)*x-p for x in (f, g))
        self.assertTrue(w0 > w1 > 0)
        self.assertLess(2*(1-r/s**2), p)
        k = p-(1-r)*(m[2]*w0+(1-m[2])*w1)
        self.assertTrue(0 < k < min(p, r/s-r, t-r))
        self.assertLess(p/(r+k), F('.191423'))
