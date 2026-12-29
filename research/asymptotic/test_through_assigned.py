"""Exact checks for THROUGH_ASSIGNED.md. Run with assertions enabled."""
from fractions import Fraction as F
from unittest import TestCase
from test_partner_next import tables, power


def rows(d):
    t=dict(tables(d))
    for name in ('flat','bare','negative','twoPads'):
        del t[name]
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    V=M*M
    L=M+1
    U=V+L
    D=B+z*A
    G=V+z*U
    r=[]
    for k in (0,1):
        r.append((A*V,0,8*M*k,4*(U*V-L*k)))
        for l in (0,1):
            r.append((D*V,2*M*V,8*z*(M*k+l),4*((G-M)*V-z*(L*k+l))))
    t['exactTwo']=r
    a=4*(U*M**3-L)
    b=4*((G-M)*M**3-z*(L+1))
    t['threePads']=[(A*M**3,0,a,a),(D*M**3,2*M**4,b,b)]
    return t


def common(groups,goal):
    # Unknowns are r (one common first miss) and a separate s per group.
    # r+s<=1. Use floats only to locate candidates.
    lo,hi=0.,1.
    bounds=[]
    for group in groups:
        lower=[(0.,0.)]
        upper=[(1.,-1.)]
        for i,a,b,c in group:
            u,v,w=float((a-c)/i),float((b-c)/i),float(goal-c/i)+1e-6
            if v>0:
                lower.append((w/v,-u/v))
            elif v<0:
                upper.append((w/v,-u/v))
            elif u>0:
                lo=max(lo,w/u)
            elif u<0:
                hi=min(hi,w/u)
            elif w>0:
                return False
        for p,q in lower:
            for x,y in upper:
                if q<y:
                    lo=max(lo,(p-x)/(y-q))
                elif q>y:
                    hi=min(hi,(x-p)/(q-y))
                elif p>x:
                    return False
        bounds.append((lower,upper))
    if lo>hi:
        return False
    def rat(x):
        return F(round(x*10**9),10**9)
    r=rat((lo+hi)/2)
    for g,(lower,upper) in zip(groups,bounds):
        m=max(p+q*float(r) for p,q in lower)
        n=min(p+q*float(r) for p,q in upper)
        s=rat((m+n)/2)
        t=1-r-s
        if min(r,s,t)<0 or any(a*r+b*s+c*t<goal*i for i,a,b,c in g):
            return False
    return True


class Through(TestCase):
    def test_common(self):
        assert __debug__
        old=rows(F(-24))
        for i in range(-24*64+1,4*64+1):
            new=rows(F(i,64))
            groups=[old[k]+new[k] for k in new]
            assert common(groups,F('1.0013')),i
            old=new

    def test_incompatible(self):
        old=dict(tables(F('-2.5')))
        self.assertFalse(common([old['twoPads'],old['companion']],F(1)))
        t=rows(F('-2.5'))
        self.assertTrue(common(list(t.values()),F('1.0013')))
