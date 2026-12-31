"""Finite checks for NARROW_RETURNS.md."""
from functools import lru_cache
from itertools import product
from math import comb
from unittest import TestCase

from test_forest_clocks import Q, entropy, log
from test_star_returns import C, P

K=((1,5,2),(Q(3,2),3,1),(2,3,1))


@lru_cache(None)
def mass(b,r):
    if not 0<=r<=b:
        return 0
    if not b:
        return 1
    a,h,c=(mass(b-1,r-i) for i in range(3))
    single=Q(735,1000)
    double=Q(144,1000)
    wide=Q(536,1000)
    assert wide**10*2**9>=1
    x=min(a+h,single*(a+2*h+c))
    for u,v,w in K:
        x=min(x,wide*(u*a+v*h+w*c))
    if b>=2:
        x=min(x,double*sum(w*mass(b-2,r-i) for i,w in enumerate(C)))
    return x


class Narrow(TestCase):
    def test_allocation(self):
        # Check every upward family of two outside bits directly.
        for flags in product((False,True),repeat=4):
            if any(flags[i] and not flags[i|j] for i in range(4) for j in range(4)):
                continue
            supply=[0]*5
            cost=[0]*5
            for bits,on in enumerate(flags):
                if not on:
                    continue
                for w in range(1,8):
                    if bits or w&1:
                        supply[bits.bit_count()+w.bit_count()-1]+=1
                for i,c in enumerate(K[bits.bit_count()]):
                    cost[bits.bit_count()+i]+=c
            self.assertTrue(all(a>=b for a,b in zip(supply,cost)))

    def test_laws(self):
        h=-P*log(P)-(1-P)*log(1-P)
        for k in K:
            law=(Q(64,100),Q(34,100),Q(2,100))
            self.assertEqual(law[1]+2*law[2],P)
            self.assertGreater(sum(x*log(c/x) for x,c in zip(law,k)),h+Q(9,10))
        c=Q(54,100)
        margin=c*(Q(29,10)+entropy(P))+3*(1-c)*entropy((1-c*(1+P))/(3*(1-c)))-3
        self.assertGreater(margin,Q(357,10000))
        self.assertLess(Q(4552,10000)*Q(784,10000),Q(357,10000))

    def test_ordered(self):
        # Search for a splitting tree violating the strengthened score.
        # Each option records witnesses and the union of assigned queries.
        # Their membership in the true word is tested only at the leaf.
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def beats(words,active,opts,budget,goods):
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
                        if (q&row).bit_count()==1 and q&~row&~goods and (q&~goods).bit_count()==2:
                            after.update((x|(q&row),f|q) for x,f in keep if not f&row)
                    live=tuple(r for r in active if not q&r or q&~r)
                    rest=tuple(r for r in active if not q&r)
                    if beats(hit,live,tuple(sorted(after)),budget-1250,goods) and beats(
                            miss,rest,tuple(sorted(keep)),budget-1250,goods|q):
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
                    self.assertFalse(beats(words,rows,((0,0),),budget,0))

    def test_scanner(self):
        # Adaptive permutations against actual identifying trees.
        # Greedily choose a splitting query with varied widths.
        for d in (2,3):
            n=3*d
            k=d-1
            full=(1<<n)-1
            inputs=[w for w in range(1<<n) if w.bit_count()==d]
            marks=[7<<(3*j) for j in range(k)]
            for salt in range(6):
                @lru_cache(None)
                def query(words):
                    order=sorted(range(1,full),key=lambda u:(
                        abs(u.bit_count()-1-(len(words)+salt)%5),u^salt))
                    return next(u for u in order if 0<sum(bool(w&u) for w in words)<len(words))
                out=set()
                for word in inputs:
                    if not all(word&t for t in marks):
                        continue
                    words=tuple(inputs)
                    perm={}
                    a=used=0
                    def complete():
                        for i,j in zip(sorted(set(range(n))-set(perm)),
                                       sorted(set(range(n))-set(perm.values()))):
                            perm[i]=j
                    while len(words)>1:
                        q=query(words)
                        new=[i for i in range(n) if q>>i&1 and i not in perm]
                        if a<k and len(new)>=3:
                            for j,i in enumerate(new[:3]):
                                perm[i]=3*a+j
                            a+=1
                            hit=True
                            if a==k:
                                complete()
                        else:
                            if used+len(new)>n-3*k:
                                complete()
                            else:
                                for i in new:
                                    perm[i]=3*k+used
                                    used+=1
                            hit=any(q>>i&1 and word>>j&1 for i,j in perm.items())
                        words=tuple(w for w in words if bool(q&w)==hit)
                    if a<k and len(perm)<n:
                        self.assertGreaterEqual(used,2*d-2*a)
                    complete()
                    actual=sum(((word>>j)&1)<<i for i,j in perm.items())
                    self.assertEqual(words,(actual,))
                    self.assertNotIn(actual,out)
                    out.add(actual)

    def test_credit(self):
        # D,E,tests plus rows removed, change of B.
        for d,g,c,delta in ((1,0,2,1),(0,1,1,-1),(0,2,1,-1),(1,0,3,-1)):
            self.assertLessEqual(23890*d+3055*g,10000*c+3890*delta)
            self.assertGreaterEqual(2*d-g,2*delta)
