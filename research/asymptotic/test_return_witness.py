"""Finite checks for RETURN_WITNESS.md."""
from functools import lru_cache
from itertools import product
from math import comb
from unittest import TestCase

from test_forest_clocks import Q, entropy, log, score


P=Q(27,100)
H=entropy(P)


def valid(lo,hi):
    L,G=score(lo)
    a=log(1/hi)
    z=log(1/(1-lo))
    for R,c in [(2,Q(683,1000)),(4,Q(1,10))]:
        base=Q(2399,1000)+Q(3005,10000)*R
        for B in (0,1):
            D=1-c*B*(1+P)
            E=R-c*B*(2-P)
            result=D*a+E*z+c*((1-B)*L+B*(3+H))
            if result<=base+c*(260*B+Q(1,4)*(1-B))/1000:
                return False
    return True


def cover(lo,hi,depth=0):
    if valid(lo,hi):
        return 1
    if depth>=20:
        raise AssertionError((float(lo),float(hi)))
    mid=(lo+hi)/2
    return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)



@lru_cache(None)
def mass(b,r):
    if not 0<=r<=b:
        return 0
    if not b:
        return 1
    a,h,c=(mass(b-1,r-i) for i in range(3))
    discount=Q(812253,1000000)
    assert discount**10*8>1
    return min(a+h,discount*(a+2*h+c))


class Witness(TestCase):
    def test_constants(self):
        self.assertEqual(cover(Q(1,100),Q(2,5)),600)
        self.assertGreater(2*entropy(P/2)+P*log(P)+(1-P)*log(1-P),Q(3,10))
        self.assertLess(119*(39900+44025),10000000)

    def test_reservations(self):
        # Column masks give deleted neighbors of each link creation.
        masks=[i for i in range(16) if i.bit_count()<=2]
        for cols in product(masks,repeat=4):
            if any(sum(c>>i&1 for c in cols)>2 for i in range(4)):
                continue
            m=sum(c.bit_count() for c in cols)
            for omit in product(*[(False,True) if c.bit_count()==1 else (False,)
                                  for c in cols]):
                choices={0}
                for c,skip in zip(cols,omit):
                    if not skip:
                        choices.update({x|bit for x in choices for bit in (1,2,4,8)
                                        if c&bit and not x&bit})
                self.assertGreaterEqual(2*max(x.bit_count() for x in choices),
                                        m-sum(omit))

    def test_ordered(self):
        # Search for a splitting tree violating the strengthened score.
        # Each mask in opts records witnesses still usable on this path.
        # Their membership in the true word is tested only at the leaf.
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def beats(words,active,opts,budget):
                if len(words)==1:
                    return 7*max(x.bit_count() for x in opts
                                 if not x&~words[0])<=budget
                if 10*(len(words)-1).bit_length()>budget:
                    return False
                for q in masks:
                    hit=tuple(w for w in words if w&q)
                    if not hit or len(hit)==len(words):
                        continue
                    miss=tuple(w for w in words if not w&q)
                    keep={x for x in opts if not x&q}
                    after=keep.copy()
                    for row in active:
                        if (q&row).bit_count()==1 and q&~row:
                            after.update(x|(q&row) for x in keep if not x&row)
                    live=tuple(r for r in active if not q&r or q&~r)
                    rest=tuple(r for r in active if not q&r)
                    if beats(hit,live,tuple(sorted(after)),budget-10) and beats(
                            miss,rest,tuple(sorted(keep)),budget-10):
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
                    budget=0
                    while 2**(budget+1)<(2**(2*b-1)*total)**10:
                        budget+=1
                    self.assertFalse(beats(words,rows,(0,),budget))
