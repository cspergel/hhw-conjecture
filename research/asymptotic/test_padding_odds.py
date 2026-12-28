"""Rational interval checks for PADDING_ODDS.md, no floating point."""
from fractions import Fraction as F

from unittest import TestCase


def ln(x):
    # 1 <= x <= 2, truncate the atanh expansion after 24 terms.
    assert 1 <= x <= 2
    y = (x-1)/(x+1)
    a = sum(2*y**j/j for j in range(1,48,2))
    return a, a+2*y**49/(49*(1-y*y))


def log(x):
    x = F(x)
    assert x > 0
    k = 0
    while x<1:
        x *= 2
        k -= 1
    while x>2:
        x /= 2
        k += 1
    a,b = ln(x)
    c,d = ln(F(2))
    # Round the lower bound down at 12 decimal places.
    return k+F((a*10**12)//d,10**12)


def h(x):
    return -x*log(x)-(1-x)*log(1-x)


u,v,w = F(757,1000),F(228,1000),F(15,1000)
p,q = F(190983,10**6),F(809016,10**6)
base = 1+u*log(3*p*q*q/u)+v*log(3*p*p*q/v)+w*log(p**3/w)


def score(x,t):
    return base+1+log(1-x)+t*(u*log((1+x)/(3*(1-x)))+v*log(2/(3*(1-x))))


def fifth(a):
    lo,hi = 0,10**12
    assert 0<a<1
    while hi-lo>1:
        mid = (lo+hi)//2
        if F(mid,10**12)**5<=a:
            lo = mid
        else:
            hi = mid
    return F(lo,10**12),F(hi,10**12)


class Padding(TestCase):
    def test_single(self):

        self.assertLess((4*q-1)**2,5)
        self.assertGreater((3-4*p)**2,5)
        self.assertEqual(u+2*v+3*w,F(1258,1000))
        for x,left,right,floor in [
                (473,0,1000,-191), (304,0,720,0), (640,870,1000,0),
                (261,0,700,120), (690,890,1000,120), (690,1000,1000,900)]:
            for t in [left,right]:
                self.assertGreater(score(F(x,1000),F(t,1000)),F(floor,10000))

    def test_blocks(self):
        A,C = F(54,100),F(29,100)
        s = u*A+v*C
        offset = base+u*(h(A)+A-log(3))+v*(h(C)+1-C-log(3))
        # h is rounded up by <= 2e-12, subtract a generous allowance.
        for k in (2,3,4):
            y = s**k
            extra = -y if k==4 else k*v*C*y/s
            self.assertLess(log(y/(1-y))+k*v*C/s,F(-1,10))
            self.assertGreater(offset+(1-h(y)+extra)/k-F(1,10**8),F(12,1000))
        for k in (1,2,3):
            y = u/3*((2*u+v)/3)**(k-1)
            self.assertLess(y,F(1,2))
            self.assertGreater(base+(1-h(y))/k,F(9,100))

    def test_ceiling(self):
        x = F(48249,100000)
        # Upper bounds on the three positive summands use p_hi and q_hi.
        P,Q = F(190984,10**6),F(809017,10**6)
        self.assertLess((3-4*P)**2,5)
        self.assertGreater((4*Q-1)**2,5)
        a = 12*P*Q*Q*fifth(((1+x)/3)**4*(1-x))[1]
        b = 12*P*P*Q*fifth(F(2,3)**4*(1-x))[1]
        c = 4*P**3*(1-x)
        slope = a*F(4,5)/(1+x)-((a+b)/5+c)/(1-x)
        for end in (0,1):
            self.assertLess(a+b+c+slope*(end-x),F(98698,100000))
        self.assertGreater(log(F(100000,98698)),F(189,10000))
