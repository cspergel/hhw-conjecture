"""Finite arithmetic and path checks. No floating point constants."""
from unittest import TestCase
from fractions import Fraction as Q
from itertools import product

def F(p,j):return p+(1-p)*p**j

class Half(TestCase):
    def test_averaging(self):
        from math import ceil,exp,log
        for n in (100,10000,1000000):
            for L in (1,n//100,n//10):
                for eps in (.01,.1,1):
                    q=eps*L/24
                    delta=q/(4*n)
                    A=max(4,ceil(log(8*L/q)/delta))
                    self.assertLessEqual(delta*n+2*L*exp(-delta*A),q/2+1e-10)
                    for E in (1,2,n//L):
                        J=Q(E*L)*Q(q)/(2*A)
                        self.assertEqual(6*L*E,12*A*J/Q(q))

    def test_product(self):
        lo,hi=Q('.178824'),Q('.179')
        self.assertLess(F(Q(1,9),2),Q(1,8))
        self.assertLess(F(lo,2)**7*2**16,1)
        self.assertGreater(F(hi,2)**7*2**16,1)
        self.assertLess(F(hi,3)**7*2**17,1)
        self.assertLess(Q('.185')**7*2**17,1)
        self.assertGreater((1+Q('.185')*Q('.815'))**7,2)
        self.assertGreater(Q('2.5')*(1+Q(8,81)),2*(1+Q('.183')**2)*(1+2*Q('.183')-3*Q('.183')**2))
        self.assertTrue(821176**175000 * 2**(50000-259)<1000000**175000)
        self.assertGreater(1-Q('.00148')*Q(2,3),Q('.99901333'))

    def test_chain_prices(self):
        for b in (Q(2,7),Q(3,10)):
            r=Q(1,2)-b
            e=b/4
            long=r-e
            self.assertLessEqual(3*r+e,1)
            self.assertLessEqual(2*r+2*e,2*b)
            self.assertLessEqual(3*r-e,2*b)
            self.assertGreaterEqual(long,e)
            def price(m,k):
                return 0 if not m else (r if m==1 else long)*k
            for m in range(2,35):
                for i,left,right in product(range(m-1),range(2),range(2)):
                    change=price(i,left+1)+price(m-2-i,right+1)-price(m,left+right)
                    self.assertLessEqual(change,2*b)
                    if i==0 and left:self.assertLessEqual(change,b)
                for outside in range(2):
                    tail=price(m-1,1+outside)-price(m,outside)
                    if m>=3:self.assertLessEqual(tail+2*r,2*b)
                    self.assertLessEqual(tail+r,2*b)
            # A two-edge return with a third port needs the surcharge.
            self.assertGreater(3*r,2*b) if b<Q('.30') else self.assertEqual(3*r,2*b)
            self.assertLessEqual(3*r-e,2*b)

