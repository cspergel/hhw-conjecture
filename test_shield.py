"""Rational local certificates for SHIELD.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_queue import ratios,good
from test_settlement import m,w,e,z,rho,conv,power,mu,eta,price,g,deficit,log2,eps
from test_sources import network


def clipped():
    n=power(m,10)
    d=conv(conv(w,e),power(m,8))+[0,0]
    t=F(104,1000)
    lo=F(17234,100000)
    r=[max(lo**i,z**i*t*y/(t*x+(1-t)*(y-x))) if x else F(0)
       for i,(x,y) in enumerate(zip(d,n))]
    s=[(y*z**i-x*r[i])/(y-x) if x<y else F(0)
       for i,(x,y) in enumerate(zip(d,n))]
    return n,d,r,s


class Shield(TestCase):
    def check_slot(self,r,start,end,zeros,rel):
        base=[z**i for i in range(4)]
        for i in range(start,end+1):
            y=r[i:i+4]
            self.assertLess(good([3,10,4,0],y),zeros)
            for a in [w,e]:
                self.assertGreater(good(a,y),rel*good(a,base))

    def test_wings(self):
        r=ratios(w,10,F(999,1000))
        self.check_slot(r,0,27,F(2313,1000),F(768,1000))
        self.assertGreater(F(1915,100000)-price*F(2313-358,1000),F(33,10000))

    def test_pendant(self):
        n,d,r,s=clipped()
        Z=sum(x*z**i for i,x in enumerate(n))
        prob=sum(x*y for x,y in zip(d,r))/Z
        self.assertLess(prob,F(104,1000))
        loss=0
        for i,(x,y,u,v) in enumerate(zip(d,n,r,s)):
            self.assertEqual(x*u+(y-x)*v,y*z**i)
            for c,q in [(x,u),(y-x,v)]:
                if c:
                    self.assertGreater(q,0)
                    loss+=c*q*(log2(q/z**i)+eps)/Z
        for seq in [r[:-2],s[1:]]:
            for a,b in zip(seq,seq[1:]):
                self.assertGreater(b,rho*a)
        self.assertGreater(deficit(prob)-loss-10*g,F(1571,100000))
        self.check_slot(r,0,25,F(2439,1000),F(1))
        self.check_slot(s,1,27,F(2374,1000),F(1))
        reserve=price*(F(2374-467,1000)+F(104,1000)*F(65,1000))
        self.assertGreater(F(1571,100000)-reserve,F(2,10000))

    def test_dangling(self):
        for i in range(1,4):
            self.assertGreater(network(i),F(123,10000))
            for a in range(1,i+1):
                y=F(4,5)**(3-i)*F(4,9)**i
                t=y/F(715,1000)**(i-a)
                m0=F(5*i,9)+F(3-i,5)
                dm=m0-mu+(F(i,9)+F(3-i,5))*t/(1-t)
                if i==3:
                    gain=sum(log2(1-y/F(885,1000)**j) for j in range(i-a+1))/(i-a+1)
                else:
                    gain=log2(1-y/F(4,5)**(i-a))
                val=3*log2(F(5,4))+F(i,2)*log2(F(72,100))+gain
                val+=a*(log2(F(72,100))/2+log2(F(5,4))-F(1,3)+F(235,1000))
                val-=F(135,1000)*dm+price*(3-m0)
                self.assertGreater(val,F(123,10000))

    def test_prices(self):
        b=F(235,1000)+F(135,1000)*F(223,1000)+4*price/9
        self.assertEqual(b,F(268705,10**6))
        s=F(3,10000)*F(2616,1000)
        self.assertGreater(2*b,F(1,3)+F(135,1000)*F(667,1000))
        self.assertLess(b+s,F(270,1000))
        self.assertLess(F(1,3)+F(135,1000)*F(2,3)-b+s,F(156,1000))
        drift=eta-mu-F(1,3)
        for cost,d in [(F(2,3),eta-F(8,3)),(-F(1,3),eta-F(5,3)),
                       (0,eta-F(4,3)),(F(1,3),2*eta-F(10,3)),
                       (b,drift),(2*b,drift),(2*b,2*drift)]:
            self.assertLess(cost+s+F(113,1000)*d,F(558,1000))
        self.assertGreater(F(467,1000)*(F(29,100000)-F(558,10**7))/(5*g),
                           F(542,100000))
