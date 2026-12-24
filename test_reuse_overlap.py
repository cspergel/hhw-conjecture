"""Exact dual inequalities for REUSE_OVERLAP.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_reuse_witness import lo, m, s

r, t = lo[2]/m[2], lo[8]/m[8]
b, beta = F('.24598'), F('.245971')
p = F('.140521')
h, d = F('.437288'), F('.380167')
a = b*(1-r)/(1-b)
c = b-F('.02525')
k = p-(1-p/b)*a


class Overlap(TestCase):
    def test_return_contact(self):
        self.assertLess(m[2]*s, r)
        self.assertLess(s**3, r)
        self.assertLess(1-r/s**2, b-c)
        self.assertLess(2*(1-r/s**2), b)

    def test_pendant_mix(self):
        self.assertTrue(0 < p/beta < 1)
        self.assertLess((1-p/beta)*h+(p/beta)*d, p*(1+1/(1-lo[8])))

    def test_wing_mix(self):
        self.assertTrue(0 < p/b < 1)
        self.assertTrue(0 < k < p*c/b)
        self.assertLess(k, t-r)
        self.assertLess(p/(r+k), F('.192723'))

    def test_shared_charge(self):
        self.assertLess(s*s, t)
        self.assertLess(s**3, r)
        self.assertLess(m[2]*s, r)
        self.assertGreater(r/s-r, F('.15018'))
        self.assertLess(k, min(p, r/s-r, t-r))
