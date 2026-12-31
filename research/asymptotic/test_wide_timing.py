"""Small checks for WIDE_TIMING.md. All arithmetic is rational."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from unittest import TestCase
from math import comb

from test_forest_clocks import log
from test_star_returns import C

K=((1,4,5),(2,Q(3,2),1),(2,3,1))
P=Q(38,100)
RHO=Q(381,1000)
# Upward-rounded discounts. The ratio argument works for any
# positive discounts. These integers keep finite tests inexpensive.
ACTIONS=((1,(1,1),Q(1)),(1,(1,2,1),Q(735,1000)),
         (2,C,Q(144,1000)),
         (1,(1362,2191,2191),Q(562,10**6)))+tuple(
             (1,k,Q(562,1000)) for k in K)


@lru_cache(None)
def mass(b,r):
    if not 0<=r<=min(b,1+RHO*b):
        return 0
    if not b:
        return Q(1)
    return min(d*sum(v*mass(b-k,r-j) for j,v in enumerate(row))
               for k,row,d in ACTIONS if k<=b)


class Timing(TestCase):
    def test_local(self):
        for k,row,_ in ACTIONS:
            for j in range(len(row)-1):
                self.assertLessEqual((j+1)*row[j+1],(4*k-j)*row[j])
        for b in range(1,81):
            for r in range(1,b+1):
                self.assertLessEqual(r*mass(b,r),(4*b-r+1)*mass(b,r-1))
                self.assertEqual(mass(b,r)>0,r<=1+RHO*b)
        for flags in product((False,True),repeat=4):
            if any(flags[i] and not flags[i|j] for i in range(4) for j in range(4)):
                continue
            supply=[0]*5
            demand=[0]*5
            for i,on in enumerate(flags):
                if on:
                    for t in range(1,8):
                        if i or t&1:
                            supply[i.bit_count()+t.bit_count()-1]+=1
                    for j,v in enumerate(K[i.bit_count()]):
                        demand[i.bit_count()+j]+=v
            self.assertTrue(all(x>=y for x,y in zip(supply,demand)))

    def test_constants(self):
        law=[Q(i,100) for i in (66,30,4)]
        self.assertEqual(sum(i*x for i,x in enumerate(law)),P)
        h=-P*log(P)-(1-P)*log(1-P)
        for row in K:
            self.assertGreater(sum(x*log(v/x) for x,v in zip(law,row)),h+Q(834,1000))
        beta=Q(19,100)
        self.assertGreater((1+beta)**4,2)
        self.assertGreater(Q(126,100)**3,2)
        self.assertGreater(1-2*beta-Q(53,100)*(RHO-beta*(2-RHO)),Q(581,1000))
        self.assertLess(RHO,Q(26,100)*(2-RHO))

    def test_weighted_swaps(self):
        # Two arbitrary positive clauses, with conditioning on
        # any number of initial misses represented by a smaller n.
        for n in range(1,6):
            masks=range(1,1<<n)
            for size in range(3):
                for rows in combinations(masks,size):
                    words=[w for w in range(1<<n) if all(w&q for q in rows)]
                    for b in range(4):
                        for d in range(b,2*b+n+1):
                            g=n+3*b-d
                            a=d-b-size
                            if a<=0 or not g:
                                continue
                            weights=[mass(b,d-b-w.bit_count()) for w in words]
                            total=sum(weights)
                            if not total:
                                continue
                            for i in range(n):
                                miss=sum(v for w,v in zip(words,weights) if not w>>i&1)
                                self.assertLessEqual(miss*a,(total-miss)*(g+2*b))

    def test_conditional(self):
        for n in range(2,6):
            for row in range(1,1<<n):
                words=[w for w in range(1<<n) if w&row]
                for b in range(4):
                    for d in range(b,2*b+n+1):
                        g=n+3*b-d
                        data=[(w,d-b-w.bit_count(),mass(b,d-b-w.bit_count())) for w in words]
                        for k in range(2,n+1):
                            q=(1<<k)-1
                            lhs=rhs=0
                            for w,r,v in data:
                                if not w&q:
                                    moves=sum(bool(((w^(1<<x))|(1<<z))&row)
                                              for x in range(n) if w>>x&1 for z in range(k))
                                    lhs+=v*(moves+k*r)
                                elif (w&q).bit_count()==1:
                                    rhs+=v*(g+2*b-k+1)
                            self.assertLessEqual(lhs,rhs)

    def test_rare_defective(self):
        for s in range(2,100):
            self.assertEqual(sum(not (1<<i)&((1<<(s//2))-1) for i in range(s)),
                             s-s//2)

    def test_joint_score(self):
        # Search for a splitting tree violating the strengthened score.
        # Each option records witnesses and the union of assigned queries.
        # Their membership in the true word is tested only at the leaf.
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def beats(words,active,opts,budget,goods,hits):
                if len(words)==1:
                    return 1390*max(x.bit_count()//2 for x,_ in opts
                                 if not x&~words[0])<=budget
                # Following hits always respects timing.
                if budget<0:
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
                    w=(q&~goods).bit_count()
                    g=n-d-goods.bit_count()
                    v=g+2*b
                    illegal=w>=3 and (v+max(0,d-b-hits))**w>2*v**w
                    if beats(hit,live,tuple(sorted(after)),budget-500,goods,hits+1) and (
                            illegal or beats(miss,rest,tuple(sorted(keep)),budget-500,goods|q,hits)):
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
                    beats.cache_clear()
                    if not total:
                        continue
                    threshold=2**(917*b-500)*total**500
                    budget=-1
                    while 2**(budget+1)<threshold:
                        budget+=1
                    self.assertFalse(beats(words,rows,((0,0),),budget,0,0))
