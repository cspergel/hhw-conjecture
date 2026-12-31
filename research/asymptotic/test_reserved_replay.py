"""Finite checks for RESERVED_REPLAY.md."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations
from math import comb
from random import Random
from unittest import TestCase

from test_forest_clocks import entropy
from test_layer_replay import tree, subsets, trace
from test_wide_timing import mass


class Reserved(TestCase):
    def test_margin(self):
        delta = Q(1,10**8)
        r = Q(103,25)
        self.assertGreater((1+r)*entropy(1/(1+r))-Q(2389,1000)-Q(3055,10000)*r,
                           Q(5,10**6))
        self.assertGreater(1-delta-Q(53,100)*Q(1381,1000),Q(1,4))
        self.assertGreater(Q(1,4)/6,Q(1,32))
        # j+9 <= 2 delta K eventually, e < 3.
        self.assertLess(18/delta,2**31)
        self.assertLess((5+2*(2+31))*delta,Q(1,10**6))
        # A(.4)^2 < .99 < 2^(-.014)
        self.assertLess(Q(2,5)*Q(3,5),Q(49,100)**2)
        self.assertLess(Q(99,100)**500*2**7,1)

    def test_stop_before_virtual_miss(self):
        # One virtual defective in a positive triple, all other
        # positions virtually good. A wide exterior miss can be
        # impossible with j extra defectives.
        j = 8
        g = j+3
        self.assertGreater(g,j+2)
        self.assertLess(g-4,j)
        self.assertLessEqual(g,j+9)
        for j in range(1,40):
            for g in range(j+10,j+32):
                for width in range(1,10):
                    self.assertGreaterEqual(g-width-j,1)

    def test_deletions(self):
        for n in range(2,8):
            for rows in ((),(3,), (3,6) if n>=3 else (1,2)):
                words = [x for x in range(1<<n) if all(x&q for q in rows)]
                for b in range(4):
                    for k in range(b+1,n+2*b+1):
                        z = sum(mass(b,k-b-x.bit_count()) for x in words)
                        lower = sum(mass(b,k-b-1-x.bit_count()) for x in words)
                        need = k-b-len(rows)-min(b,1+381*b//1000)
                        self.assertGreaterEqual(n*lower,need*z)

    def test_conditional_replay(self):
        rng = Random(614)
        repeated = 0
        for n in range(5,10):
            mask = (1<<n)-1
            for k in range(1,n-3):
                for j in range(1,n-k-2):
                    g = n-k
                    bases = [x for x in range(1<<n) if x.bit_count()==k and x&7]
                    actual = [x for x in range(1<<n) if x.bit_count()==k+j and x&7]
                    nodes = {}
                    leaves = dict(tree(actual,mask,rng,nodes))
                    mult = Counter()
                    for base in bases:
                        extra = [y for y in subsets(mask^base) if y.bit_count()==j]
                        images = set()
                        for y in extra:
                            a = y|base
                            mult[a] += 1
                            path = leaves[a]
                            missed = {}
                            used = 0
                            for i, hit in enumerate(path):
                                q = nodes[path[:i]]
                                if q&base:
                                    self.assertTrue(hit)
                                if not hit:
                                    missed[i] = q&~used
                                    used |= q
                            for r in range(1,len(missed)+1):
                                for idx in combinations(missed,r):
                                    for added in subsets(sum(missed[i] for i in idx)):
                                        self.assertNotIn((idx,y|added),images)
                                        images.add((idx,y|added))
                                        self.assertEqual(trace(a|added,nodes,idx),(a,path))
                    repeated += sum(v>1 for v in mult.values())
                    self.assertEqual(sum(mult.values()),len(bases)*comb(g,j))
                    self.assertLessEqual(max(mult.values()),comb(k+j,j))
                    # Path product for the mixture. At a split with counts
                    # l,r its multiplier is sqrt(l+r)/(sqrt(l)+sqrt(r))
                    # divided by sqrt(v). Check its expectation by leaves.
                    total = sum(mult.values())
                    count = Counter()
                    for x,w in mult.items():
                        for i in range(len(leaves[x])+1):
                            count[leaves[x][:i]] += w
                    expectation = 0.
                    for x,w in mult.items():
                        path = leaves[x]
                        product = 1.
                        for i in range(len(path)):
                            h = path[:i]
                            l,r = count[h+(False,)],count[h+(True,)]
                            product *= (l+r)/((l**.5+r**.5)*count[path[:i+1]]**.5)
                        expectation += w*product/total
                    self.assertAlmostEqual(expectation,1.,places=11)
        self.assertGreater(repeated,100)
