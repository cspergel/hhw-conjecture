"""Finite checks for GLOBAL_EXITS.md."""
from fractions import Fraction as Q
from itertools import combinations, product
from unittest import TestCase

class Exits(TestCase):
    def test_star_boundary(self):
        y=Q('.845291')
        self.assertLess(y**12500*2**3031,1)
        self.assertLess(8*y*y*(y*(1-y)**2+1-y),1)
        self.assertLess(Q(1,9)+Q(8,729),Q(1,8))
        eta=2*(Q('.75752')-Q('.70'))/3
        self.assertLess(eta,Q('.0383466667'))
        self.assertEqual(Q('.70')+eta/2,Q('.75752')-eta)
        for u in (Q('.70'),Q('.70')+eta/2,Q('.75752')):
            for w in (Q('.70'),Q('.75752')):
                if abs(u-w)>(eta/2 if u>=w else eta):continue
                for x in (-1,2):
                    self.assertGreaterEqual((w-u)*x,-eta)

    def test_counterexample_to_terminal_refund(self):
        for c in range(1,6):
            stars=[(3<<(3*i),5<<(3*i)) for i in range(c)]
            for spare in (0,2):
                feasible=[]
                for bits in combinations(range(3*c+spare),c):
                    d=sum(1<<i for i in bits)
                    if all(d&a and d&b for a,b in stars):feasible.append(d)
                self.assertEqual(feasible,[sum(1<<(3*i) for i in range(c))])

    def test_direct(self):
        # Enumerate three-query sequences on six labels up to relabeling
        # of the first query, including duplicates, skips and padding.
        count=0
        for j in range(1,5):
            for k,x,y in product(range(1,7),range(1,64),range(1,64)):
                d=g=hits=t=0
                selected=[]
                for pool in ((1<<k)-1,x,y):
                    if pool&d:continue
                    live=pool&~g
                    if not live:continue
                    t+=1
                    if live.bit_count()<=3:
                        g|=live
                    else:
                        chosen=sum([1<<i for i in range(6) if live>>i&1][:j])
                        self.assertFalse(chosen&(d|g))
                        self.assertTrue(all(not a&pool for a in selected))
                        selected.append(chosen)
                        d|=chosen
                        hits+=1
                self.assertEqual(d.bit_count(),j*hits)
                self.assertFalse(d&g)
                for u in (70000,75752):
                    self.assertGreaterEqual(100000*t+(251504*j-100000)*hits,
                        (100000+2*u)*d.bit_count()+(100000-u)*g.bit_count())
                count+=1
        print("direct path samples",count)
