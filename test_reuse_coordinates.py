"""Exhaust the coordinate sets and posterior caps in REUSE_COORDINATES."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_reuse_witness import law, m, z, lo


def peak(i,S):
    def prob(v):
        sub = {x:w for x,w in law.items() if x&S == v}
        return sum(w for x,w in sub.items() if x&i)/sum(sub.values())
    return max(prob(v) for v in {x&S for x in law})


class Coordinates(TestCase):
    def test_minimal_and_maximal(self):
        # Opening and return, minimal enabling sets, maximal free sets.
        for i,j,needed,free in [
            (2,2,[1,2,12],[4,8]),
            (2,8,[2,5],[9,12]),
            (8,2,[1,2,4,8],[0]),
            (8,8,[1,8],[6]),
        ]:
            r=lo[j]/m[j]
            for S in range(16):
                high=peak(i,S)>=z*r/(1-r)
                self.assertEqual(high,any(S&a==a for a in needed))
                self.assertEqual(not high,any(S&a==S for a in free))

    def test_discount(self):
        for i,j,sets,c in [(2,2,[4,8],638),(2,2,[4],6057),
                           (8,2,[0],2810),(2,8,[9,12],5348),(8,8,[6],5348)]:
            r=lo[j]/m[j]
            p=max(peak(i,S) for S in sets)
            scale=max(p,1-p)
            price=(z*r-p*(1-r))/scale
            self.assertTrue(F(c,100000)<price<F(c+1,100000))
            # Following free exposure, check every sequence of local
            # negatives (union Z) and the next local OR R.
            for T in sets:
                for v in {x&T for x in law}:
                    prior={x:w for x,w in law.items() if x&T==v}
                    def potential(row):
                        return max(0,sum(w*(bool(x&i)-p) for x,w in row.items()))/scale
                    self.assertEqual(potential(prior),0)
                    for Z,R in product(range(16),repeat=2):
                        pre={x:w for x,w in prior.items() if not x&Z}
                        hit={x:w for x,w in pre.items() if x&R}
                        miss={x:w for x,w in pre.items() if not x&R}
                        reveal=sum(w for x,w in hit.items() if x&i)*(1-p)/scale
                        self.assertTrue(0<=reveal+potential(miss)-potential(pre)
                                        <=sum(hit.values()))
