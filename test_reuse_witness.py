"""Unreviewed local comparisons for REUSE_WITNESS. No adaptive transfer claimed."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

z = F(235, 1000)
s = 1 / (1 + z)
beta = F(853, 1000)
law = {i: z**i.bit_count() for i in range(16) if i & 7 and i & 9}
m = {b: sum(v for i,v in law.items() if not i & b)/sum(law.values())
     for b in (2,8)}
lo = {2:F(467,1000), 8:F(468,1000)}
hi = {2:F(532,1000), 8:F(530,1000)}

def residual(q,b):
    return q*(1-m[b])/(1-q*m[b])

def disclosed(q,companion):
    # Conditional old-zero probability given the OR hit and a separate hit.
    zero=total=0
    for i,p in law.items():
        for old,c in product(range(2),repeat=2):
            if not (old or i&2 or (companion and c)):
                continue
            if not (c if companion else i&2):
                continue
            w=p*(1-q if old else q)*(1-q if c else q)
            total+=w
            if not old:
                zero+=w
    return zero/total

class Witness(TestCase):
    def test_thresholds(self):
        self.assertGreater(lo[2]/m[2], F(639,1000))
        self.assertGreater(lo[8]/m[8], F(739,1000))
        for b in m:
            self.assertLess(residual(s,b), F(610,1000))
        self.assertLess(residual(beta,2), F(610,1000))
        self.assertLess(residual(beta,8), F(681,1000))
        for b in m:
            r=lo[b]/m[b]
            self.assertGreater(z*r/(1-r), F(415 if b==2 else 665,1000))

    def test_intervening_hits(self):
        # b is the first recipient. Extra ORs all contain the old bit.
        # Sum over both values of a nuisance bit with arbitrary bias.
        for b,q,v in product(m,(s,beta),(F(1,10),F(9,10))):
            for mask in range(16):
                zero=total=0
                for i,p in law.items():
                    for old,e in product(range(2),repeat=2):
                        if not (old or i&b) or not (old or e or i&mask):
                            continue
                        w=p*(1-q if old else q)*(1-v if e else v)
                        total+=w
                        if not old:
                            zero+=w
                self.assertLessEqual(zero/total,residual(q,b))

    def test_boundaries(self):
        # General flip cap allows pendant followed by wing.
        q=F(835,1000)
        self.assertLess(q,beta)
        for b,p in [(8,q*m[8]),(2,residual(q,8)*m[2])]:
            self.assertTrue(lo[b]<p<hi[b])
        # A separate positive observation of the recipient restores q.
        q=F(66,100)
        self.assertTrue(lo[2]<q*m[2]<hi[2])
        self.assertLess(residual(q,2)*m[2],lo[2])
        self.assertEqual(disclosed(q,False),q)
        # A two-item mask can shed its companion after a positive disclosure.
        q=F(80,100)
        self.assertTrue(lo[2]<q*q*m[2]<hi[2])
        # Use a second, independent companion on the next attempt.
        self.assertEqual(disclosed(q,True),q)
