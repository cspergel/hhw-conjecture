"""Rational certificates for SHORT_ENDS.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_subcubic_links import p,q,f,g
from test_zero_cycles import c,t

M = {1:F(707,1000),2:F(795,1000),3:F(885,1000)}


class ShortEnds(TestCase):
    def test_local(self):
        for k,d,h,i,j in product(range(4),range(4),range(4),range(4),range(3)):
            n = k+d
            if n+h+i+2*bool(j)>3 or n+h+bool(j)==0:
                continue
            if j and n+h+i==0:
                continue
            w = (p*q/f)**n*(p*q/t)**h*q**(3-n-h-2*bool(j))*(f/g)**i
            w *= (1,0,p*q*q/t)[j]
            for m in range(1,n+1):
                self.assertGreaterEqual(1-w/M[m]**(n-1),M[m])
            for higher in ([False,True] if n==k==1 else [False]):
                case = k,d,h,i,j,higher
                adj = c if j==2 and h==1 else c**(-h)
                if higher:
                    adj *= c
                if n>=2:
                    adj /= c**k
                base = 2*adj*(2*g)**i*f**d*(1,2*f,4*t)[j]
                if higher:
                    bounds = [M[2]]
                elif n==2:
                    bounds = [M[2]**k]
                else:
                    bounds = [M[n]**a if n else F(1) for a in range(k+1)]
                factors = []
                for z in bounds:
                    self.assertGreater(1-w/z,0)
                    exponent = 623 if n+h==3 else 597
                    factors.append((base*(1-w/z))**500*(2*f)**(250*k)
                                   *(4*t)**(250*h)*2**(exponent*d))
                self.assertGreater(prod(factors),1,case)

    def test_mixture(self):
        self.assertGreater((4*t)**250*2**47,c**500)
        self.assertLess(2**26*F(964,1000)**500,1)
        self.assertLess(F(1071,1000)**10,2)
        self.assertGreater(F(619,1000)*F(964,1000)+F(381,1000)*F(1071,1000),1)
        self.assertLess(4*p*q,F(619,1000))
