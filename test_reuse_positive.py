"""Rational checks for REUSE_POSITIVE. No rolling-policy assumptions tested."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

from test_reuse_witness import law, lo, m, z


def price(i, zeros, query):
    # Unnormalized by the mass of the current branch.
    live = {x:w for x,w in law.items() if not x & zeros}
    pos = {x:w for x,w in live.items() if x & query}
    neg = {x:w for x,w in live.items() if not x & query}
    p = 1-m[i]

    def potential(row):
        return max(0, sum(w*(bool(x&i)-p) for x,w in row.items())) / m[i]

    inc = sum(w for x,w in pos.items() if x&i)+potential(neg)-potential(live)
    return inc, sum(pos.values())


class Positive(TestCase):
    def test_every_local_split(self):
        for i,limit in [(2,41907),(8,55258)]:
            indirect = []
            for zeros,q in product(range(16),repeat=2):
                inc,h = price(i,zeros,q)
                self.assertTrue(0 <= inc <= h)
                if not q&i and h:
                    indirect.append(inc/h)
                if not zeros and q==i:
                    self.assertEqual(inc,h)
                    self.assertGreater(h,0)
            self.assertTrue(F(limit-1,100000)<max(indirect)<F(limit,100000))

    def test_return_prices(self):
        for i,j,bound in [(2,2,7253),(2,8,14157),(8,2,2810),(8,8,12319)]:
            r = lo[j]/m[j]
            p = 1-m[i]
            c = ((p+z)*r-p)/m[i]
            self.assertTrue(F(bound,100000)<c<F(bound+1,100000))

    def test_pooled_order(self):
        # First wing's block has a prior miss on the other wing.
        # Test its pendant together with a second block's wing.
        states = [(2,4,8),(8,0,2)]
        def run(order):
            reach = F(1)
            bill = F(0)
            for i,zeros,q in order:
                total = sum(w for x,w in law.items() if not x&zeros)
                inc,h = price(i,zeros,q)
                bill += reach*inc/total
                reach *= 1-h/total
            return 1-reach,bill
        a,b = run(states)
        c,d = run(reversed(states))
        self.assertEqual(a,c)
        self.assertTrue(0<b<d<a<1)
        pairs = {(x,y):w*v for x,w in law.items() if not x&4
                 for y,v in law.items()}
        self.assertEqual(a,sum(w for (x,y),w in pairs.items() if x&8 or y&2)
                         / sum(pairs.values()))
