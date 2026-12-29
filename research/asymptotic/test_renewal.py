"""Exact replay of two adaptive policies with replacement. No search imports."""
import json
from functools import lru_cache
from fractions import Fraction as F
from pathlib import Path
from unittest import TestCase
from test_pending import lg
from test_compensation import p
from test_shadow import mu,U,V


def replay(index):
    cap=3
    rows=json.loads(Path(__file__).with_name('renew%d.json'%index).read_text())
    assert rows[0]==[0,0,0]
    clauses=[(7,9,112,144,34),(5,9,80,144,68)][index]
    live=[511,477][index]
    # Bit 256 is the current spare. Weights omit fixed or deleted bits.
    S=frozenset(w for w in range(512) if not w&~live and all(w&c for c in clauses))
    weights={}
    for w in S:
        a=1
        for b in (1,2,4,8,16,32,64,128,256):
            if b&live:
                x=190983 if b&392 else 190648
                a*=x if w&b else 1000000-x
        weights[w]=a
    unit=10**10
    visited=set()

    @lru_cache(None)
    def visit(node,state,k):
        assert state and state<=S
        visited.add(node)
        if node==0:
            assert len(state)==1
            return 0,0,0,0
        t,left,right=rows[node]
        assert t>0 and not t&~live and 0<=left<node and 0<=right<node
        miss=frozenset(w for w in state if not w&t)
        hit=state-miss
        assert miss and hit
        def child(i,subset):
            renew=k>0 and len(subset)>1 and len({w&256 for w in subset})==1
            if renew:
                subset=frozenset((w&255)|j for w in subset for j in (0,256))
            c,h,r,avg=visit(i,subset,k-int(renew))
            return c,h,r+int(renew),avg+unit*int(renew)
        c0,h0,r0,d0=child(left,miss)
        c1,h1,r1,d1=child(right,hit)
        a=sum(weights[w] for w in miss)
        b=sum(weights[w] for w in hit)
        # Each proxy conditional probability times this factor
        # bounds the corresponding true probability from below.
        factor=F(99998,100002)
        y=F(min(a,b),a+b)*factor
        g=1-y*lg(1/y)-(1-y)*lg(1/(1-y))
        def upper(x,y):
            return max(x,y)-abs(x-y)*factor*F(a if x<y else b,a+b)
        continuation=upper(c0,c1)
        return (g*unit+continuation).__ceil__(),1+max(h0,h1),max(r0,r1),upper(d0,d1).__ceil__()

    c,h,r,avg=visit(len(rows)-1,S,cap-1)
    assert len(visited)==len(rows)
    return F(c,unit),h,r+1,1+F(avg,unit)


class Renewal(TestCase):
    def test_replay(self):
        self.assertTrue(__debug__)
        a,b=p.interval()
        l,h=F('.1906481'),F('.1906482')
        self.assertLess((1-a)*U(l)+a*V(l),mu.interval()[0])
        self.assertGreater((1-b)*U(h)+b*V(h),mu.interval()[1])
        self.assertTrue(p.between('.190983','.1909832'))
        for x in (F('.190983'),F('.190648')):
            self.assertLess(1+F('.0000002')/x,F('1.000002'))
            self.assertGreater(1-F('.0000002')/(1-x),F('.999998'))
        self.assertGreater(F('.999998')**9,F('.99998'))
        self.assertLess(F('1.000002')**9,F('1.00002'))
        A,B=map(replay,(0,1))
        print('Score ceiling, depth, outside count and expected count ceiling',A,B)
        self.assertLess(A[0],F('.08248'))
        self.assertLess(B[0],F('.08299'))
        self.assertEqual(A[1:3],(19,3))
        self.assertEqual(B[1:3],(14,3))
        self.assertLess(A[3],F('1.845'))
        self.assertLess(B[3],F('1.86'))
        self.assertLess(F('.26')*(F('.467')*F('1.845')+F('.272')*F('1.86')),F('.356'))
        self.assertLess(-F('.01696')+F('.26')*(F('.0034')+
                        F('.467')*F('.08248')+F('.272')*F('.08299')),-F('.00019'))
        self.assertLess(F('.467')*A[0]+F('.272')*B[0],F('.0618'))
