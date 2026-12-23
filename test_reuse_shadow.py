"""Checks for the unreviewed REUSE_SHADOW draft."""
from fractions import Fraction as F
from itertools import product
from math import log2
from unittest import TestCase

from test_reuse_witness import law, lo, m, z


def log_bounds(x):
    # Natural log via atanh, with a two-sided absolute remainder.
    t = (x-1)/(x+1)
    v = 2*sum(t**k/k for k in range(1, 32, 2))
    err = 2*abs(t)**33/(33*(1-t*t))
    return v-err, v+err


def entropy(weights):
    total = sum(weights)
    return -sum(float(w/total)*log2(w/total) for w in weights if w)


def kl(actual, reference):
    return sum(float(w)*log2(w/reference[x]) for x,w in actual.items() if w)


class Shadow(TestCase):
    def test_prices(self):
        for i,j,c in [(2,2,2610),(2,8,12847),(8,2,267),(8,8,6902)]:
            p = 1-m[i]
            r = lo[j]/m[j]
            b = z*r/(1-r)
            self.assertTrue(0 < p < b < 1)
            a = log_bounds(b/p)[0]
            d = log_bounds((1-b)/(1-p))[0]
            self.assertGreater(a, 0)
            self.assertLess(d, 0)
            self.assertGreater(z*r*(a-d)+(1-r)*d, F(c,100000)*log_bounds(F(2))[1])

    def test_pool_and_retire(self):
        # Two automatic opening hits (sources fixed to one).
        # Condition two fresh blocks and an outside bit on total five.
        base = {x:w/sum(law.values()) for x,w in law.items()}
        prior = {(x,y):base[x]*base[y] for x,y in product(base,repeat=2)}
        outside = [1/(1+z),z/(1+z)]
        rows = [{k:w*outside[u] for k,w in prior.items()
                 if sum(x.bit_count() for x in k)+u == 5} for u in (0,1)]
        mass = sum(map(sum,(r.values() for r in rows)))
        marginal = {u:sum(row.values())/mass for u,row in enumerate(rows)}
        cost = kl(marginal, outside)
        for u,row in enumerate(rows):
            post = {k:w/sum(row.values()) for k,w in row.items()}
            initial = kl(post, prior)
            cost += float(marginal[u])*initial
            # Known outside one masks the entire OR.
            cells = [{(x,y):w for (x,y),w in post.items()
                      if bool(u or x&2 or y&8) == answer} for answer in (0,1)]
            probs = [sum(c.values()) for c in cells]
            self.assertEqual(entropy(probs) == 0, bool(u))
            spent = 0
            for cell,q in zip(cells,probs):
                if not q:
                    continue
                joint = {k:w/q for k,w in cell.items()}
                first = {x:sum(w for (a,_),w in joint.items() if a==x) for x in base}
                bill = kl(first, base)
                for x,v in first.items():
                    if v:
                        rest = {y:w/v for (a,y),w in joint.items() if x==a}
                        bill += float(v)*kl(rest, base)
                self.assertAlmostEqual(bill, kl(joint,prior))
                spent += float(q)*bill
            self.assertAlmostEqual(spent, initial+entropy(probs))
        self.assertAlmostEqual(cost, -log2(mass))
