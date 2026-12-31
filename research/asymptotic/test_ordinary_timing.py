"""Exact certificate for ORDINARY_TIMING.md, including the finite proof."""
from fractions import Fraction as Q
from math import comb, prod
from unittest import TestCase

CAP = Q(401, 200)
GAIN = Q(21, 20)
SCALE = 10**6
# Bounds for 2^.834, 2^.3892 and 2^(-1.132).
POWERS = ((417,500), (973,2500), (-283,250))


def bracket(p, q):
    # Integer bisection on rational powers of two, no floats.
    lo, hi = 0, 2*SCALE
    target = SCALE**q * 2**max(p, 0)
    while hi-lo > 1:
        mid = (lo+hi)//2
        if mid**q * 2**max(-p, 0) <= target:
            lo = mid
        else:
            hi = mid
    return Q(lo,SCALE), Q(hi,SCALE)


def rows(factors):
    # V(b,r) = 2^(.834 b) U(b,r).
    s, t, u = factors
    actions = [(1, (s,s)), (1, (t,2*t,t)),
               (2, tuple(u*i for i in (5,14,14,6,1))),
               (1, (Q(1362,1000),Q(2191,1000),Q(2191,1000))),
               (1, (1,4,5)), (1, (2,Q(3,2),1)), (1, (2,3,1))]
    v = {(0,0): Q(1)}
    for b in range(1,100):
        for r in range(min(b,1+381*b//1000)+1):
            v[b,r] = min(sum(c*v.get((b-k,r-j),0)
                             for j,c in enumerate(row))
                         for k,row in actions if k <= b)
    return v


class OrdinaryTiming(TestCase):
    def test_finite_certificate(self):
        lower, upper = zip(*(bracket(*pair) for pair in POWERS))
        low, high = rows(lower), rows(upper)
        true = [1]
        for b in range(1,100):
            new = [0]*(len(true)+2)
            for j,c in enumerate(true):
                for i,x in enumerate((3,3,1)):
                    new[j+i] += c*x
            true = new
            # Solve all intercept >= lambda * slope simultaneously.
            left, right = Q(0), None
            for r in range(b+1):
                if (b,r) not in high:
                    continue
                intercept = Q(true[r],2**b)-GAIN*high[b,r]
                slope = (CAP-1)*high[b,r] - sum(
                    comb(10,j)*low.get((b,r-j),0) for j in range(1,11))
                if slope < 0:
                    left = max(left,intercept/slope)
                elif slope > 0:
                    bound = intercept/slope
                    right = bound if right is None else min(bound,right)
                else:
                    self.assertGreaterEqual(intercept,0)
            self.assertIsNotNone(right)
            self.assertLessEqual(left,right,b)

    def test_large_certificate(self):
        self.assertGreater(sum(comb(10,j)*prod(
            (Q(292,1000)-(Q(4,100)+i)/100)/4 for i in range(j))
            for j in range(7)), CAP)
        self.assertGreater(Q(3,2)**125,2**73)
        self.assertGreater(2**2,GAIN**25)

    def test_prefix_gain(self):
        self.assertGreater(Q(1072,1000)**10,2)
        self.assertGreater((2*(1-1/CAP))**1000,2**3)
        self.assertGreater((2*GAIN/CAP)**1000,2**60)

    def test_suffix_example(self):
        for k in range(1,11):
            w = 2**(k-1)
            self.assertLessEqual((2*w)**w,2*(2*w-1)**w)
