"""Exhaustive small instances and ordered-code checks."""
from functools import lru_cache
from unittest import TestCase
from test_capacity_edge import height


class Layer:
    def __init__(self,n,d):
        self.words=[x for x in range(1<<n) if x.bit_count()==d]
        self.full=(1<<len(self.words))-1
        self.hit=[sum(1<<i for i,x in enumerate(self.words) if x&q)
                  for q in range(1<<n)]
        cuts=set(self.hit)
        @lru_cache(None)
        def h(S):
            if S.bit_count()<=1:return 0
            return 1+min(max(h(v),h(S^v)) for cut in cuts
                         if (v:=cut&S) and v!=S)
        self.h=h

    def roots(self,S):
        b=self.h(S)
        for q,c in enumerate(self.hit):
            if max(self.h(S&c),self.h(S&~c))<b:yield q


class Proof(TestCase):
    def test_shadow(self):
        compared=equal=0
        for n in range(2,6):
            for d in range(1,n):
                A,B=Layer(n,d-1),Layer(n,d)
                add=[sum(1<<i for i,y in enumerate(B.words) if x&y==x)
                     for x in A.words]
                for S in range(1,A.full+1):
                    U=0
                    for i,v in enumerate(add):
                        if S>>i&1:U|=v
                    b=A.h(S)
                    for q,c in enumerate(B.hit):
                        if q.bit_count()<2:continue
                        L=U&c
                        compared+=1
                        self.assertGreaterEqual(B.h(L),b)
                        if B.h(L)==b:
                            equal+=1
                            for r in B.roots(L):
                                self.assertLess(A.h(S&A.hit[r]),b)
                                self.assertLess(A.h(S&~A.hit[r]),b)
                                for j in range(n):
                                    if q&r&(1<<j):
                                        self.assertLess(A.h(S&~A.hit[1<<j]),b)
        print("Restricted shadows",compared,"equalities",equal)
        self.assertGreater(equal,0)
        A,B=Layer(3,1),Layer(3,2)
        self.assertEqual((A.h(A.full),B.h(B.hit[1])),(2,1))

    def test_endpoints(self):
        checked=pure=0
        for n in range(3,6):
            for d in range(1,n):
                A,B=Layer(n,d),Layer(n+1,d)
                states={(A.full,B.full):0}
                for p in range(1,1<<n):
                    for (s,u),used in list(states.items()):
                        pair=s&A.hit[p],u&B.hit[p]
                        if pair[0]:states.setdefault(pair,used|p)
                for (s,u),used in states.items():
                    b=A.h(s)
                    self.assertIn(B.h(u),(b,b+1))
                    if B.h(u)==b:continue
                    for q in A.roots(s):
                        if q.bit_count()<2:continue
                        self.assertEqual(A.h(s&A.hit[q]),b-1)
                        self.assertEqual(B.h(u&B.hit[q|1<<n]),b)
                        checked+=1
                        pure+=int(q&used==q)
        print("Root checks",checked,"all labels internal",pure)
        self.assertGreater(checked,0)

    def test_pure_crossing(self):
        from test_two_base import can
        def value(P):
            return next(t for t in range(14) if can(5,P,t,t))
        for free in (6,7):
            self.assertEqual(value(((0,free),(1,4),(2,3))),free+5)
        self.assertEqual(value(((0,6),(1,3),(2,2))),10)
        for fresh in (0,1):
            P=((0,6),(1,3),(2,2))+((4,1),)*fresh+((5,1),(6,1))
            self.assertEqual(value(P),10+fresh)

    def test_dyadic(self):
        for L in range(2,12):
            for u in (0,1):
                w=(1<<L)+1-(1<<u)
                for b in range(1,L):
                    r=(1<<b)+1
                    parts=[1<<u]+[1]*(w-r)+[1<<b]
                    pos=0
                    for z in parts:
                        self.assertEqual(pos%z,0)
                        pos+=z
                    self.assertEqual(pos,1<<L)
        for d,g,w in [(2,5,2),(2,8,3),(2,13,5),(2,20,7),(2,29,9),
                      (3,7,2),(3,10,3),(4,9,2)]:
            v=height(d,g)-height(d-1,g)
            self.assertGreaterEqual(w,(1<<(v-1))-1)
