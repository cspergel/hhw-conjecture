"""One multiplier for all lists. See PUBLIC_MEAN.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_group_width import counts,p,mu,t
from test_eight_groups import profiles


def check(profile,low,high,pi):
    i,j,k,f=profile
    c,n=counts(i,j,k,0)
    a,b=pi.numerator,pi.denominator
    weights=tuple(a*x+(0 if f else b-2*a)*y for x,y in zip(c,n))
    target=i*mu+j*(1+p)+k*p
    offset=1-t.lg(F(b))+i-j*t.lg(2*p)
    def tangent(z):
        m,v=t.evaluate(weights,z)
        return m-target,v+offset
    if i+j+k==0:
        return tangent(F(1))[1]
    if low:
        u,x=tangent(low)
        if u>F('1e-8'):
            return x+u*t.lg(low)
    if high:
        v,y=tangent(high)
        if v<F('-1e-8'):
            return y+v*t.lg(high)
    lo,hi=0,16*4096
    while hi-lo>1:
        mid=(lo+hi)//2
        if tangent(F(mid,4096))[0]<0:
            lo=mid
        else:
            hi=mid
    assert lo>1
    u,x=tangent(F(lo-1,4096))
    v,y=tangent(F(hi+1,4096))
    assert u<F('-1e-8') and v>F('1e-8') and abs(x-y)<1
    return (v*x-u*y)/(v-u)


class Common(TestCase):
    def test_intervals(self):
        assert __debug__
        for n,l,r,a,floor in [(4,0,72,68,5),(4,72,80,72,1),
                              (4,80,0,100,18),(5,0,100,87,50),
                              (6,0,100,100,110),(4,100,0,100,190)]:
            g,s=min((check(s,F(l,100),F(r,100),F(a,100)),s) for s in profiles(n))
            print(n,l,r,float(g),s)
            self.assertGreater(g,F(floor,1000)+F('1e-6'))

    def test_sharp(self):
        # Check with interval endpoints, including all rounding of p.
        lo=1-p-F('1e-19')
        hi=1-p
        for k in (1,2,3):
            full=(9+(2*(1-lo**3))**k)/10
            miss_lo=(9*lo**k+(2*lo*(1-hi**2))**k)/10
            miss_hi=(9*hi**k+(2*hi*(1-lo**2))**k)/10
            self.assertLess(full,F('.995'))
            self.assertLess(2*(full-miss_lo),F('.979'))
            if k==3:
                self.assertLess(2*miss_hi,F('.989'))

    def test_shared_block(self):
        from test_group_width import net
        r=[F(x,100) for x in (43,50,64)]
        a=2*p
        one=sum(1+t.lg(x) for x in r)
        zero=sum(a**i*(1+a*t.lg(x)+(1-a)*t.lg(1-x)) for i,x in enumerate(r))
        self.assertGreater(one+net(3,0,0,0,F('.70')),F('.16701'))
        self.assertGreater(zero+a**3*net(0,0,3,3,F('.70')),F('.00601'))
