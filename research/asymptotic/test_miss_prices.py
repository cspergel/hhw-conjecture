"""Finite checks for MISS_PRICES.md, with exact rational probabilities."""
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random
from unittest import TestCase
from test_layer_replay import subsets, tree

def factor(rows,pool,q):
    # Inclusion-minimal rows only. Choose an eligible row for the bound.
    rows={r for r in rows if not any(s!=r and s&r==s for s in rows)}
    best=Q(1)
    for r in rows:
        rest=r&~pool
        if not any(rest&s for s in rows if s!=r):
            best=min(best,(1-q**rest.bit_count())/(1-q**r.bit_count()))
    return best*q**pool.bit_count()

class Prices(TestCase):
    def test_constants(self):
        r=Q(3,2)
        self.assertEqual([r*w-r**w for w in range(1,5)],
                         [0,Q(3,4),Q(9,8),Q(15,16)])
        # ln(3/2) >= 2/5, exp(a)-1 >= a.
        self.assertGreater(Q(2,5)*r**5/(1+r**5/1000),3)
        self.assertGreater(r**5-32*Q(1,1000),Q(151,20))
        for w in (1,2,3,4):
            self.assertGreaterEqual(min(8,r**w*Q(5,3))-r*w,Q(3,4))
        self.assertGreater(min(8,r**4*Q(19,15))-6,Q(2,5))
        self.assertEqual([r**w*Q(19,15) for w in (2,3)],[Q(57,20),Q(171,40)])
        self.assertEqual(r**2*Q(19,9),Q(19,4))

    def test_private_remainder(self):
        bits=list(range(1,16))
        weights={a:2**(4-a.bit_count()) for a in range(16)}
        for k in range(4):
            for rows in combinations(bits,k):
                valid={a:w for a,w in weights.items() if all(a&r for r in rows)}
                for pool in bits:
                    m=sum(w for a,w in valid.items() if not a&pool)
                    self.assertLessEqual(Q(m,sum(valid.values())),factor(rows,pool,Q(2,3)))

    def test_adaptive_layer(self):
        # Algebraic multiplier with exp(a)=1+z. Test product expectation
        # before conditioning, then on the exact layer including leaf goods.
        rng=Random(773)
        for n in range(3,10):
            for k in range(1,n):
                mask=(1<<n)-1
                words=[a for a in subsets(mask) if a.bit_count()==k]
                nodes={}
                tree(words,mask,rng,nodes)
                q=Q(n-k,n)
                z=Q(1,19)
                average=layer=Q(0)
                for a in subsets(mask):
                    history=()
                    rows=[]
                    covered=0
                    value=Q(1)
                    while history in nodes:
                        pool=nodes[history]&~covered
                        hit=bool(a&pool)
                        value/=1+z
                        if hit:
                            rows.append(pool)
                        else:
                            value*=1+z/factor(rows,pool,q)
                            covered|=pool
                            rows=[r&~pool for r in rows]
                        history+=(hit,)
                    average+=value*(1-q)**a.bit_count()*q**(n-a.bit_count())
                    if a.bit_count()==k:
                        u=n-k-covered.bit_count()
                        layer+=value*q**(-u)
                self.assertLessEqual(average,1)
                self.assertLessEqual(layer*(1-q)**k*q**(n-k),1)
                self.assertLessEqual(layer,(n+1)*comb(n,k))
