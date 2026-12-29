"""Finite checks for REVISIT.md. Run with assertions enabled."""
from functools import lru_cache
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase

from test_anchor import power
from test_hidden_triples import p,q,mu

cache=lru_cache(None)
# (number of labels, number of forced ones), -1 for a positive clause.
types=((2,0),(2,-1),(2,1),(2,2),(3,-1),(3,1),(3,2),(3,3))
weaker=((0,),(0,1),(0,1,2),(0,1,2,3),(4,),(4,5),(4,5,6),(4,5,6,7))
S=1<<64
grid=1<<30
left,right=F(-3,2),F(13,8)


def units(x):
    return int(x*S)


@cache
def local(d,n):
    z=power(d)
    r=p*z
    f=q+r
    out=[]
    for m,k in types:
        if k<0:
            cost=2*p*power((1+p)*d) if m==2 else power(mu*d)/2
            full=f**m-q**m
            miss=q**n*(f**(m-n)-q**(m-n))
        else:
            cost=r**k*power((m-k)*p*d)
            full=r**k*f**(m-k)
            miss=q**n*r**k*f**(m-k-n) if n+k<=m else 0
        out.append(tuple(units(x) for x in (cost,full,miss)))
    return out


@cache
def profiles(ns,lim):
    # Equal masks can be permuted together with both endpoint states.
    out=[]
    for s in product(lim,repeat=len(ns)):
        if any(a==b and i>j for a,b,i,j in zip(ns,ns[1:],s,s[1:])):
            continue
        successors=set()
        for t in product(*(weaker[i] for i in s)):
            successors.add(tuple(j for _,j in sorted(zip(ns,t))))
        out.append((s,tuple(sorted(successors))))
    return tuple(out)


@cache
def rows(d,ns,k,lim):
    a=[local(d,n) for n in ns]
    z=power(d)
    w=units((1+p*z/q)**k-1)
    table={}
    for s,_ in profiles(ns,lim):
        table[s]=tuple(prod(A[i][j] for A,i in zip(a,s)) for j in range(3))
    out=[]
    for s,targets in profiles(ns,lim):
        e,u,v=table[s]
        if not k:
            out.append((e,u,u-2*v))
            continue
        out.append((e,u,u))
        for t in targets:
            h,x,_=table[t]
            out.append((e*S+w*h,u*S+w*x,(u-2*v)*S+w*x))
    return out


def cover(ns,k,lim=tuple(range(8)),l=left,r=right,level=0):
    # Width <= 10. Log2 numerator curvature <= ln(2)*100/4.
    # 1+10*b^2 > exp(ln(2)^2*100*b^2/8) on b<=1/8.
    if r-l<=F(1,8):
        slack=1+int(grid*(10*(r-l)**2+F('1e-8')))
        lo,hi=0,grid
        for d in (l,r):
            for cost,base,slope in rows(d,ns,k,lim):
                b=(cost-base)*grid+slack*cost
                if slope>0:
                    lo=max(lo,-((-b)//slope))
                elif slope<0:
                    hi=min(hi,b//slope)
                elif b>0:
                    lo=grid+1
                if lo>hi:
                    break
            if lo>hi:
                break
        if lo<=hi:
            return 1
    assert level<19,(ns,k,lim,l,r)
    mid=(l+r)/2
    return cover(ns,k,lim,l,mid,level+1)+cover(ns,k,lim,mid,r,level+1)


class Revisit(TestCase):
    def test_intervals(self):
        assert __debug__
        for ns,k in [((1,),4),((2,),2),((1,1),2),((1,2),1),
                     ((2,2),0),((1,1,1),1),((1,1,2),0)]:
            print(ns,k,cover(ns,k))
            rows.cache_clear()
        for lim in ((4,5),(0,1)):
            print('Three partners',lim,cover((1,),3,lim))
            rows.cache_clear()

    def test_tails(self):
        for n in (1,2,3):
            num,den=(11,20) if n==1 else (1,1)
            for c,b,x in rows(right,(1,)*n,0,tuple(range(8))):
                self.assertGreater((den*b+num*x)*10000,10001*den*c)
        for i in (1,4):
            e,u,_=local(left,1)[i]
            self.assertGreater(u*1000,e*1001)
        for d in (left,right):
            z=power(d)
            r=p*z
            f=q+r
            ext=F('1e-6')
            for m,target in [(2,1+p),(3,mu)]:
                drift=m*r*f**(m-1)/(f**m-q**m)-target
                if d==left:
                    self.assertLess(drift,-ext)
                else:
                    self.assertGreater(drift,ext)
        self.assertGreater(1/(2*p)*power((p-1)*right),F('1.001'))
        self.assertGreater(1/(2*p)*power((mu-1-2*p)*right),F('1.001'))

    def test_word_counts_and_relaxations(self):
        for d in (left,F(0),right):
            r=p*power(d)
            for n in (1,2):
                refs=local(d,n)
                families={}
                for i,(m,k) in enumerate(types):
                    masks=range(1<<m)
                    forces=[None] if k<0 else [x for x in masks if x.bit_count()==k]
                    spans=[]
                    for force in forces:
                        words=[x for x in masks if (x!=0 if force is None else (x&force)==force)]
                        families[i,force]=set(words)
                        total=sum(r**x.bit_count()*q**(m-x.bit_count()) for x in words)
                        self.assertEqual(units(total),refs[i][1])
                        for probe in masks:
                            if probe.bit_count()!=n:
                                continue
                            miss=sum(r**x.bit_count()*q**(m-x.bit_count())
                                     for x in words if not x&probe)
                            spans.append(units(miss))
                    self.assertEqual(max(spans),refs[i][2])
                for (i,mask),s in families.items():
                    for (j,mask2),u in families.items():
                        if types[i][0]==types[j][0] and s<=u:
                            self.assertIn(j,weaker[i])
                            self.assertLessEqual(refs[i][0],refs[j][0])
