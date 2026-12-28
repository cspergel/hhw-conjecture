"""Rational lower bounds for SWITCH_EXIT.md, using directed logarithms."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import P, Q, lg

E=F(1,10**19)


def bound(mask,forced,covered,r,top,contract=False):
    # mask uses low bits. In the contraction, discard one orientation.
    k=forced.bit_count()
    assert k<=1
    if contract:
        assert mask==3 and not covered and not forced&3
    coeff=[F(0)]*4
    for word in range(1,8):
        if word&forced!=forced:
            continue
        hit=bool(covered or word&mask)
        if contract and word&3==2:
            continue
        w=word.bit_count()
        factor=2**(1+int(not k)+int(contract and hit))
        coeff[w]+=factor*(1-r if hit else r)*P**(w-k)*(Q-E)**(3-w)
    # Intervals around the exact mean and hence each mass.
    m=1+2*P if k else F(1,2)+4*P
    masses=(2-m+top,m-1-2*top,top)
    total=0
    for mass,c in zip(masses,coeff[1:]):
        lo,hi=mass-4*E,mass+4*E
        assert lo>0
        log=lg(c/hi)
        total+=min(lo*log,hi*log)
    return total


def independent(r):
    return 1+Q*lg(r)+(P+E)*lg(1-r)


class Exit(TestCase):
    def test_interval(self):
        self.assertTrue(3-4*(P+E)>0)
        self.assertLess((3-4*(P+E))**2,5)
        self.assertGreater((3-4*P)**2,5)

    def test_one(self):
        for odds,top,a,b,c,threshold in [
                (88,135,181,2665,-21540,83),
                (90,121,200,2425,-24171,82),
                (30,206,-2011,-5036,3903,5640)]:
            r=F(odds,100)
            self.assertGreater(bound(1,0,False,r,F(top,10000)),F(a,10000))
            self.assertGreater(independent(r),F(b,10000))
            self.assertGreater(1+lg(1-r)-F(951,10000),F(c,10000))
            self.assertGreater((10000-threshold)*min(a,b)+threshold*c,0)

    def test_two(self):
        r=F(1,4)
        self.assertGreater(bound(3,0,False,r,F(179,10000)),F('.2159'))
        self.assertGreater(1+lg(1-r)-F('.0951'),F('.4898'))
        # Forced outside, independent bits, q^2 probability of miss.
        self.assertGreater(1+Q**2*lg(r)+(1-(Q-E)**2)*lg(1-r),F('-.453'))
        self.assertGreater(68*2159-32*4530,0)

    def test_projection(self):
        for forced,top,minimum in [(0,233,183),(4,550,454)]:
            val=bound(3,forced,False,F(1,2),F(top,10000),True)
            self.assertGreater(val,F(minimum,10000))
            # Dropping the depth bonus would lose the inequality.
            plain=bound(3,forced,False,F(1,2),F(top,10000))
            self.assertLess(plain,val)
