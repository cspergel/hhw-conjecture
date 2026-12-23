"""Unreviewed comparison-law checks for REUSE_INFORMATION.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from math import log2
from test_reuse_witness import z, s, m, lo

def kl(a,b):
    return sum(float(x)*log2(x/y) for x,y in zip(a,b) if x)

class Information(TestCase):
    def test_prices(self):
        # 2 / ln(2) > 2.88 by the geometric remainder for atanh(1/3).
        upper=2*(sum(F(1,3)**(2*k+1)/(2*k+1) for k in range(4))
                 +F(1,3)**9/(9*(1-F(1,9))))
        self.assertGreater(2/upper,F(288,100))
        for i,j,c in [(2,2,80),(2,8,307),(8,2,9),(8,8,174)]:
            p=1-m[i]
            q=F(639 if j==2 else 739,1000)
            self.assertGreater(lo[j]/m[j],q)
            gap=q*(p+z)-p
            self.assertGreater(gap,0)
            self.assertGreater(F(288,100)*gap**2,F(c,10000))

    def test_two_tickets(self):
        # Two independent pendant births conditional on hits.
        # For u=0, the real pendant is 1 and the auxiliary bit is fresh.
        p=1-m[8]
        base=[(1-p)**2,(1-p)*p,p*(1-p),p*p]
        def local(u,x):
            return ((1-s) if u else s*p)*(p if x else 1-p)/(1-s*m[8])
        parts=[[F(0)]*4 for _ in range(2)]
        for u,v,x,y in product(range(2),repeat=4):
            answer=int(bool((x if u else 1) or (y if v else 1)))
            parts[answer][2*x+y]+=local(u,x)*local(v,y)
        self.assertEqual([a+b for a,b in zip(*parts)],base)
        budget=0
        for row in parts:
            mass=sum(row)
            law=[x/mass for x in row]
            info=kl(law,base)
            a,b=law[2]+law[3],law[1]+law[3]
            bill=sum(kl([x,1-x],[p,1-p]) for x in (a,b))
            self.assertLessEqual(bill,info+1e-12)
            budget+=float(mass)*info
        self.assertGreater(budget,0)
        self.assertLess(budget,1)
