"""Check the two public subset sizes in GROUP_WIDTH.md."""
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase
from test_group_width import counts,p,mu,t
from test_anchor import power



def profiles(n):
    for i in range(n+1):
        for j in range(n+1-i):
            for k in range(n+1-i-j):
                yield i,j,k,n-i-j-k


@lru_cache(None)
def option(profile,d):
    i,j,k,forced=profile
    total,miss=counts(i,j,k,0)
    hit=total if forced else tuple(a-b for a,b in zip(total,miss))
    target=i*mu+j*(1+p)+k*p
    z=power(d)
    mean,value=t.evaluate(hit,z)
    # Power only proposes rational distribution parameters.
    correction=i-j*t.lg(2*p)
    score=1+value+correction
    delta=mean-target
    weight=power(score+d*delta)
    return delta,score,weight


def point(a,b,d,short):
    u,x,r=option(a,d)
    v,y,s=option(b,d)
    t0=short*r/(short*r+(1-short)*s)
    gain=t0*(x+t.lg(short/t0))+(1-t0)*(y+t.lg((1-short)/(1-t0)))
    return u*t0+v*(1-t0),gain


def certify(a,b,short):
    lo,hi=-384,192
    while hi-lo>1:
        mid=(lo+hi)//2
        if point(a,b,F(mid,64),short)[0]<0:
            lo=mid
        else:
            hi=mid
    u,x=point(a,b,F(lo-1,64),short)
    v,y=point(a,b,F(hi+1,64),short)
    if u==v==0:
        assert sum(a[:3])+sum(b[:3])==0
        return x
    assert u<F('-1e-8') and v>F('1e-8'),(a,b,u,v)
    assert abs(x-y)<1
    return (v*x-u*y)/(v-u)


class Wide(TestCase):
    def test_eight(self):
        assert __debug__
        values=[]
        for a in profiles(3):
            for tail in profiles(5):
                b=tuple(x+y for x,y in zip(a,tail))
                values.append((certify(a,b,F('.555')),a,b))
        self.assertEqual(len(values),1120)
        gain,a,b=min(values)
        print('Eight groups',float(gain),a,b)
        self.assertGreater(gain,F('.00651'))

    def test_six(self):
        assert __debug__
        values=[]
        for a in profiles(3):
            for tail in profiles(3):
                b=tuple(x+y for x,y in zip(a,tail))
                if b[1]<6:
                    values.append((certify(a,b,F('.13')),a,b))
        self.assertEqual(len(values),399)
        gain,a,b=min(values)
        print('Six groups',float(gain),a,b)
        self.assertGreater(gain,F('.02351'))

    def test_extremes(self):
        assert __debug__
        for n,r,loss,bonus in [(6,'.210','.038','.054'),(7,'.438','.010','.048')]:
            values=[]
            for a in profiles(3):
                for tail in profiles(n-3):
                    b=tuple(x+y for x,y in zip(a,tail))
                    g=certify(a,b,F(r))
                    values.append(g)
                    floor=-F(loss) if n in b[1:3] else F(bonus)
                    self.assertGreater(g,floor+F('.00001'),(a,b,float(g)))
            print('Worst',n,float(min(values)))

    def test_pair_tails(self):
        # All chosen groups are pairs. Bound each side separately.
        for n,r,col,cut in [(6,'.103',1,'.44'),(6,'.48',2,'.19'),
                            (7,'.39',1,'.55'),(7,'.53',2,'.26')]:
            u=F(cut)
            bad=tuple(int(c==col) for c in range(4))
            v=certify(tuple(3*i for i in bad),tuple(n*i for i in bad),F(r))
            for a in profiles(3):
                for tail in profiles(n-3):
                    b=tuple(x+y for x,y in zip(a,tail))
                    if not b[0] and b[col]!=n:
                        g=certify(a,b,F(r))
                        self.assertGreater(g,F('1e-5'))
                        self.assertGreater(g*(1-u)+v*u,F('1e-5'))

    def test_seven_dual(self):
        # Upper witnesses, independent of all mode and tilt proposals.
        q=1-p
        A,B=F('1.937'),F('.288')
        def upper(z):
            lo,hi=1,2000000
            while hi-lo>1:
                mid=(lo+hi)//2
                if t.lg(F(mid,10**6))+p*t.lg(z)>F('1e-8'):
                    hi=mid
                else:
                    lo=mid
            w=F(hi,10**6)
            self.assertGreater(t.lg(w)+p*t.lg(z),F('1e-8'))
            return w
        ca,cf=upper(A),upper(B)
        for k in range(1,8):
            hit=miss=0
            # Count by individual pairs, with a separate miss product.
            for prob,c,full,neg in [
                    (F('.67'),ca,(2*q+p*A)/2,q/2),
                    (F('.33'),cf,q+p*B,q)]:
                hit+=prob*c**k*(full**k-neg**k)
                miss+=prob*(c*neg)**k
            self.assertLess(2*hit,F('.996'))
            self.assertLess(hit+miss,F('.95'))
            if k>=2:
                self.assertLess(2*miss,F('.87'))
