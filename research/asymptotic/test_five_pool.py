"""Rational checks for FIVE_POOL.md. No change to earlier table defaults."""
from unittest import TestCase
from fractions import Fraction as F
from math import comb
import test_last_path as last
import test_partner_paths as partners
from test_path_crossings import t,mul,TWO

P=t.path(2)
Q=(15,)
M,H=F('1.689'),F('2.167')
R,K=F('1.36'),F('.765')
split=F('1.016')
a=(0,1,3,1)
b=(0,4,6,4,1)
c=(0,3,3,1)
old=t.data[P],t.data[TWO]


def setUpModule():
    assert __debug__
    last.setUpModule()
    t.data[P]=M,H
    t.data[TWO]=2*M,2*H
    partners.M,partners.H=M,H
    t.exact.cache_clear()


def tearDownModule():
    t.data[P],t.data[TWO]=old
    partners.M,partners.H=old[0]
    last.tearDownModule()


def value(poly,w):
    return sum(v*w**i for i,v in enumerate(poly))


def D(poly):
    return tuple(i*v for i,v in enumerate(poly))


def score(poly,m,h,z):
    w=t.P*z/t.Q
    x=value(poly,w)
    return h+t.lg(x*t.Q**(len(poly)-1))-m*t.lg(z),value(D(poly),w)/x-m


def upper_half(g,k):
    # Upper bound for log2((1+2^(k*g))/2).
    return k*g/2+F('.087')*(k*g)**2


class Pool(TestCase):
    def test_entry(self):
        # No-test left, balanced middle.
        partners.Partner().test_left()
        lo=F('.9446')
        g,s=score(a,M,H,split)
        self.assertLess(s,0)
        for z in (lo,split):
            f,_=score(b,R,K,z)
            self.assertGreater(g-upper_half(f,1),F('.0001'))
        # Raw hit to infinity.
        d=(0,5,10,10,5,1)
        hit=t.weights((3,6,9,248),8)
        self.assertEqual(hit,tuple(i-j for i,j in zip(mul(a,d),mul((0,1,1,0),b+(0,)))))
        w=t.P*split/t.Q
        self.assertGreater(1+g+t.lg(value(hit,w)/(value(d,w)*value(a,w))),F('.001'))
        sign=[x-y-M*u for x,y,u in zip(mul(D(hit),d),mul(hit,D(d)),mul(hit,d))]
        for j in range(len(sign)):
            self.assertGreater(sum(sign[i]*comb(i,j)*w**(i-j)
                                   for i in range(j,len(sign))),0,j)

    def test_renewal(self):
        for z,sign in [(F(1,2),-1),(F(2),1)]:
            f,s=score(b,R,K,z)
            self.assertTrue(f>F('.05') and sign*s>0)
        for i in range(50,200):
            mid=F(2*i+1,200)
            f,s=score(b,R,K,mid)
            for z in (F(i,100),F(i+1,100)):
                g,_=score(c,*t.data[t.arm(0)],z)
                for k in (1,2):
                    self.assertGreater(k*(f+s*t.lg(z/mid))-upper_half(g,k),F('.0002'))

    def test_extra(self):
        # Private hits independent of any additional query positions.
        t.data[Q]=R,K
        try:
            self.assertTrue(t.check(Q,0,[(0,0,0,t.weights((15,3),4),())]))
            self.assertTrue(t.check(Q,0,[(0,0,0,b,())],F('.044')-1))
            for k,j in [(1,3),(2,1),(3,0)]:
                pos=neg=(1,)
                for _ in range(k):
                    pos=mul(pos,b)
                    neg=mul(neg,c+(0,))
                pos=mul(pos,t.binomial(j))
                hit=tuple(i-v for i,v in zip(pos,neg+(0,)*j))
                # For assigned extras use a log-slope certificate.
                if j:
                    self.private(hit,k,j)
                else:
                    self.check_joint(k,hit)
        finally:
            del t.data[Q]

    def check_joint(self,k,hit):
        st=tuple(15<<(4*i) for i in range(k))
        t.data[st]=k*R,k*K
        try:
            self.assertTrue(t.check(st,0,[(0,0,0,hit,())]))
        finally:
            del t.data[st]

    def private(self,hit,k,j):
        # On [.5,2], lower tangent on numerator and upper chord on F.
        for i in range(50,200):
            mid=F(2*i+1,200)
            f,s=score(hit,k*R,1+k*K,mid)
            for z in (F(i,100),F(i+1,100)):
                self.assertGreater(f+s*t.lg(z/mid)-j*t.lg(t.Q+t.P*z),F('.001'))

    def test_paths(self):
        for m in range(2,28):
            for bit in range(m//2+1):
                i=1<<bit
                neg,pos=t.chain_counts(False,m,i,0)
                allw=tuple(u+v for u,v in zip(neg,pos))
                hit=tuple(u-v for u,v in zip(mul(allw,b),mul(neg,c+(0,))))
                st=t.path(m)+(15<<(m+1),)
                t.data[st]=tuple(u+v for u,v in zip(t.data[t.path(m)],(R,K)))
                try:
                    self.assertTrue(t.check(st,0,[(0,0,0,hit,())]),(m,i))
                finally:
                    del t.data[st]


class Replay(TestCase):
    def test_old(self):
        r=last.cross.Revised()
        r.test_inherited()
        r.test_short_frontier()
        r.test_tight_moves()
        r.test_path_closure()
        r.test_long_crossings()
        r.test_remaining_crossings()
        self.assertTrue(t.check(TWO,0,t.small(TWO,9,0,False)))
        self.assertTrue(t.check(P,0,[(0,0,0,a,())],F('.123')-1))
        previous=last.Inherited()
        previous.test_reopening()
        previous.test_interiors()
        last.Forced().test_sign()
        last.ThreeRanges().test_three_ranges()
        last.Leaf().test_partner()
        partners.Partner().test_join()
        partners.Partner().test_keep()
        mixed=last.mixed
        m,i,k,x,h,r,*_=mixed.ROWS[0]
        f,g,_=mixed.line(m,i,x,h,r)
        self.assertGreater(min(f,F('.57')*g+F('.43')*f),F('.00051'))
        s,g=mixed.coupled(2,1)
        u=F('.997')
        self.assertTrue(0<s<u)
        self.assertGreater(g+u*mixed.h_lower(s/u)-mixed.h_lower(s),F('.00051'))

    def test_allowance(self):
        lo,hi=F('1.17936'),F('1.17937')
        gl,sl=score(a,M,H,lo)
        gh,sh=score(a,M,H,hi)
        self.assertTrue(F('-.172')<sl<sh<0<score(a,M,H,F(2))[1])
        self.assertTrue(F('.061344') < -gl < -gh < F('.061348'))
