"""Finite checks for STAR_RETURNS.md."""
from functools import lru_cache
from math import comb
from unittest import TestCase

from test_forest_clocks import Q, entropy, log


P=Q(38,100)
H=entropy(P)


def valid(lo,hi):
    q=1-lo
    f,g=1-q*q,1-q**3
    L=min(1+log(g**i-q**3*f**i)/(1+i) for i in (1,2,3))
    a=log(1/hi)
    z=log(1/(1-lo))
    for R,c in [(2,Q(53,100)),(Q(103,25),Q(1,40))]:
        base=Q(23890,10000)+Q(3055,10000)*R
        for B in (0,1):
            D=1-c*B*(1+P)
            E=R-c*B*(2-P)
            result=D*a+E*z+c*((1-B)*L+B*(3+H))
            if result<=base+c*(Q(1665,10)*B+Q(2,10)*(1-B))/1000:
                return False
    return True


def cover(lo,hi,depth=0):
    if valid(lo,hi):
        return 1
    if depth>=20:
        raise AssertionError((float(lo),float(hi)))
    mid=(lo+hi)/2
    return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)



C=(5,14,14,6,1)


@lru_cache(None)
def mass(b,r):
    if not 0<=r<=b:
        return 0
    if not b:
        return 1
    a,h,c=(mass(b-1,r-i) for i in range(3))
    single=Q(735,1000)
    double=Q(144,1000)
    assert single**625*2**278>=1 and double**5*2**14>=1
    x=min(a+h,single*(a+2*h+c))
    if b>=2:
        x=min(x,double*sum(w*mass(b-2,r-i) for i,w in enumerate(C)))
    return x


class StarReturns(TestCase):
    def test_constants(self):
        self.assertEqual(cover(Q(1,100),Q(2,5)),585)
        h=-P*log(P)-(1-P)*log(1-P)
        self.assertGreater(2*entropy(P/2)-h,Q(4448,10000))
        R=Q(103,25)
        self.assertGreater((1+R)*entropy(1/(1+R)),Q(2389,1000)+Q(3055,10000)*R)
        self.assertLess(257*389,100000)
        self.assertEqual(4552-1663+1000,3889)

    def test_two_marks(self):
        poly=[0]*5
        for w in range(64):
            if w&7 and w&56 and w&9:
                poly[w.bit_count()-2]+=1
        self.assertEqual(tuple(poly),C)
        law=[Q(i,1000) for i in (422,418,139,20,1)]
        self.assertEqual(sum(law),1)
        self.assertEqual(sum(i*p for i,p in enumerate(law)),2*P)
        h=-P*log(P)-(1-P)*log(1-P)
        self.assertGreater(sum(x*log(c/x) for x,c in zip(law,C)),2*h+Q(14,5))

    def test_ordered(self):
        # Search for a splitting tree violating the strengthened score.
        # Each option records witnesses and the union of assigned queries.
        # Their membership in the true word is tested only at the leaf.
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def beats(words,active,opts,budget):
                if len(words)==1:
                    return 569*max(x.bit_count() for x,_ in opts
                                 if not x&~words[0])<=budget
                if 1250*(len(words)-1).bit_length()>budget:
                    return False
                for q in masks:
                    hit=tuple(w for w in words if w&q)
                    if not hit or len(hit)==len(words):
                        continue
                    miss=tuple(w for w in words if not w&q)
                    keep={(x,f) for x,f in opts if not x&q}
                    after=keep.copy()
                    for row in active:
                        if (q&row).bit_count()==1 and q&~row:
                            after.update((x|(q&row),f|q) for x,f in keep if not f&row)
                    live=tuple(r for r in active if not q&r or q&~r)
                    rest=tuple(r for r in active if not q&r)
                    if beats(hit,live,tuple(sorted(after)),budget-1250) and beats(
                            miss,rest,tuple(sorted(keep)),budget-1250):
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
                    threshold=2**(2375*b-1250)*total**1250
                    budget=-1
                    while 2**(budget+1)<threshold:
                        budget+=1
                    self.assertFalse(beats(words,rows,((0,0),),budget))
