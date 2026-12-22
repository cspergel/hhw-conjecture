"""Local rational checks for FOREST.md."""
from unittest import TestCase
from itertools import combinations_with_replacement
from math import prod
from fractions import Fraction as F
from test_restart import free,leaf,both,mean,rows,lower,price,g,deficit,cap
from test_settlement import kernel,w
from test_masks import miss,s,b

cut=F(425,1000)

class Forest(TestCase):
    def test_flow(self):
        for f,h,fee in [(F(452,1000),F(960,1000),0),
                        (F(390,1000),F(934,1000),F(62,1000))]:
            self.assertLess(free-cut,f)
            self.assertLess(mean-cut*(1+free-f),h)
            self.assertLess(mean-2*cut,h)
            self.assertLess(2*f,h)
            self.assertLess(free-F(358,1000),f+fee)
        self.assertGreater(F(768,1000)*F(467,1000),F(358,1000))
        self.assertGreater(F(66,1000)*F(467,1000)*
                           (F(29,100000)-F(558,10**7))/g,F(179,100000))
        self.assertGreater(F(934,1000)*F(358,1000)-F(62,1000),F(272,1000))

    def test_mixed(self):
        for k,c in [(1,free),(2,leaf),(3,leaf*free)]:
            for n in range(4):
                for keys in combinations_with_replacement(rows,n):
                    u=c*prod(rows[x][0] for x in keys)
                    v=sum(rows[x][1] for x in keys)
                    need=sum(rows[x][2] for x in keys)
                    self.assertGreater(lower(min(u,cut),v+k*price),need+k*price,keys)
                    if keys and keys not in [('O',),('M',)]:
                        self.assertGreater(lower(u,v),need,keys)
        bounds=[(s,b),(F(610,1000),F(5,100)),(F(776,1000),F(174,10000))]
        for u,v,t in rows.values():
            self.assertTrue(any(u<=x and t<=y for x,y in bounds))
        for n in range(4,7):
            for terms in combinations_with_replacement(bounds,n):
                u=free*prod(x for x,y in terms)
                self.assertLess(u,cut)
                self.assertGreater(lower(u,3*price),sum(y for x,y in terms)+3*price)

    def test_single(self):
        self.assertGreater(deficit(s*free)+F(177,1000)*s*free,b)
        self.assertLess(s*free*cap,cut)
        self.assertLess(s*leaf,cut)
        self.assertGreater(lower(s*free,F(194,1000)),b)
        self.assertLess(miss(6)*free,cut)
        # The only clean single-M cases requiring a continuation.
        for u,t in [(leaf*miss(2),7400),(free*miss(8),17400),
                    (free**2*miss(2),5330)]:
            self.assertGreater(deficit(u)+(1-u)*F(t,10**6),g)
        self.assertGreater(deficit(free*miss(2)),g)
        self.assertGreater(deficit(leaf*miss(8)),g)
        self.assertLess(leaf*miss(2)*cap,F(46,100))
        self.assertLess(free*miss(2)*cap**2,F(46,100))
        self.assertLess(free*miss(8)*cap,F(46,100))
        self.assertLess(both*miss(2),cut)
        self.assertGreater(deficit(F(46,100)),g)
        self.assertGreater(lower(F(1),price),g)
        for t in [F(473,1000),F(533,1000)]:
            _,q,_=kernel(self,[w],0,0,t)
            self.assertGreater(F(46,100)*q/miss(2),cut)
