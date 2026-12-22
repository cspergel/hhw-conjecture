"""Rational checks for RENEWAL.md. These do not verify adaptive transfer."""
from fractions import Fraction as F
from unittest import TestCase
from test_masks import miss
from test_restart import free,leaf
from test_lineage import g

lo=F(467,1000)
hi=F(530,1000)
qd=F(358,1000)
cap=F(702,1000)
cut=F(425,1000)

def next_rate(mask,y):
    other=10-mask
    return (miss(4)-y*miss(4|mask)/miss(mask))/(1-y)*miss(other)


class Renewal(TestCase):
    def test_alternating(self):
        for mask,lower,upper in [(2,467,532),(8,468,530)]:
            for endpoint in [lower,upper]:
                q=next_rate(mask,F(endpoint,1000))
                self.assertGreater(q,F(468,1000))
                self.assertLess(q,F(484,1000))
                self.assertGreater(q,F(467+int(mask==2),1000))

    def test_weights(self):
        self.assertLess(free-cut,F(385,1000))
        self.assertLess(free-qd,F(385+67,1000))
        self.assertLess(leaf,cap)
        self.assertLess(1-qd,F(643,1000))
        # Maximum at the lower wing endpoint and upper pendant endpoint.
        for t,v,r in [(F(13,10),1-qd,F(904,1000)),
                      (F(1354,1000),F(385,1000)/lo,F(993,1000))]:
            self.assertGreater(t,cap*v)
            self.assertLess(1,2*v)
            self.assertLess((1-lo)*t+lo*cap*v,r)
            self.assertLess(1-hi+hi*2*v,t*r)
        charge=(F(67,1000)+lo-qd)/lo
        self.assertLess(charge,F(377,1000))
        B=F(2342,10**7)/g
        self.assertGreater(F(96,1000)*B/F(13,10),F(429,100000))
        self.assertGreater(F(7,1000)*B/F(1354,1000),F(3,10000))
        self.assertGreater((1-charge)/F(1354,1000),F(46,100))

    def test_reuse_thresholds(self):
        wing=lo/miss(2)
        pendant=F(468,1000)/miss(8)
        self.assertGreater(wing,F(639,1000))
        self.assertGreater(pendant,F(739,1000))
        self.assertLess((free-qd)/(1-qd),F(705,1000))
        self.assertLess((leaf-cut)/(1-cut),F(482,1000))
        self.assertLess((leaf-free*cut)/(1-cut),F(622,1000))
        self.assertLess(F(235,1000)/(1+3*F(235,1000)+F(235,1000)**2)/(1-leaf),F(45,100))
        # Untouched pendant recipient, after arbitrary outside evidence.
        for bit in [1,2,4,8]:
            self.assertLess(miss(bit),pendant)
            self.assertLess((miss(bit)-miss(bit|8))/(1-miss(8)),pendant)
