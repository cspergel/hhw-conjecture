"""Exhaustive local bounds for the unreviewed REUSE_MATCH draft."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_reuse_witness import law, m, lo, z

c = (1+z)**2 / ((1+z)**2 + 2+z)
d = (1+z)/(2+z)


def rows():
    # Opening, return, peer-zero mask, posterior cap, price in 1e-5.
    yield 2,2,0,c,638
    yield 2,8,0,c,11421
    yield 2,8,1,d,6605
    yield 2,8,4,d,6605
    yield 8,2,0,1-m[8],2810
    yield 8,8,0,d,6605


class Match(TestCase):
    def test_prices(self):
        for i,j,_,cap,price in rows():
            r=lo[j]/m[j]
            cost=(z*r-cap*(1-r))/(1-cap)
            self.assertTrue(F(price,100000)<cost<F(price+1,100000))

    def test_local_constraints(self):
        # Fix exterior labels. The residual positive clauses on the
        # four bits are arbitrary ORs. Inspect all distinct resulting
        # subsets, recording the union of coordinates in the clauses.
        for i,j,zeros,cap,_ in rows():
            peers=5 if i==2 else 1
            eligible=14 if (i,j)==(8,2) else i
            best=F(0)
            for neg in range(16):
                if neg&peers != zeros:
                    continue
                start=frozenset(x for x in law if not x&neg)
                cases={(start,0)}
                for mask in range(1,16):
                    # A clause with a known outside winner was discarded.
                    cases |= {(frozenset(x for x in live if x&mask),u|mask)
                              for live,u in cases}
                for live,u in cases:
                    # Here the recorded hits all need their local parts.
                    free=[x for x in live if not (x&i and x&eligible&u)]
                    if free:
                        p=sum(law[x] for x in free if x&i)/sum(law[x] for x in free)
                        best=max(best,p)
                        self.assertLessEqual(p,cap)
            self.assertEqual(best,cap)
