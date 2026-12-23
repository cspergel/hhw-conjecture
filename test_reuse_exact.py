"""Unreviewed research checks for REUSE_EXACT.md."""
from fractions import Fraction as F
from math import log2
from unittest import TestCase
from test_reuse_witness import m, law, z, lo

class Exact(TestCase):
    def test_fixed_count(self):
        # One old bit with odds z, a Gibbs M, and one spare with odds z.
        # Condition on a first wing hit and then exactly three positives.
        p=1-m[2]
        w={}
        for x,v in law.items():
            for u in range(2):
                for spare in range(2):
                    if not (u or x&2):
                        continue
                    for bit in range(2):
                        prob=int(bool(x&2)) if u else p
                        w[u,x,spare,bit]=v*z**(u+spare)*(prob if bit else 1-prob)
        total=sum(w.values())
        exact={k:v for k,v in w.items() if k[0]+k[1].bit_count()+k[2]==3}
        mass=sum(exact.values())
        def aux(d):
            return sum(v for k,v in d.items() if k[3])/sum(d.values())
        self.assertEqual(aux(w),p)
        b=aux(exact)
        self.assertNotEqual(b,p)
        cost=b*log2(b/p)+(1-b)*log2((1-b)/(1-p))
        self.assertLessEqual(cost,log2(total/mass))
        # Flip works before conditioning, not on a fixed slice.
        def balance(d):
            both=sum(v for (u,x,_,_),v in d.items() if u and x&2)
            zero=sum(v for (u,x,_,_),v in d.items() if not u)
            return both-z*zero
        self.assertEqual(balance(w),0)
        self.assertNotEqual(balance(exact),0)
        # Even Q loses the flip after recording this same bit as zero.
        self.assertLess(balance({k:v for k,v in w.items() if k[0]==0}),0)

    def test_prices_and_tail(self):
        for i,j,price in [(2,2,80),(2,8,307),(8,2,9),(8,8,174)]:
            p=1-m[i]
            r=F(639 if j==2 else 739,1000)
            self.assertGreater(lo[j]/m[j],r)
            gap=r*(p+z)-p
            self.assertGreater(gap,0)
            self.assertGreater(F(288,100)*gap**2,F(price,10000))
            for b in (0,p,p+gap,1):
                self.assertEqual((b-p)**2-2*gap*(b-p)+gap**2,(b-p-gap)**2)
        a=F(533,1000)
        self.assertEqual(1-a,min(lo.values()))
        for L in (1,2,5,12):
            self.assertEqual(sum(a**k for k in range(L)),(1-a**L)/(1-a))
