"""Exact support checks for ANCHOR.md. Standard library, assertions on."""
from fractions import Fraction as F
from math import isqrt
from functools import lru_cache
from itertools import combinations_with_replacement
from unittest import TestCase
from test_path_crossings import t, AA, A, TWO, mul
import test_last_path as last

M,H=F('1.7016'),F('2.175')
m0,m1=F('2.425'),F('1.455')
c0,c1=F('.7379'),F('1.677')
L=AA+(34,)
link=(F('4.035'),F('5.164'))
old=t.data[t.path(2)],t.data[TWO]
p,q=t.P,t.Q
cache=lru_cache(None)


def setUpModule():
    assert __debug__
    last.setUpModule()
    t.data[t.path(4)]=F("3.073"),F("4.2955")
    t.data[t.path(2)]=M,H
    t.data[TWO]=2*M,2*H
    t.exact.cache_clear()


def tearDownModule():
    t.data[t.path(2)],t.data[TWO]=old
    last.tearDownModule()


# Round downward by less than 2^-58 relatively, including truncating
# the binary exponent after 64 fractional bits.
S=1<<96
roots=[2*S]
for _ in range(64):
    roots.append(isqrt(roots[-1]*S))


@cache
def power(a):
    n=a//1
    k=int((a-n)*(1<<64))
    v=S
    while k:
        v=v*roots[65-k.bit_length()]//S
        k^=1<<(k.bit_length()-1)
    return F(v,S)*F(2)**n


@cache
def menu(d):
    z=power(d)
    r=p*z
    f=q+r
    pair=r*(f+q)
    path=r*f*f+q*r*r
    span=r*path+q*r*pair
    v=power(M*d-H)
    v0=c0*power(m0*d-H-1)
    v1=c1*power(m1*d-H-1)
    anchor=q*v0+r*v1,v1
    raw=span,path
    left=(q*r*r*f*4,0)
    hit=(2*f*r*pair,2*r*pair)
    # The columns are unforced and forced, with r divided out
    # in the latter. Only nonnegative monomial sums are used.
    table=[
        ((v*f,v),[(path*f,path),(2*span,2*path),
                   (2*anchor[0],2*anchor[1]),(2*q*q*r*f,0)]),
        (anchor,[raw,left,(2*r*path,2*path),(2*r*v,2*v)]),
        (anchor,[raw,hit,(2*q*r*r*f,2*q*r*f)]),
        (anchor,[raw,(2*f*r*pair,2*r*f*f)]),
        (anchor,[raw,(2*r*path,2*r*pair),(2*q*r*pair,2*q*r*f),
                 (4*q*r*r*f,4*q*r*r)]),
        ((f*anchor[0],f*anchor[1]),[(f*span,f*path),
             (2*(f*r*path+q*r*r*pair),2*f*r*(pair+q*r))]),
    ]
    return table


def common(first,second,factor):
    # Find one common mixing weight for two rows at both endpoints.
    for i,j in combinations_with_replacement(range(len(first[1])),2):
        lo,hi=F(0),F(1)
        for target,opts in (first,second):
            for x,y,v in zip(opts[i],opts[j],target):
                a=x-y
                b=factor*v-y
                if a>0:
                    lo=max(lo,b/a)
                elif a<0:
                    hi=min(hi,b/a)
                elif b>0:
                    lo=2
                if lo>hi:
                    break
            if lo>hi:
                break
        if lo<=hi:
            return True
    return False


def cover(get,left,right,width=5,depth=0):
    # Log numerator curvature <= ln(2)*width^2/4.
    error=(width*(right-left))**2/32
    if error<1 and common(get(left),get(right),1+error+F('1e-8')):
        return 1
    assert depth<20,(left,right)
    mid=(left+right)/2
    return cover(get,left,mid,width,depth+1)+cover(get,mid,right,width,depth+1)


class Local(TestCase):
    def test_table(self):
        print('Anchor intervals',[cover(lambda d:menu(d)[i],F(-4),F(7))
                                  for i in range(6)])

    def test_tails(self):
        for d in (-4,7):
            z=F(2)**d
            r=p*z
            path=r*q*q if d<0 else r**3
            good=2*q*r*r if d<0 else r**3
            self.assertGreater(path,F('1.01')*(power(M*d-H)))
            self.assertGreater(path,F('1.01')*(c1*power(m1*d-H-1)))
            self.assertGreater(good,F('1.01')*(c0*power(m0*d-H-1)))

    def test_pair(self):
        # Check the two affected ordinary inputs directly.
        self.assertTrue(t.check(t.path(2),0,t.small(t.path(2),1,0,False)))
        t.data[L]=link
        t.exact.cache_clear()
        try:
            self.assertTrue(last.cross.base['extra_check'](AA,34,0,False,F('.0001')))
            for mask in range(1,256):
                if any(mask&e==e for e in L):
                    continue
                for j in range(6):
                    if t.check(L,j,t.small(L,mask,j,True)):
                        break
                    self.assertTrue(t.check(L,j,t.small(L,mask,j,False)),(mask,j))
                else:
                    self.fail(str(mask))
        finally:
            del t.data[L]
            t.exact.cache_clear()

# Sum-of-monomials test via entropy tangents, without log-grid sampling.
def margin(hit,m):
    opts=[(0,0,0,hit,())]
    pair=t.proposed_pair(opts,float(m))
    assert pair
    (a,x),(b,y)=[t.exact(o,F(r,10**6)) for _,_,o,r in pair]
    assert a+F('1e-8')<m<b-F('1e-8')
    return ((b-m)*x+(m-a)*y)/(b-a)


def joined(A,B):
    return tuple(x-y for x,y in zip(mul(A[0],B[0]),mul(A[1],B[1])))


def profile(s,i):
    n=t.dim(s)
    if n<=9:
        total=t.weights(s,n)
        hit=t.weights(s+(i,),n)
        return total,tuple(a-b for a,b in zip(total,hit))
    neg,hit=t.chain_counts(s[0]==7,len(s)-int(s[0]==7),i,0)
    return tuple(x+y for x,y in zip(neg,hit)),neg


def with_anchor(s,i):
    m,h=t.data[s]
    prof=profile(s,i)
    full=joined(profile(t.path(3),1),prof)
    fixed=joined(profile(t.path(2),1),prof)
    return min(margin(full,m+offset)+h+H+1+t.lg(1/(q*c0+p*c1))
               for offset in (m0,m1+1)),margin(fixed,m+m1)+h+H+1+t.lg(1/c1)


class Joint(TestCase):
    def test_anchors(self):
        for allowed in [(0,1,2,3),(1,2,3),(1,3),(2,3),(3,)]:
            for i in (1,2,4,8):
                for j in (1,2,4,8):
                    counts=[0]*9
                    for w in range(256):
                        roots=(w&1)+2*((w>>4)&1)
                        if (roots in allowed and w&(i+16*j)
                            and all(w&e for e in (3,6,12,48,96,192))):
                            counts[w.bit_count()]+=1
                    def pair_menu(d):
                        z=power(d)
                        r=p*z
                        den=sum((r*c1*power(m1*d-H-1))**k.bit_count()
                                *(q*c0*power(m0*d-H-1))**(2-k.bit_count()) for k in allowed)
                        num=sum(v*r**i0*q**(8-i0) for i0,v in enumerate(counts))
                        return ((den,),[(2*num,)])
                    cover(pair_menu,F(-1),F(3),8)

    def test_outer(self):
        def raw(d):
            target,opts=menu(d)[1]
            return target,opts[:1]
        cover(raw,F(-4),F(-1))
        cover(raw,F(3),F(7))

    def test_paths(self):
        for n in range(2,28):
            for j in range(n//2+1):
                self.assertGreater(min(with_anchor(t.path(n),1<<j)),F('.0001'),(n,j))

class Replay(TestCase):
    def test_ordinary(self):
        r=last.cross.Revised()
        r.test_path_closure()
        self.assertTrue(t.check(TWO,0,t.small(TWO,9,0,False)))
        r.test_long_crossings()
        r.test_remaining_crossings()
        t.data[L]=link
        try:
            r.test_short_frontier()
        finally:
            del t.data[L]

    def test_assigned(self):
        last.Inherited().test_reopening()
        last.Inherited().test_interiors()
        last.ThreeRanges().test_three_ranges()
        last.Forced().test_sign()

    def test_basics(self):
        last.cross.base['Cross']().test_original()
        last.cross.base['Cross']().test_bridge()
        t.data[L]=link
        try:
            last.cross.base['Cross']().test_cross()
        finally:
            del t.data[L]
        for i in last.cross.singles(last.W):
            for j in range(8):
                if t.check(last.W,j,t.small(last.W,i,j,True)):
                    break
                self.assertTrue(t.check(last.W,j,t.small(last.W,i,j,False)))
            else:
                self.fail(str(i))

class Audit(TestCase):
    def test_release(self):
        for s,k in [(t.path(2),127),(t.path(4),135),(L,23)]:
            m,h=link if s==L else t.data[s]
            self.assertGreater(margin(t.weights(s,t.dim(s)),m)+h-1+F(k,1000),
                               F('1e-5'))
        def release(d):
            target,opts=menu(d)[1]
            return target,[tuple(power(F('.18'))*v for v in opts[0])]
        cover(release,F(-4),F(7))

    def test_padding_counts(self):
        # y,x,b,c,w in this order. For each exterior fiber compare
        # the raw hit to the lower comparison in the padding menu.
        for allowed in [(0,1,2,3),(1,2,3),(1,3),(2,3),(3,)]:
            for mask in (1,2,4,8):
                # Cross multiply by F. Under the old constraints, assign
                # U or F fiber separately according to w.
                rhs=[0]*7
                for w in (0,1):
                    if 1+2*w not in allowed:
                        continue
                    cond=(1,) if 2*w not in allowed else ()
                    counts=t.weights((3,6,12,24)+cond,5)
                    for k,n in enumerate(counts):
                        rhs[k+w]+=n
                lhs=[0]*7
                for word in range(32):
                    if ((word&1)+2*(word>>4) in allowed and word&(mask+16)
                        and all(word&e for e in (3,6,12))):
                        k=word.bit_count()
                        lhs[k]+=1
                        lhs[k+1]+=1
                self.assertTrue(all(i>=j for i,j in zip(lhs,rhs)),(allowed,mask))

    def test_internal_counts(self):
        for extra in [(),(1,)]:
            for i in (3,5,6,9,10,12):
                c=t.weights((3,6,12,i)+extra,5)
                d=t.weights((3,6,12,24)+extra,5)
                self.assertTrue(all(x>=y for x,y in zip(c,d)),(extra,i))
