"""Finite checks for WITNESSES.md, independent of the weighted policies."""
from functools import cache
from itertools import combinations
from fractions import Fraction as Q
from unittest import TestCase

def subsets(n):
    return range(1 << n)

def cover(pools,n):
    return min((x for x in subsets(n) if all(x & p for p in pools)),
               key=int.bit_count)

def reduce_history(yes,goods,fixed=0):
    live={x & ~goods for x in yes if not x & fixed}
    assert 0 not in live
    forced=sum(x for x in live if x.bit_count()==1)
    return forced,{x for x in live if not x & forced}

def partial(n,u):
    # All unrestricted adaptive trees, with the tester free to stop anywhere.
    # Stronger target t >= af + bG, slopes scaled by 1000.
    @cache
    def solve(states):
        both=(1<<n)-1
        either=0
        for x in states:
            both &= x
            either |= x
        best=-(1000+2*u)*both.bit_count()-(1000-u)*(n-either.bit_count())
        for pool in range(1,1<<n):
            hit=tuple(x for x in states if x&pool)
            miss=tuple(x for x in states if not x&pool)
            if hit and miss:
                best=min(best,1000+max(solve(hit),solve(miss)))
        return best
    return solve(tuple(subsets(n)))

class Witnesses(TestCase):
    def test_swaps(self):
        pairs=[3,12,48]
        extra=[x for x in subsets(7) if x.bit_count()>=2]
        for family in combinations(extra,2):
            edges=set()
            for pool in family:
                if pool&64 or any(pool&p==p for p in pairs):continue
                i,j,*_=[i for i,p in enumerate(pairs) if p&pool]
                edges.add((1<<i)|(1<<j))
            keep=max((x for x in subsets(3) if all(x&e!=e for e in edges)),
                     key=int.bit_count)
            self.assertGreaterEqual(keep.bit_count()*(3+2*len(edges)),9)
            chosen=[p for i,p in enumerate(pairs) if keep>>i&1]
            outside=127^sum(chosen)
            # Fix the complement identically, then try every orientation.
            for bits in subsets(len(chosen)):
                x=outside|sum((p&-p) << ((bits>>i)&1) for i,p in enumerate(chosen))
                self.assertEqual(x.bit_count(),7-len(chosen))
                self.assertTrue(all(x&p for p in (*family,*pairs)))

    def test_partial(self):
        for u in (0,1,250,499,500,501,600,696,697,700,850,999,1000):
            self.assertEqual(partial(4,u),0)

    def test_checkpoint(self):
        # All nonempty old positive pools on six labels, choose one
        # private witness. Try every new positive and negative combination.
        n=6
        exact=[x for x in subsets(n) if x.bit_count()==3]
        cases=0
        for old in range(1,1<<n):
            prior=old & -old
            for yes in range(1,1<<n):
                for no in subsets(n):
                    if no&prior or not yes&~no:continue
                    f,pools=reduce_history([yes],no,prior)
                    _,glob=reduce_history([yes,old],no)
                    self.assertLessEqual(pools,glob)
                    cert=prior|f|cover(pools,n)
                    self.assertTrue(cert&old and cert&yes and not cert&no)
                    if no.bit_count()>2:continue
                    paths=[x for x in exact if x&prior and x&yes and not x&no]
                    self.assertTrue(any(x&cert==cert for x in paths))
                    for p in pools:
                        for j in range(n):
                            if p>>j&1:
                                self.assertEqual({x>>j&1 for x in paths},{0,1})
                    cases+=1
        print("checkpoint histories",cases)

    def test_many_positives(self):
        for yes in combinations(range(1,16),3):
            for no in subsets(4):
                allowed=[x for x in subsets(4) if not x&no and all(x&p for p in yes)]
                if not allowed:continue
                f,pools=reduce_history(yes,no)
                cert=f|cover(pools,4)
                self.assertIn(cert,allowed)
                self.assertEqual(cert.bit_count(),min(x.bit_count() for x in allowed))
                forced=15
                for x in allowed:forced &= x
                self.assertEqual(f,forced)

    def test_arithmetic(self):
        self.assertLess((2*Q(8,9)**10)**2,Q(1,2))
        self.assertLess(22*Q(33,32)/1024,Q('.023'))
        self.assertGreater(Q('.304')**2,4*Q('.023'))
        self.assertLess(3*Q('.023')+Q('.304')+Q(3,24)+Q(2,32),Q(2,3))
        for H in (1,3,10):
            def phi(v):
                return Q(max(v,0)**2,2*H) if v<=H else v-Q(H,2)
            for v in range(-12,15):
                u=Q(min(max(0,v),H),H)
                for x in range(-15,16):
                    self.assertLessEqual(phi(v+x)-phi(v),u*x+Q(x*x,2*H))

    def test_packing(self):
        # Exhaustive small hypergraphs. Check the alteration bound directly
        # for a range of cutoffs, including nonempty large-pool families.
        n=5
        edges=[x for x in subsets(n) if x.bit_count()>=2]
        for pools in combinations(edges,3):
            r=cover(pools,n).bit_count()
            for k in (2,3,4):
                small=[p for p in pools if p.bit_count()<=k]
                large=[p for p in pools if p.bit_count()>k]
                union=count=0
                for p in small:
                    if not union&p:
                        union|=p
                        count+=1
                for prob in (Q(0),Q(1,5),Q(1,2)):
                    price=n*prob+sum((1-prob)**p.bit_count() for p in large)
                    self.assertLessEqual(r,k*count+price)
