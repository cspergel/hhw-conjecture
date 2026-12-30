"""Exact checks for BATCH_MISS.md. Standard library only."""
from fractions import Fraction as F
from math import comb
from unittest import TestCase


def choose(n,k):
    return comb(n,k) if 0<=k<=n else 0


def bounds(t,r,m):
    for j in range(m,2*m+r+1):
        q=sum(comb(r,h)*choose(m,j-h-m)*(1<<max(0,2*m-j+h))
              for h in range(r+1))
        yield j,choose(2*m,j-t-r),q


def works(t,r,m):
    return all(p>=q for _,p,q in bounds(t,r,m))


def log_bounds(x):
    # ln x via twice atanh. All arguments are at least one.
    assert x>=1
    a=(x-1)/(x+1)
    s=2*sum(a**(2*i+1)/(2*i+1) for i in range(40))
    return s,s+2*a**81/(81*(1-a*a))


class Batch(TestCase):
    def test_table(self):
        for r,row in enumerate([[2,4,5,6,8,9],[4,5,7,8,9,11],
                                [6,7,8,10,11,12],[9,9,10,11,13,14]]):
            for t,first in enumerate(row,1):
                self.assertFalse(works(t,r,first-1))
                self.assertTrue(works(t,r,first))
        for t,m in [(50,69),(100,137),(200,273)]:
            self.assertFalse(works(t,0,m-1))
            self.assertTrue(works(t,0,m))

    def test_forest(self):
        for m,limit in [(44,31),(51,37)]:
            for t in range(1,limit+1):
                self.assertTrue(works(t,0,m))
            self.assertFalse(works(limit+1,0,m))

    def test_stars(self):
        def product(rows):
            a=[1]
            for row in rows:
                b=[0]*(len(a)+len(row)-1)
                for i,x in enumerate(a):
                    for j,y in enumerate(row):
                        b[i+j]+=x*y
                a=b
            return a

        for m,pairs in [(1,0),(2,0),(7,0),(40,4),(47,4)]:
            q=product([[0,1,3,1]]*m+[[0,2,1]]*pairs)
            n=len(q)-1
            limit=m+(3 if pairs else 0)
            for t in range(1,limit+1):
                self.assertTrue(all(choose(n,j-t)>=x for j,x in enumerate(q)))
            self.assertTrue(any(choose(n,j-limit-1)<x for j,x in enumerate(q)))

    def test_threshold(self):
        for i in (22267611,22267612):
            z=F(i,10**8)
            d=(1+z)*(2+z)
            a,b=log_bounds((1+z)**2/(z*(2+z)))
            c,e=log_bounds(1/z)
            if i==22267611:
                self.assertLess(d*b-2*c,0)
                self.assertGreater(d/2,F('1.3588064'))
            else:
                self.assertGreater(d*a-2*e,0)
                self.assertLess(d/2,F('1.3588066'))

    def test_sharp_family(self):
        # Enumerate words of the two disjuncts, counting hits and misses.
        for t in range(1,4):
            for r in range(3):
                for m in range(1,4):
                    n=2*m+r+t
                    for j,p,q in bounds(t,r,m):
                        counts=[0,0]
                        for word in range(1<<n):
                            if word.bit_count()!=j:
                                continue
                            hit=bool(word>> (2*m+r))
                            all_on=(word>>(2*m))==(1<<(r+t))-1
                            enough=(word% (1<<(2*m+r))).bit_count()>=j
                            covered=all(word & (3<<(2*i)) for i in range(m))
                            if all_on or (enough and covered):
                                counts[hit]+=1
                        self.assertEqual(counts,[q,p])

    def test_extra_clauses(self):
        # t=1, r=0, m=2. All subfamilies of extra clauses through
        # the gate, after dropping supersets of mandatory triples.
        clauses=[1|(x<<1) for x in range(16) if x&3!=3 and x&12!=12]
        for mask in range(1<<len(clauses)):
            active=[7,25]+[c for i,c in enumerate(clauses) if mask>>i&1]
            counts=[[0,0] for _ in range(6)]
            for word in range(32):
                if all(word&c for c in active):
                    counts[word.bit_count()][word&1]+=1
            self.assertTrue(all(p>=q for q,p in counts))
    def test_patterns(self):
        # T is bits 0,1. Two adjacent pairs use gates 0 and 1.
        # Each mandatory triple contains both gates since they share
        # a vertex. Try optional clauses respecting both covers.
        for adjacent in (False,True):
            n=5 if adjacent else 6
            pairs=[12,24 if adjacent else 48]
            base=[p|3 for p in pairs]
            extras=[e for e in range(1,1<<n)
                    if all(not (e&p) or e&(1<<i) for i,p in enumerate(pairs))
                    and all(e&b!=b for b in base)]
            from itertools import combinations
            for add in combinations(extras,2):
                layers=[[0]*4 for _ in range(n+1)]
                for word in range(1<<n):
                    if all(word&e for e in base+list(add)):
                        layers[word.bit_count()][word&3]+=1
                for q,a,b,_ in layers:
                    self.assertGreaterEqual(2*min(a,b),q)
