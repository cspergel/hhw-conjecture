"""Exact local certificates for ZERO_CYCLES.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_subcubic_links import p,q,f,g,M,credit

t = p+q*p*p
c = F(501,500)


class ZeroCycles(TestCase):
    def test_local(self):
        for k,d,h,i,j in product(range(3),range(4),range(4),range(4),range(3)):
            u = int(j>0)
            if k+d+h+i+2*u>3 or d+h+u==0 or (u and k+d+h+i==0):
                continue
            case = (k,d,h,i,j)
            w = (p*q/f)**(k+d)*(p*q/t)**h*q**(3-k-d-h-2*u)*(f/g)**i
            w *= (1,0,p*q*q/t)[j]
            if k:
                self.assertGreaterEqual(1-w/M[1]**(k-1),M[k],case)
            for cubic in ([False,True] if k==1 and u else [False]):
                adj = credit[k]**(-k) if k else F(1)
                if k==1 and u and not cubic:
                    adj = F(1)
                adj *= c if j==2 and h==1 else c**(-h)
                base = 2*adj*(2*g)**i*f**d*(1,2*f,4*t)[j]
                factors = []
                for a in range(k+1):
                    ratio = 1-w/(M[3] if cubic else M[1])**a
                    self.assertGreater(ratio,0,case)
                    factors.append((base*ratio)**200*(2*f)**(100*k)*(4*t)**(100*h)
                                   *2**(261*d))
                self.assertGreater(prod(factors),1,case)

    def test_weak_pair(self):
        from test_matched_triples import mass
        clauses = [{0,1,2},{3,4,5},{0,6},{1,6},{3,7},{4,7},{2,8},{5,8}]
        b = p*q*q/t
        exact = t**3*(1-2*b*p*q/t+b**3)
        self.assertEqual(exact,mass(clauses,p))
        self.assertGreater(256*exact,1)
        self.assertLess(256*t**3*(1-b*p*q/t)**2,1)
        self.assertGreater(2**61 * (4*t)**100,c**200)

    def test_opening(self):
        # A broken triangle leaves a literal edge, a broken digon a free bit.
        self.assertGreater(2**61*(2*f)**100,1)
        self.assertGreater(2**61*(4*t)**100,1)
        self.assertGreater(2**61*(8*(p*p+2*q*p*p))**100,1)
        self.assertLess(2*F(305,1000),2*F(30575,100000))
        for n in range(2,11):
            for bits in product(range(2),repeat=n):
                active = all(bits[j] or bits[(j+1)%n] for j in range(n))
                self.assertEqual(bool(bits[0] and active),bool(bits[0] and all(
                    bits[j] or bits[j+1] for j in range(1,n-1))))
