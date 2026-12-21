"""Checks for MOMENT.md. The obstruction uses convexity, not tree search."""
from math import log, log2
from unittest import TestCase
from test_batch import p, q, m, nu, r, t, a, low, high, f, B

c = m*r/t
u = low*m*r
g = 1-nu
h = p*p/(1-q**3)
e = (p*p+p*q*g)/(p*p+2*p*q*g+q*q*h)


def full(j, v):
    y = t**j*(v+(1-v)*e**j)
    return f(y)+j*(y*f(c)-a+u*(v+(1-v)*e)), y


class MomentTests(TestCase):
    def test_intervals(self):
        for k,L,start,end,eps in [(4, low, 0, 550, .01), (6, high, 550, 730, .002)]:
            self.assertGreater(low, L*q**(k-2))
            C = k*B(L)-1-k*L*c
            R = k*low if k==4 else k*L*(1-c)
            self.assertGreater(low*(1-c), (high-low)*c)
            self.assertGreater((high-low)*(1-c), low*c)
            transfer = log(2)*R**2/(8*2600)
            for i in range(start, end):
                y = ((i+1)/1000)**k+eps
                self.assertLess(log2(y/(1-y))+C, 0)
                margin = f(y)+C*y+k*low*c*i/1000-k*a
                self.assertGreater(margin, transfer-(.00495 if k==6 else 0))
            self.assertGreater(margin, 0)

    def test_continuation(self):
        for v in (.55, 1):
            for j in range(1,12):
                F,y = full(j,v)
                self.assertLess(F, .38 if j==1 else .27 if j==2 else .24)
                self.assertLess(F-.62*y, .24)
                if v == .55:
                    loss = .76 if j<=4 else .73 if j==5 else .62 if j==6 else 0
                    self.assertLess(F-loss*y, -.007)
        self.assertLess(1+12*(t**12*f(c)-a+u), -.007)

    def test_switch(self):
        for n in (7, 12, 37):
            s = e**n*.45/(.55+.45*e**n)
            self.assertAlmostEqual((1-s)*e**n/(s+(1-s)*e**n), .55)
        # Six unpadded members do not give the same obstruction.
        self.assertGreater(full(6,.55)[0], .014)

    def test_excess_identity(self):
        # Exterior weight of the baseline and additional mask-compatible sets.
        for base, extra in [(1,0),(0,1),(.27,.31)]:
            Z = p*(base+extra)*m
            X = p*(base+extra)*nu+q*g*base*q
            self.assertAlmostEqual(Z-c*X, p*(m-c*nu)*extra)
