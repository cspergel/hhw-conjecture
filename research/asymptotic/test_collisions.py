"""Check the single-bit comparison table in COLLISIONS.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import (P,Q,lg,p,q,weights,chain_counts,data,bits,sum_or,
                          dim,arm,path,BOW,FORK,LONG,TRI)


def counts(s,i):
    if s[0]==7 or s==path(len(s)):
        triple=s[0]==7
        return chain_counts(triple,len(s)-int(triple),i,0)
    h=weights(s+(i,),dim(s))
    return tuple(x-y for x,y in zip(weights(s,dim(s)),h)),h


def row(s,i):
    # Lower bounds in thousandths, for 2,3,4 copies.
    if s==arm(0):
        return (194,394,444)
    if s==BOW:
        return (-193,-6,8) if i==2 else (320,100,100)
    if s==FORK:
        return (-1249,-336,45) if i==2 else (120,100,100)
    if s==LONG:
        return (-811,-175,145) if i==8 else (39,100,100)
    if s==path(2):
        return (-608,157,392) if i!=2 else (800,300,300)
    if s[0]==7:
        if i not in (2,4):
            return (50,120,350)
        if s==arm(1):
            return (-405,122,367)
        if s==arm(2):
            return (68,342,454)
        if s==arm(3):
            return (-95,260,416)
        if s==arm(4):
            return (12,313,447)
        return (-58,240,380)
    return (145,300,240)


def proposal(a,b,r,M):
    # Bisection in ordinary precision. Never used for acceptance.
    n=len(a)-1
    c=[x*p**k*q**(n-k) for k,x in enumerate(a)]
    d=[(x+y)*p**k*q**(n-k) for k,(x,y) in enumerate(zip(a,b))]
    lo,hi=-6.,6.
    for _ in range(24):
        mid=(lo+hi)/2
        t=2**mid
        z=y=v=w=0.
        for x,u in zip(reversed(c),reversed(d)):
            v=(v+z)*t
            w=(w+y)*t
            z=z*t+u
            y=y*t+x
        if (v*z**(r-1)-w*y**(r-1))/(z**r-y**r)>M:
            hi=mid
        else:
            lo=mid
    return round(10**7*2**mid)


def point(a,b,r,t):
    assert F(1,100)<t<100
    n=len(a)-1
    assert Q.denominator==P.denominator
    x=P.numerator*t.numerator
    y=Q.numerator*t.denominator
    z=h=w=v=0
    # z and h are total and all-good-on-the-query masses.
    for k,(c,d) in enumerate(zip(a,b)):
        factor=x**k*y**(n-k)
        z+=(c+d)*factor
        h+=c*factor
        w+=k*(c+d)*factor
        v+=k*c*factor
    net=z**r-h**r
    assert net>0
    mean=F(r*(w*z**(r-1)-v*h**(r-1)),net)
    G=1+lg(F(net,(P.denominator*t.denominator)**(n*r)))-mean*lg(t)
    return mean,G


def certify(a,b,r,m,h,floor):
    k=proposal(a,b,r,float(m))
    shift=max(20,k//750)
    u,x=point(a,b,r,F(k-shift,10**7))
    v,y=point(a,b,r,F(k+shift,10**7))
    target=r*m
    assert u+F(1,10**8)<target<v-F(1,10**8)
    # Interpolate upper/lower entropy witnesses. Allow 10^-10
    # coordinate errors with |G+rH-floor| below 10.
    bonus=r*h-floor
    assert max(abs(x+bonus),abs(y+bonus))<10
    return (v-target)*(x+bonus)+(target-u)*(y+bonus)>F(1,10**7)


class Collisions(TestCase):
    def test_all(self):
        count=0
        for s,(m,h) in data.items():
            if s==TRI:
                continue
            for i in bits(sum_or(s)):
                a,b=counts(s,i)
                for r,k in enumerate(row(s,i),2):
                    self.assertTrue(certify(a,b,r,m,h,F(k,1000)),(s,i,r,k))
                    count+=1
        print('Homogeneous rows',count)

    def test_free(self):
        self.assertTrue(certify((1,0),(0,1),6,P,0,F(169,1000)))
