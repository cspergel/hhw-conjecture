"""Local checks for POOLED_LEDGER.md."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase
from test_network_prices import network
from test_layer_replay import subsets

class Ledger(TestCase):
    def test_prices(self):
        A,B,C=F(38,100),F(30,100),F(32,100)
        p,q=F(33,100),F(665,1000)
        R=F(1495,1000)
        s=1+A*F(501,1000)
        self.assertEqual(A+B+C,1)
        self.assertGreater(A*F(35,100)+B-(A+B)*F(15,100),F(325,1000))
        self.assertGreater(A*R*q,B)
        self.assertLess(6*s-C-(A+B)*R**6,-F(7,10))
        self.assertGreater((A+B)*R**6*2*(R-1)/(R+1)-s,1)
        for w,na,nb,last in zip(range(2,6),(55,98,105,56),(19,48,46,0),(2,3,4,0)):
            def gap(r,l,f):
                return s*w-C+B*r-C*l-(A+B)*R**w*(1+f)
            self.assertLess(gap(0,0,0),F(na,100))
            self.assertLess((s*w-C)*F(791,1000),F(115,100)*(A+B)*R**w)
            self.assertLess(gap(1,0,q),-F(1,10))
            self.assertLess(gap(60,60,0),-F(2,100))
            self.assertGreater((A+B)*R**w*q,B)
            for l in range(1,60):
                self.assertLess(gap(1,l,q*p**l),F(nb,100) if l<=last else 0)
                for r in range(2,l+1):
                    k,j=divmod(l,r)
                    self.assertLess(gap(r,l,q*p**k*(r-j+j*p)),-F(2,100))

    def test_multiple_releases(self):
        # Every family without duplicates on four labels.
        rows=[x for x in range(1,16) if x.bit_count()>=2]
        for mask in range(1<<len(rows)):
            clauses=[x for i,x in enumerate(rows) if mask>>i&1]
            weights={x:2**(4-x.bit_count()) for x in range(16)
                     if all(x&r for r in clauses)}
            for pool in range(1,16):
                data=network(clauses,pool)
                if data is None:
                    continue
                l,private=data
                miss=sum(w for x,w in weights.items() if not x&pool)
                self.assertLessEqual(miss*F(5,3)**max(0,len(private)-l),
                                     sum(weights.values())*F(2,3)**pool.bit_count())

    def test_terminal_graph(self):
        for mask in range(1<<10):
            edges=[(i,j) for k,(i,j) in enumerate(combinations(range(5),2)) if mask>>k&1]
            alpha=max(s.bit_count() for s in subsets(31)
                      if not any(s>>i&1 and s>>j&1 for i,j in edges))
            self.assertGreaterEqual(alpha*(5+2*len(edges)),25)

    def test_guard(self):
        self.assertEqual(3+20*(1+3*F(1,3)-F(1,9)),F(367,9))
        self.assertLess(F(367,9),42)
        for b in range(1,4):
            m=2*b
            for pairs in product(range(4),repeat=m):
                for guards in range(4):
                    hit=guards!=0 or any(x&1 for x in pairs)
                    costs=[(1,3,2,3)[x] for x in pairs]
                    cost=3+sum(costs) if hit else 1+m
                    self.assertLessEqual(cost,3+sum(costs))
                    if hit:
                        self.assertGreaterEqual(2+sum(x!=0 for x in pairs),2)
            self.assertEqual(1+m+b-1,3*b)
    def test_shortening(self):
        p,q=F(335,1000),F(665,1000)
        upper=p/(p+q*(1-F(67,100)**4))
        self.assertLess((2*upper-upper**2)**2,F(42,100))
        self.assertLess(p+q*p*p,F(42,100))
        for w in range(2,6):
            self.assertGreater(F(68,100)*F(1495,1000)**w*(q+F(33,42)),
                               (1+F(38,100)*F(501,1000))*w-F(32,100))
