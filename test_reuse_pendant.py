"""Rational checks for the conditional pendant bounds in REUSE_PENDANT.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_reuse_witness import law, lo, m, s, z

r, t = lo[2]/m[2], lo[8]/m[8]
alpha, beta = F('.672061'), F('.245971')


def fiber(wing_zero, source):
    weights = {i:w for i,w in law.items()
               if (not wing_zero or not i & 4) and (source or i & 8)}
    return {bit:sum(w for i,w in weights.items() if not i & bit)
            /sum(weights.values()) for bit in (1, 2, 4, 8)}


class Pendant(TestCase):
    def test_first(self):
        f, g = fiber(False, 1), fiber(False, 0)
        self.assertEqual(f[2], m[2])
        self.assertEqual(round(f[1], 5), F('.21804'))
        self.assertEqual(g[1], g[2])
        self.assertEqual(g[4], g[2])
        self.assertLess(max(f[1], g[1], f[8], g[8]), r)
        self.assertLess(max(f[2], g[2]), t)
        self.assertLess(g[2], r)
        self.assertLess((f[2]-r)/(f[2]-g[2]), alpha)
        self.assertLess(s**3, r)

    def test_next(self):
        f, g = fiber(True, 1), fiber(True, 0)
        self.assertLess(max(f[1], g[1]), r)
        self.assertEqual(round(f[1], 5), F('.13351'))
        self.assertEqual(g[2], 1/(2+z))
        self.assertEqual(f[2], f[8])
        for bit in (2, 8):
            self.assertLess(g[bit], r)
            self.assertLess((f[bit]-r)/(f[bit]-g[bit]), beta)
        for cleared in (False, True):
            p = 1-fiber(cleared, 1)[8]
            self.assertLess(p/(p+z), r)

    def test_rates(self):
        k = m[2]**2/(1-beta)
        self.assertLess(k, 1)
        h = alpha-lo[2]+k*(1-alpha)
        self.assertLess(h, F('.437288'))
        self.assertLess(h/r, F('.68424'))
        self.assertLess(h/t, F('.59162'))
        self.assertLess(h*(1-lo[8])/r, F('.36402'))

    def test_combined_supply(self):
        # First wing mark in a pendant interval, counted on a hit only.
        p = m[2]
        self.assertLess(F('.672061')-lo[2]+p*p*(1-F('.672061')), F('.380167'))
        self.assertLess(p*s, r)
        self.assertLess(s*s, t)
        self.assertLess(2*(1-r/(s*s)), F('.380167'))
        self.assertLess(1-t/s, F('.087163'))
        self.assertLess(fiber(True,1)[8], t)
        a = F('.24598')*(1-lo[2])
        b = F('.437288')*(1-lo[8])
        d = F('.380167')
        self.assertLess(a, b)
        self.assertLess(b*d/(b+d)/r, F('.22583'))
