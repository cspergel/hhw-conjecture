"""Scalar checks for ROOT.md and small independent checks of its restrictions."""
import math
from itertools import combinations
from unittest import TestCase
from test_batch import p, q, nu, m, a, low, f, B

v = p/(2-p)
h = q*(1-nu)
c = p/(h+p*(nu-h))
price = a-.00495/6-.00038/2
A = price+B(low*m*c-price)
slope = v+low*m/nu-A
target = -math.log2(2*(1-q**3))


def F(x):
    return f(x)+A-low*m+slope*x


class RootTests(TestCase):
    def test_window(self):
        x = 1/(1+2**slope)
        self.assertTrue(.36795<x<.47536)
        self.assertGreater(min(F(.36795), F(.47536)), target)
        self.assertAlmostEqual(F(x), .07920982864, places=9)
        self.assertGreater(f(.1)-low*m, .208)
        self.assertAlmostEqual(F(nu*q), .08949861921, places=9)
        self.assertGreater(F(nu**2), .09331)
        self.assertLess(F(x), target)

    def test_second_optimization(self):
        for i in range(10,101):
            x = i/100
            for y in [j/100 for j in range(101)]+[1/(1+2**(low*m*c-price))]:
                charge = (f(x)+v*x+(1-x)*(f(y)+price*(1-y))
                          -low*m*(1-x/nu-c*(1-x)*y))
                self.assertGreaterEqual(charge+1e-12,F(x))

    def test_pair_plus_one_upper_bound(self):
        # Strategy: test a pair then a member on a hit, recurse with
        # one known defective on that branch, use individuals on a miss.
        for d in range(1,50):
            n = 3*d+1
            self.assertLessEqual(1+n-2-1,n-2)
            self.assertLessEqual(2+max(0,3*(d-1)-1),n-2)

    def test_cover_slice(self):
        # Prescribe one positive pair, one singleton and two deleted goods.
        # After fixing the singleton, contracting the pair retains a free bit.
        n, d = 11, 3
        states = [set(s) for s in combinations(range(n),d)
                  if 2 in s and (0 in s or 1 in s) and 3 not in s and 4 not in s]
        projected = {tuple(sorted(s-{0,2})) for s in states if 0 in s}
        self.assertEqual(projected,set(combinations([1,*range(5,n)],d-2)))
        self.assertIn((1,),projected)

    def test_linked_triples(self):
        j = nu/(1+nu)
        b0 = f(j)+v*j
        self.assertLess(math.log2(j/(1-j))+v,0)
        self.assertGreater(f(j*j)-j*j,2*b0)
        gap = f(nu**2)+2*v*nu**2+(1-nu**2)*b0
        self.assertAlmostEqual(gap,.1939244812,places=9)
        self.assertGreater(gap,2*target)
