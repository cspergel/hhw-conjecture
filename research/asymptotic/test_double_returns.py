"""Finite checks for DOUBLE_RETURNS.md."""
from functools import lru_cache
from math import comb
from unittest import TestCase

from test_forest_clocks import Q, log
from test_narrow_returns import P, C, K


@lru_cache(None)
def mass(b,r):
    if not 0<=r<=b:
        return 0
    if not b:
        return 1
    a,h,c=(mass(b-1,r-i) for i in range(3))
    x=min(a+h,Q(735,1000)*(a+2*h+c))
    for u,v,w in K:
        x=min(x,Q(536,1000)*(u*a+v*h+w*c))
    if b>=2:
        x=min(x,Q(144,1000)*sum(w*mass(b-2,r-i) for i,w in enumerate(C)))
    # Upper approximation to 2^(-.834).
    return min(x,Q(562,1000)*(1362*a+2191*h+2191*c)/1000)


class Double(TestCase):
    def test_law(self):
        self.assertGreater(Q(562,1000)**500*2**417,1)
        self.assertLess(Q(2191,319)**50,2**139)
        law=[Q(i,1000) for i in (681,258,61)]
        self.assertEqual(law[1]+2*law[2],P)
        row=[Q(i,1000) for i in (1362,2191,2191)]
        h=-P*log(P)-(1-P)*log(1-P)
        self.assertGreater(sum(x*log(c/x) for x,c in zip(law,row)),h+Q(834,1000))
        self.assertEqual(2*2389-3000,1778)
        self.assertLess(55*1778,100000)
        self.assertGreater(1663-1660,0)

    def test_grouping(self):
        # Units of 1/1000 after removing the first test.
        for allowed in [(1,),(0,1)]:
            supply=[0]*4
            demand=[0]*4
            for y in allowed:
                for j,value in enumerate([1362,2191,2191]):
                    demand[y+j]+=value
                kernel=[1362,1362] if not y else [2191,4382,2191]
                for j,value in enumerate(kernel):
                    supply[y+j]+=value
            self.assertTrue(all(x>=y for x,y in zip(supply,demand)))

    def test_ordered(self):
        # Search for a splitting tree violating the strengthened score.
        # Each option records witnesses and the union of assigned queries.
        # Their membership in the true word is tested only at the leaf.
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def beats(words,active,opts,budget,goods):
                if len(words)==1:
                    return 1390*max(x.bit_count()//2 for x,_ in opts
                                 if not x&~words[0])<=budget
                if 500*(len(words)-1).bit_length()>budget:
                    return False
                for q in masks:
                    hit=tuple(w for w in words if w&q)
                    if not hit or len(hit)==len(words):
                        continue
                    miss=tuple(w for w in words if not w&q)
                    keep=set(opts)
                    after=keep.copy()
                    for row in active:
                        if (q&row).bit_count()==1 and q&~row&~goods and (q&~goods).bit_count()==2:
                            after.update((x|(q&~goods),f|q) for x,f in keep if not f&row and not x&q)
                    live=tuple(r for r in active if not q&r or q&~r)
                    rest=tuple(r for r in active if not q&r)
                    if beats(hit,live,tuple(sorted(after)),budget-500,goods) and beats(
                            miss,rest,tuple(sorted(keep)),budget-500,goods|q):
                        return True
                return False
            for b in range(1,n//3+1):
                rows=tuple(7<<(3*i) for i in range(b))
                for d in range(b,n-b+1):
                    words=tuple(w for w in masks if w.bit_count()==d
                                and all(w&r for r in rows))
                    outside=n-3*b
                    total=sum(comb(outside,j)*mass(b,d-b-j)
                              for j in range(outside+1))
                    threshold=2**(917*b-500)*total**500
                    budget=-1
                    while 2**(budget+1)<threshold:
                        budget+=1
                    self.assertFalse(beats(words,rows,((0,0),),budget,0))
