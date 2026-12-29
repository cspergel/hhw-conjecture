"""Rational certificates for POOL_RESERVE.md. Run with assertions enabled."""
from fractions import Fraction as F
from unittest import TestCase
from test_five_pool import t

P=t.P
unit=F('.061348')
guard=F('1e-10')


def div(a,x):
    return a*t.lg(a/x)+(1-a)*t.lg((1-a)/(1-x))


def score(k,j,a,x):
    u=(1-x)**k
    base=1+(k+j)*div(a,x)
    return base+t.lg(u),base+t.lg(1-u),t.lg((1-u)/u)


def mean(k,j,x):
    return j*x+k*x/(1-(1-x)**k)


# k, j, approximation for x in units of 1e-9, floor of reserve in 1e-5.
ROOTS=[(4,0,161650027,3479),(5,0,138539913,14766),
       (6,0,124722565,29154),(6,1,126325518,32025),
       (6,2,127782594,34616),(6,3,129116923,36976),
       (7,0,115590892,44657)]


class Reserve(TestCase):
    def test_exact(self):
        for k,j,l,c in ROOTS:
            lo,hi=F(l-1,10**9),F(l+2,10**9)
            self.assertTrue(0<lo<hi<P)
            left,_,lower=score(k,j,P,lo)
            right,_,upper=score(k,j,P,hi)
            self.assertGreater(left,guard)
            self.assertLess(right,-guard)
            self.assertLess(F(c,10**5)+guard,lower)
            self.assertLess(upper,F(c+1,10**5)-guard)
            self.assertGreater(mean(k,j,lo),(k+j)*P+guard)
            self.assertLess(j*hi,(k+j)*P-guard)
            if k==6:
                self.assertTrue(upper+guard<6*unit if j<3 else lower-guard>6*unit)

    def test_higher_means(self):
        for k,j,base,tilt in [(6,0,206,12903),(6,1,200,12903),
                              (6,2,195,12903),(5,0,229,14873)]:
            a,x=F(base,1000),F(tilt,100000)
            self.assertTrue(0<x<a<1)
            miss,hit,c=score(k,j,a,x)
            self.assertGreater(miss,guard)
            self.assertGreater(c,k*unit+guard)
            self.assertGreater(mean(k,j,x),(k+j)*a+guard)

    def test_private(self):
        for k,j,lower,upper in [(7,0,43842,43843),(6,3,36787,36788),
                                (6,4,39129,39130),(5,12,30113,30114),
                                (5,13,30679,30680)]:
            lo,hi=F(1,100),P
            target=(k+j)*P
            for _ in range(30):
                mid=(lo+hi)/2
                if mean(k,j,mid)<target:
                    lo=mid
                else:
                    hi=mid
            self.assertTrue(mean(k,j,lo)+F('1e-14')<target<mean(k,j,hi)-F('1e-14'))
            # Divergence decreases up to P, and hit probability increases.
            low=1+(k+j)*div(P,hi)+t.lg(1-(1-lo)**k)
            high=1+(k+j)*div(P,lo)+t.lg(1-(1-hi)**k)
            self.assertGreater(low,F(lower,10**5)+guard)
            self.assertLess(high,F(upper,10**5)-guard)
            self.assertTrue(high+guard<k*unit if (k,j) in [(6,3),(5,12)]
                            else low-guard>k*unit)

    def test_words(self):
        # Direct enumeration including arbitrary extra-answer bit.
        for k,j,_,_ in ROOTS:
            n=k+j
            for x in (F(1,8),F(1,5)):
                for extra in (False,True):
                    mass=moment=0
                    for word in range(1<<n):
                        if extra or word&((1<<k)-1):
                            w=word.bit_count()
                            term=x**w*(1-x)**(n-w)
                            mass+=term
                            moment+=term*w
                    self.assertEqual(mass,1 if extra else 1-(1-x)**k)
                    self.assertEqual(moment/mass,n*x if extra else mean(k,j,x))
