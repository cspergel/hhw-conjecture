"""Rational certificates for SECOND_RETURN.md."""
from fractions import Fraction as F
from functools import lru_cache
from math import log2, sqrt
from unittest import TestCase
from test_old_pool import P,U
from test_padding_odds import log

# masks x,b,c,R,e=1,2,4,8,16. Number of new free items, first length,
# which two slots to use among return miss, follow-up miss, follow-up hit.
ROWS=[
    (16,0,2,0,2),(1,0,2,0,2),(6,0,3,0,2),
    (2,2,3,0,2),(0,4,2,0,2),(8,2,3,0,2),
    (8,0,2,1,2),(2,0,2,0,1),(2,1,2,0,1),
    (0,1,2,0,1),(0,2,2,0,1),
]
ROWS=[row+(16,) for row in ROWS]
S=10**15


def rounding(x,up):
    return F(-((-x*S)//1) if up else (x*S)//1,S)


@lru_cache(None)
def series(arm,mask,j,old,leaf,up):
    p,q=(U,1-P) if up else (P,1-U)
    result={}
    for m in range(2,101):
        if m<=3:
            Z=W=0
            for i in range(1<<(m+3+j)):
                if not i&7 or not i&9 or not all(i&(3<<k) for k in range(3,m+2)):
                    continue
                e=(i>>(m+2))&1
                touch=(i&7)|(old<<3)|(e<<4)
                obs=0 if not touch&(arm|8) else 1+int(bool(touch&mask or i>>(m+3)))
                if obs!=leaf:
                    continue
                w=i.bit_count()
                v=p**w*q**(m+3+j-w)*2**(m+2+int(leaf>0))
                Z+=v
                W+=w*v
        else:
            a,b=result[m-1]
            c,d=result[m-2]
            Z=2*p*a+4*p*q*c
            W=Z+2*p*b+4*p*q*d
        result[m]=rounding(Z,up),rounding(W,up)
    return result


def mix(row,m,old,up,r):
    mask,j,_,a,b,arm=row
    x=series(arm,mask,j,old,a,up)[m]
    y=series(arm,mask,j,old,b,up)[m]
    return tuple((1-r)*s+r*t for s,t in zip(x,y))


def suggest(row,m):
    # Floating point proposes weights only. Recheck with rational bounds.
    _,j,_,a,b,arm=row
    out=[]
    for old in [0,1]:
        out.append([[float(v) for v in mix(row,m,old,False,r)] for r in [0,1]])
    best=None
    p=float(P)
    for i in range(1,1001):
        r=i/1000
        ys=[]
        for (z0,w0),(z1,w1) in out:
            z=z0+(z1-z0)*r
            if z<=1:break
            gap=(w0+(w1-w0)*r)/z-1-(m+j)*p
            if gap<=4*p-.5:break
            L=m*(4*p-.5)/gap
            ys.append((L,L*log2(z)))
        if len(ys)<2:continue
        (l,g),(h,f)=ys
        c=(l*sqrt(f)+h*sqrt(g))/(sqrt(g)+sqrt(f))
        gain=min(v-1.443*(c-t)**2/(c*(1-c/m)) for t,v in ys)
        best=max(best or (-999,0,0),(gain,i,round(c*100000)))
    if not best:return None
    return F(best[1],1000),F(best[2],100000)


def certificate(row,m,old,r):
    j=row[1]
    z,w=mix(row,m,old,False,r)
    Z,W=mix(row,m,old,True,r)
    assert z>1
    l,h=w/Z,W/z
    assert l>F(1,2)+(m+j+4)*U
    return z,m*(4*P-F(1,2))/(h-1-(m+j)*P),m*(4*U-F(1,2))/(l-1-(m+j)*U)


def lower(z,l,h,c,m):
    assert 0<l<=h<m and 0<c<m
    return l*log(z)-F(1443,1000)*max((l-c)**2,(h-c)**2)/(c*(1-c/m))

ROWS += [
    (2,0,2,0,2,2),(1,1,3,0,2,2),(1,2,2,0,2,2),(17,0,3,0,2,2),
    (4,0,2,0,1,2),(4,1,2,0,1,2),(4,3,2,0,2,2),
    (16,0,2,0,1,2),(16,2,2,0,2,2),
    (0,1,2,0,1,2),(0,2,2,0,1,2),(0,4,2,0,2,2),
    (8,1,3,0,2,2),(8,2,2,0,2,2),(9,0,2,0,2,2),(12,0,3,0,2,2),(24,0,2,0,2,2)
]


class SecondReturn(TestCase):
    def test_rows(self):
        count=0
        for row in ROWS:
            for m in range(row[2],101):
                if row==(2,1,2,0,1,16) and m==3:
                    continue
                pars=suggest(row,m)
                self.assertIsNotNone(pars,(row,m))
                r,c=pars
                self.assertTrue(0<=r<=1)
                for old in (0,1):
                    self.assertGreater(lower(*certificate(row,m,old,r),c,m),0,(row,m,old))
                count+=1
        print("Finite return certificates",count)

    def test_tail(self):
        for row in ROWS:
            r,_=suggest(row,100)
            j=row[1]
            for old in (0,1):
                lo,hi=10,0
                for m in (30,31):
                    z,w=mix(row,m,old,False,r)
                    Z,W=mix(row,m,old,True,r)
                    lo,hi=min(lo,z),max(hi,Z)
                    self.assertGreater(w/Z-1-j*U,F(617,1000)*m- F(11,10),(row,old))
                    self.assertLess(W/z-1-j*P,F(619,1000)*m+F(11,10),(row,old))
                self.assertLess(F(617,1000)*(2-2*P*lo/hi),1)
                self.assertGreater(F(619,1000)*(2-2*U*hi/lo),1)
                self.assertGreater(lower(lo,F(600,1000),F(637,1000),F(62,100),101),0,(row,old))
        self.assertGreater((4*P-F(1,2))/(F(619,1000)-P+F(11,1010)),F(600,1000))
        self.assertLess((4*U-F(1,2))/(F(617,1000)-U-F(11,1010)),F(637,1000))
