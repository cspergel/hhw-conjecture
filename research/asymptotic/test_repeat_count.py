"""Arithmetic for REPEAT_COUNT.md."""
from fractions import Fraction as Q
from unittest import TestCase
from test_layer_average import deficit


class Repeat(TestCase):
    def test_prices(self):
        K=2/Q('.694')
        half=Q(1,2)
        b=Q('.81')
        for c,P,q in ((Q('.0003'),Q('.0008'),Q('.724')),
                      (Q('.003'),0,Q('.809'))):
            for w,u,extra in ((7,b**4,0),(15,b**8,1)):
                self.assertLess(2*K*(u-half)+2*c*w-extra,0)
                self.assertGreater(K*(u-half)**2,w*P+c*(Q('.99')+w*(1-2*u))+extra*u)
            self.assertLess(c*9,K/100)
            for w in range(1,3 if P else 4):
                u=q**w
                self.assertGreater(u,half)
                self.assertGreater(K*(u-half)**2,c*(Q('.99')+w*(1-2*u)))
            if P:
                self.assertGreater(P/2-c*Q('.99'),(P+6*c)**2/(4*K))
                self.assertGreater(1-b*(1-1/(1+b+b*b)),Q('.518'))
                self.assertLess(1/(1+q+q*q),Q('.445'))
                self.assertLess(1-1/(1+b+b*b),Q('.595'))
                for v,j in ((Q('.018'),1),(half-Q('.595')**2,3)):
                    self.assertGreater(2*K*v,6*c)
                    self.assertGreater(K*v*v,j*P+6*c*v)

    def test_rate(self):
        p=Q('.19')
        self.assertGreater(Q('.99')*(1-deficit(p,True)),1-2*p)
        p=Q('.19098')
        self.assertGreater((3-4*p)**2,5)
        self.assertLess((3-4*Q('.191'))**2,5)
        c=Q('.003')
        self.assertGreater(c*(Q('.99')*(1-deficit(p,True))-1+2*p)/(1-Q('.99')*c),
                           Q('.00023'))
