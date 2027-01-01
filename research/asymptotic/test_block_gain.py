"""Regression checks for MATCHING_GAIN.md and BLOCK_GAIN.md."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from math import comb, log2
from unittest import TestCase


class Gain(TestCase):
    def test_matching(self):
        for base, power in [(3,120),(F(12,5),100),(3,120),(F(100,81)+3,160)]:
            self.assertGreater(base**80,2**(power+1))
        self.assertGreater((1+F(9,10)**7/F(16,10))**25,2**9)
        self.assertGreater(F(9,875),F(1,128))
        self.assertGreater(3**128,2**193)
        for r in range(1,40):
            self.assertGreaterEqual(comb(32*r,r),32**r)
        # Explicitly check witness construction at the first sparse threshold.
        for a,b in product((3,4),repeat=2):
            for shared in range(1,min(a,b)+1):
                for v in range(33):
                    singles=3**v*4**(32-v)
                    count=shared*singles*(2*v+3*(32-v))//2
                    self.assertGreaterEqual(count,2*a*b*singles)

    def test_credits(self):
        q=F(83,100)
        c=F(41,10000)
        self.assertEqual(c*F(20,41),F(2,1000))
        # ln 2 < .7 by the first four terms of exp(.7).
        self.assertGreater(1+F(7,10)+F(49,200)+F(343,6000),2)
        for k in range(1,12):
            T=k*c
            x=F(41,20)*T
            self.assertGreater(x/2-F(7,10)*x*x/8,T)
            bias=F(1,2)-q**k/(1+q)
            self.assertGreater(4*bias*bias/(3*F(7,10)),T)
        # 2^c <= 1+c by convexity.
        self.assertLess((1+(q*q*(1+c))**4)**3,2)
        self.assertLess(q*q*(1+c),1)

    def test_layers(self):
        for length in range(1,5):
            for sizes in combinations_with_replacement(range(1,7),length):
                # Size one denotes a free bit.
                a=[1]
                for j in sizes:
                    b=[0]*(len(a)+j)
                    for i,x in enumerate(a):
                        for w in range(int(j>1),j+1):
                            b[i+w]+=x*comb(j,w)
                    a=b
                self.assertTrue(all(y*y>=x*z for x,y,z in zip(a,a[1:],a[2:])))
                for p in (17,21,30):
                    n=sum(sizes)
                    w=[x*p**i*(100-p)**(n-i) for i,x in enumerate(a)]
                    mean=F(sum(i*x for i,x in enumerate(w)),sum(w))
                    i=int(mean)
                    # Jensen at noninteger mean using interpolated logs.
                    lo=log2(w[i]/sum(w))
                    hi=log2(w[i+1]/sum(w))
                    self.assertGreaterEqual(lo+float(mean-i)*(hi-lo),-log2(n+1))

    def test_opening(self):
        p=1-2**(-1/3)
        x=p/(1-p)
        self.assertAlmostEqual(1-log2(x)+.002/(6*p),2.94547039,8)
        self.assertGreater(1/(6*p)-1/40,.782)
        self.assertLess(1/(6*p)+1/40,.834)
        self.assertLess(1/(1-.17+.17**2/3),1/.834)
        self.assertGreater(1/(1-.30+.30**2/3),1/.782)
        for s in (.17,.30):
            self.assertLess(abs(log2(s/(1-s)/x)),1)
        for d in range(20,201):
            t=round(d/(6*p))
            count=sum(comb(t,i)*3**(t-i)*comb(t-i,d-t-2*i)
                      for i in range((d-t)//2+1))
            self.assertGreaterEqual(log2(count),-d*log2(x)-1-log2(3*d+1))
            self.assertLessEqual(log2(count),-d*log2(x))
