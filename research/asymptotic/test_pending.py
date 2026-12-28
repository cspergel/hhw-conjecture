"""Finite local certificate for PENDING.md. Python 3.10+, no packages.

Floating point only proposes a pair of rows. Acceptance uses integers
and fractions. Run normally (assertions enabled).
"""
from fractions import Fraction as F
from functools import lru_cache
from math import comb, log2
from unittest import TestCase

cache=lru_cache(None)
P=F(1909830056250525758,10**19)
Q=1-P
p=float(P)
q=1-p
TRI=(3,5,6)
BOW=(5,9,14)
FORK=(5,38,56)
LONG=(3,6,20,152,224)


def arm(m):
    return (7,) if not m else (7,9)+tuple(3<<j for j in range(3,m+2))


def path(m):
    return tuple(3<<j for j in range(m))


def dim(s):
    return max(s,default=0).bit_length()


def bits(mask):
    return [1<<i for i in range(mask.bit_length()) if mask>>i&1]


# Rational proxies for the only irrational means.
data={arm(0):(F(1,2)+4*P,F(1)),BOW:(F('2.22'),F('2.89')),
      FORK:(F('2.53'),F('2.96')),LONG:(F('3.69'),F('4.933')),
      TRI:(2+P,F('2.777'))}
for m in range(1,57):
    mean=F([0,1730,2440,3060,3658,4303][m] if m<=5 else 618*m+1200,1000)
    if m==54:
        mean+=F('.15')
    if m==56:
        mean=data[arm(54)][0]+1-P
    data[arm(m)]=mean,F(m+1)
for m in range(2,28):
    mean,h=[(1520,2132),(2410,3285),(2944,4230),(3630,5288),
            (4267,6286),(4900,7303)][m-2] if m<8 else (618*m+610,1000*m+311)
    data[path(m)]=F(mean,1000),F(h,1000)


@cache
def lg(x):
    """Lower log2, by fixed point squaring with directed truncation."""
    a,b=x.numerator,x.denominator
    assert a>0
    n=a.bit_length()-b.bit_length()
    if n>=0:
        b<<=n
    else:
        a<<=-n
    if a<b:
        a*=2
        n-=1
    y=(a<<120)//b
    for _ in range(44):
        y=y*y>>120
        n*=2
        if y>=2<<120:
            n+=1
            y>>=1
    return F(n,1<<44)


@cache
def binomial(n):
    return tuple(comb(n,i) for i in range(n+1))


@cache
def weights(s,n):
    """Counts by weight, allowing free positions. Small states only."""
    counts=list(binomial(n))
    for subset in range(1,1<<len(s)):
        used=0
        for i,c in enumerate(s):
            if subset>>i&1:
                used|=c
        sign=(-1)**subset.bit_count()
        for i,v in enumerate(binomial(n-used.bit_count())):
            counts[i]+=sign*v
    assert min(counts)>=0
    return tuple(counts)


@cache
def chain_counts(triple,m,mask,j):
    """Counts by OR and weight. Chain and j fresh bits."""
    n=m+(3 if triple else 1)
    start=3 if triple else 1
    result=[[0]*(n+j+1) for _ in range(2)]
    states={}
    for a in range(int(triple),1<<start):
        key=a&1,a.bit_count(),int(bool(a&mask))
        states[key]=states.get(key,0)+1
    for i in range(start,n+j):
        out={}
        for (last,w,h),v in states.items():
            for b in range(0 if last or i>=n else 1,2):
                key=b,w+b,h or b*int(bool(mask>>i&1 or i>=n))
                out[key]=out.get(key,0)+v
        states=out
    for (_,w,h),v in states.items():
        result[h][w]+=v
    return tuple(map(tuple,result))


def same(s,t):
    """Incidence isomorphism. Equal-size edges may be permuted."""
    if sorted(x.bit_count() for x in s)!=sorted(x.bit_count() for x in t):
        return False
    def colors(a):
        return sorted(sum(1<<j for j,c in enumerate(a) if c&v)
                      for v in bits(sum_or(a)))
    def match(a,b):
        if not b:
            return True
        for c in b:
            v=a+(c,)
            if colors(v)==colors(t[:len(v)]) and match(v,b-{c}):
                return True
        return False
    return match((),set(s))


def sum_or(s):
    v=0
    for c in s:
        v|=c
    return v


@cache
def small_options(s,n,g):
    # d fixed defectives, g fixed goods, b bookings included in d,
    # remaining assignment counts, optional next pending state.
    t=tuple(sorted({x for x in s if not any(x!=y and y&x==y for y in s)}))
    assert 0 not in t
    pairs=[x for x in t if x.bit_count()==2 and all(x==y or not x&y for y in t)]
    live=tuple(x for x in t if x.bit_count()>=2 and x not in pairs)
    d=len(pairs)+sum(x.bit_count()==1 for x in t)
    r=n-g-d
    opts=[(d,g,len(pairs),weights(live,r),())]
    for u in data:
        if len(u)==len(live) and same(live,u):
            opts.append((d,g,len(pairs),binomial(r-dim(u)),u))
    return opts


def small(s,i,j,private):
    n=dim(s)
    pool=i+(((1<<j)-1)<<n)
    choices=small_options(s+(pool,),n+j,0)
    if not private:
        choices=choices+small_options(tuple(x&~i for x in s),n+j,i.bit_count()+j)
    return choices


def large(triple,m,i,j,private):
    neg,pos=chain_counts(triple,m,i,j)
    opts=[(0,0,0,pos,())]
    if triple and i==1<<m and not j:
        # Fix y_(m-2) defective, contract the last pair.
        a=tuple(map(sum,zip(*chain_counts(True,m-3,0,1))))
        opts.append((2,0,1,a,()))
    if not private:
        opts.append((0,0,0,neg,()))
        if triple and i==2 and j==1 and m<=26:
            # b and a fresh good leave c-x-y1-...-ym.
            opts.append((0,2,0,(1,),path(m+1)))
        if not triple and i==1 and not j:
            opts.extend([(1,1,0,(1,),path(m-2)),(1,0,0,(1,),path(m-1))])
        if not triple and i==1 and j==1:
            opts.append((1,2,0,(1,),path(m-2)))
    return opts

@cache
def evaluate(c,t):
    n=len(c)-1
    # Same denominator for each product term.
    a=P.numerator*t.numerator
    b=Q.numerator*t.denominator
    assert P.denominator==Q.denominator
    terms=[z*a**k*b**(n-k) for k,z in enumerate(c)]
    mass=sum(terms)
    mean=F(sum(k*v for k,v in enumerate(terms)),mass)
    return mean,lg(F(mass,(P.denominator*t.denominator)**n))-mean*lg(t)


@cache
def exact(opt,t):
    d,g,b,c,u=opt
    m,h=data.get(u,(0,0))
    w,value=evaluate(c,t)
    return m+d+w,value+1+b+d*lg(P)+g*lg(Q)-h


@lru_cache(256)
def proposals(c):
    n=len(c)-1
    a=[z*p**k*q**(n-k) for k,z in enumerate(c)]
    if not n:
        return [(0.,0.,1000000)]
    out=[]
    for k in range(-120,121,1 if n<=10 else 2):
        r=round(1e6*2**(k/48))
        t=r/1e6
        z=w=0.
        for x in reversed(a):
            w=(w+z)*t
            z=z*t+x
        w/=z
        out.append((w,log2(z)-w*log2(t),r))
    return out


def proposed_pair(opts,target):
    points=[]
    for opt in opts:
        d,g,b,c,u=opt
        m,h=data.get(u,(0,0))
        offset=1+b+d*log2(p)+g*log2(q)-float(h)
        for w,v,r in proposals(c):
            points.append((float(m)+d+w,v+offset,opt,r))
    hull=[]
    for x in sorted(points,key=lambda a:a[:2]):
        m,h=x[:2]
        if hull and abs(hull[-1][0]-m)<1e-12:
            if hull[-1][1]>=h:
                continue
            hull.pop()
        while len(hull)>1:
            a,b=hull[-2][:2]
            c,d=hull[-1][:2]
            if (h-d)*(c-a)<(d-b)*(m-c):
                break
            hull.pop()
        hull.append(x)
    for a,b in zip(hull,hull[1:]):
        if a[0]<target<b[0]:
            return (a,b)
    return ()


def check(s,j,opts,discount=F(0)):
    m,h=data[s]
    h+=discount
    t=m+j*P
    pair=proposed_pair(opts,float(t))
    if not pair:
        return False
    for _,_,(d,g,b,c,u),r in pair:
        assert d+g+len(c)-1+dim(u)==dim(s)+j and b<=d
        assert all(x>=0 for x in c)
        assert 100000<=r<=6000000
    (a,x),(b,y)=[exact(z,F(r,1000000)) for _,_,z,r in pair]
    # Absolute proxy errors per coordinate below 10^-10.
    # Check a signed cross-product, without dividing by a small gap.
    return a+F(1,10**8)<t<b-F(1,10**8) and (b-t)*(x+h)+(t-a)*(y+h)>F(1,10**7)


class Pending(TestCase):
    def test_constants(self):
        assert __debug__
        assert (3-4*P)**2>5>(3-4*(P+F(1,10**19)))**2
        assert 2*(lg(P)+1)+data[TRI][1]>F(1,100000)
        for s,(m,h) in data.items():
            assert sum_or(s)==(1<<dim(s))-1
            assert 0<m<dim(s)-F(1,100)
            # Every table entry uses its own interior mean.
            if s in (BOW,FORK,LONG,TRI):
                low=next(i for i,x in enumerate(weights(s,dim(s))) if x)
            elif s[0]==7:
                low=1+(len(s)-1)//2
            else:
                low=(len(s)+1)//2
            assert low+F(1,100)<m
        # Normalized hit on eight new free items in isolation.
        c=(0,)+binomial(8)[1:]
        opts=[(0,0,0,c,())]
        for _,_,opt,r in proposed_pair(opts,8*p):
            assert exact(opt,F(r,1000000))[1]>0
        pair=proposed_pair(opts,8*p)
        a,b=[exact(z,F(r,1000000))[0] for _,_,z,r in pair]
        assert a+F(1,10**7)<8*P<b-F(1,10**7)

    def test_extend(self):
        for m in range(57):
            s=arm(m)
            t=data[s][0]+P
            if m==0:
                lo=1+P
            elif m==1:
                lo=1+2*P
            else:
                lo=1+data[arm(m-2)][0]
            if m==56:
                assert t==lo
            else:
                assert lo+F(1,100)<t<data[arm(m+1)][0]-F(1,100)
            assert data[s][1]+1==m+2
            if m:
                assert (0 if m==1 else data[arm(m-2)][1])+3==m+2

    def test_small(self):
        count=0
        for s in [arm(m) for m in range(6)]+[path(m) for m in range(2,7)]+[BOW,FORK,LONG]:
            paid=[]
            for i in sorted(range(1,1<<dim(s)),key=int.bit_count):
                if any(i&x==x for x in s):
                    continue
                for j in range(8):
                    if any(i&a==a and j>=b for a,b in paid):
                        break
                    if check(s,j,small(s,i,j,True)):
                        paid.append((i,j))
                        count+=1
                        break
                    if j==1 and ((s==arm(0) and i.bit_count()==1)
                                 or (s[0]==7 and i==1<<(dim(s)-1))):
                        continue
                    self.assertTrue(check(s,j,small(s,i,j,False)),(s,i,j))
                    count+=1
        print('Small pending rows',count)

    def test_long(self):
        count=0
        for triple,lengths in [(True,range(6,57)),(False,range(7,28))]:
            for m in lengths:
                s=arm(m) if triple else path(m)
                if triple:
                    e=1<<(m+2)
                    hit=[(i,0) for i in [1,6,2+e]+[1<<k for k in range(3,m+2)]]
                    hit.extend([(2,3),(e,3)])
                    real=[(2,0),(2,1),(2,2),(e,0),(e,2)]
                else:
                    hit=[(1<<k,0) for k in range(1,m)]+[(1+(1<<m),0),(1,2)]
                    real=[(1,0),(1,1)]
                for private,menu in [(True,hit),(False,real)]:
                    for i,j in menu:
                        self.assertTrue(check(s,j,large(triple,m,i,j,private)),(triple,m,i,j))
                        count+=1
        print('Long pending rows',count)

    def test_discharge(self):
        for s in data:
            if s==TRI:
                continue
            if s[0]==7:
                c=chain_counts(True,len(s)-1,0,0)[0]
                charge=96 if s==arm(0) else 36 if s==arm(1) else 70
            elif s==path(len(s)):
                c=chain_counts(False,len(s),0,0)[0]
                charge=165 if s==path(3) else 105
            else:
                c=weights(s,dim(s))
                charge=177 if s==BOW else 25
            self.assertTrue(check(s,0,[(0,0,0,c,())],F(charge,1000)-1),s)

    def test_counts(self):
        for triple in (True,False):
            for m in range(1,6):
                s=arm(m) if triple else path(m)
                n=dim(s)
                for i in range(1,1<<n):
                    for j in (0,1,2):
                        a,b=chain_counts(triple,m,i,j)
                        mask=i+(((1<<j)-1)<<n)
                        self.assertEqual(b,weights(s+(mask,),n+j))
                        self.assertEqual(tuple(map(sum,zip(a,b))),weights(s,n+j))
