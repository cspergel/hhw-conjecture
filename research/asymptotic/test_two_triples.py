"""Finite parts of TWO_TRIPLES.md and PRODUCT_GAP.md."""
from math import comb
from unittest import TestCase
from test_two_base import direct, can, start, count
from bin_replay import verify

CAP=(2,2,3,4,5,7,10,15,22,31,44,62,87)
T=(3,3)

def upper(n):
    return next(h for h,c in enumerate(CAP) if n<=c)

class TwoTriples(TestCase):
    def test_caps(self):
        for h,n in enumerate(CAP[2:11],2):
            self.assertTrue(direct(n,(),h,h),n)
        for n,h in [(62,11),(87,12)]:
            self.assertEqual(verify(n,h),n+comb(n,2))

    def test_tight(self):
        for n in (4,5,6,8,9,11,12,16):
            h=upper(n)
            self.assertFalse(direct(n,(),h-1,h-1),n)
            for B in ((4,),T):
                b=h+len(B)
                expected=B!=T or n not in (9,12)
                self.assertEqual(direct(n,B,b,b),expected,(n,B))
                self.assertEqual(can(*start(n,B),b,b),expected,(n,B))
                if not expected:
                    self.assertTrue(direct(n,B,b+1,b+1),n)

    def test_count(self):
        live=[]
        for n in range(4,89):
            z=9*comb(n-4,2)+18*(n-4)+15
            self.assertEqual(count(*start(n,T)),z)
            if 7<=n<=87 and z<=1<<(upper(n)+2):live.append(n)
        self.assertEqual(live,[7,8,9,11,12,13,16,17,23,32,45])
        self.assertEqual(z,32901)
        self.assertGreater(124**2,2*87**2)

    def test_exclusions(self):
        for n,l in [(7,7),(9,8),(12,9),(13,2),(17,3),(23,4),(32,5),(45,1)]:
            b=upper(n)+2
            self.assertFalse(direct(n,T,b,l),n)

    def test_products(self):
        for n,h in [(23,8),(91,12)]:
            z=comb(n,2)
            m=1<<(h-1)
            self.assertTrue(m<z<=2*m)
            self.assertLess(27*z,64*(z-m))
            cuts=[(r,a) for r in range(n+1) for a in (16,12,9,8)
                  if 16*(z-m)<=a*comb(r,2)<=16*m]
            self.assertEqual(cuts,[(n,8)])
