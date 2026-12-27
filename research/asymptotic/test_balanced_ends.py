"""Rational checks for BALANCED_ENDS.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_subcubic_links import p,q,f,g,M,credit
from test_zero_cycles import c,t


class Balanced(TestCase):
    def test_vertex(self):
        losses = set()
        for k,d,h,i,j in product(range(3),range(1,4),range(3),range(3),range(3)):
            u = int(j>0)
            if k+d+h+i+2*u>3:
                continue
            case = k,d,h,i,j
            w = (p*q/f)**(k+d)*(p*q/t)**h*q**(3-k-d-h-2*u)*(f/g)**i
            w *= (1,0,p*q*q/t)[j]
            adj = (credit[k]**(-k) if k else 1)*c**(-h)
            base = 2*adj*(2*g)**i*f**d*(1,2*f,4*t)[j]
            factors = []
            for a in range(k+1):
                ratio = 1-w/M[1]**a
                self.assertGreater(ratio,0)
                factors.append((base*ratio)**500*(2*f)**(250*k)*(4*t)**(250*h)
                               *2**(597*d))
            score = prod(factors)
            if score < 1:
                losses.add((k,d,h))
                self.assertEqual((k+d+h,i,j),(3,0,0))
            self.assertGreater(score*2**(84*(k+1)),1,case)
        self.assertEqual(losses,{(0,3,0),(1,1,1),(1,2,0),(2,1,0)})
        self.assertGreater((4*t)**250*2**97,c**500)

    def test_cut(self):
        e = F(23,1000)
        for B in (F(30575,100000),F(30576,100000)):
            r = F(1,2)-B
            self.assertGreater(r,F(194,1000))
            self.assertLess(3*r+e,2*B)
            self.assertLess(2*r+3*e,2*B)
            self.assertLess(r,B)
            self.assertLess(r-e,F(172,1000))
            self.assertLessEqual(2*r+2*B,1)
            for s in (0,e,r,2*r,1):
                self.assertLessEqual(min(r-s,s-(1-2*B)+r),0)
                self.assertLessEqual(min(e-s,2*s-(1-2*B)+r+e),0)

    def test_gap_real(self):
        # Upper rational p shows the isolated center with three
        # dangling edges really does fail the uncorrected product test.
        upper = F(190984,1000000)
        self.assertLess((3-4*upper)**2,5)
        mass = (1-(1-upper)**2)**3-(upper*(1-upper))**3
        self.assertLess((16*mass)**200*2**117,1)
