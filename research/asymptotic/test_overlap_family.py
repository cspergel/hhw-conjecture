"""Shared clearing labels in singleton helpers."""
from functools import cache,lru_cache
from heapq import heappop,heappush
from itertools import combinations
from unittest import TestCase
from fractions import Fraction as Q
from test_live_padding import masses,edges
from test_hub_network import choices,bits,D,S,Z

def positions(x):
    while x:
        i=x&-x
        yield i
        x^=i

def canon(d,s,h):
    # Sort rows by mapped extra masks and size. Sort side columns
    # by their incidences. Unresolved row ties need no identification.
    best=None
    for m in choices(d,s):
        rows=sorted(((m[a&63],a.bit_count(),a&~63) for a in h))
        out=[a for a,k,b in rows]
        cols={}
        for j,(_,_,b) in enumerate(rows):
            for i in positions(b):cols[i]=cols.get(i,0)|(1<<j)
        for j,c in enumerate(sorted(cols.values()),6):
            for i in positions(c):out[i.bit_length()-1]|=1<<j
        key=m[d],m[s],tuple(out)
        if best is None or key<best:best=key
    return best

def evaluator(lo,hi):
    @cache
    def core(p,d,s):
        x=s
        total=0
        while True:
            k=x.bit_count()
            total+=p**k*(D-p)**(s.bit_count()-k)*tables[p][d|(s^x)]
            if not x:return total*D**(6-s.bit_count())
            x=(x-1)&s
    tables={p:masses(p) for p in (lo,hi)}
    @lru_cache(maxsize=100000)
    def mass(key):
        d,s,h=key
        # Each helper has one private leaf in addition to its mask.
        terms=[(0,0)]
        for a in h:terms += [(b|a,t+1) for b,t in terms]
        def value(p):
            v=0
            for b,t in terms:
                n=b.bit_count()+t
                assert n<=4*len(h)
                v+=(-1 if t%2 else 1)*core(p,d|(s&b),s&~b)*(D-p)**n*D**(4*len(h)-n)
            return v
        return value(lo),value(hi)
    return mass

def retire(h):
    # Only after pricing a transition, remove isolated complete
    # forks whose center is a side label, never a selected extra.
    centers={a for a in h if a>=64 and a.bit_count()==1 and h.count(a)==2
             and all(a==b or not a&b for b in h)}
    return tuple(a for a in h if a not in centers)

def search(lo,hi,cut,limit=250000,bound=None,forks=False,retirement=False,fast=False,onefork=False):
    mass=evaluator(lo,hi)
    seen={}
    queue=[]
    one=(D*S//(2*D-lo)-Z)**2
    def first(k):
        den=D**k-(D-lo)**k
        num=lo*D**(k-1)
        return max(0,S*(D**2*den-(D-lo)**2*(den-num))//(D**2*den)-Z)**2
    pre={2:first(3),3:first(4)}
    four=max(0,S*(D**4-(D-lo)**4)//D**4-Z)**2
    @lru_cache(maxsize=50000)
    def singleton_cost(h):
        # Pick the last companion of the first helper. Pay once for
        # one assigned leaf, or the cap for all its incident leaves.
        if not h:return 0
        if forks and not onefork and h[0]&~63:return singleton_cost(h[1:])
        best=one+singleton_cost(h[1:])
        for i in positions(h[0]):
            if any(a&i for a in h[1:]):
                best=min(best,6000000000+singleton_cost(tuple(a for a in h if not a&i)))
        return best
    @lru_cache(maxsize=50000)
    def reserve(h):
        best=singleton_cost(h)
        if not onefork or not h:return best
        shared=0
        for a in h:shared|=a&~63
        for i in positions(shared):
            rest=tuple(a for a in h if not a&i)
            if len(h)-len(rest)<=2:
                best=min(best,singleton_cost(rest))
        return best
    def add(d,s,h,c):
        if c>=cut:return
        if retirement:h=retire(h)
        if fast:
            alone={a for a in h if a>=64 and a.bit_count()==1 and sum(bool(b&a) for b in h)==1}
            if alone:
                c+=one*len(alone)
                h=tuple(a for a in h if a not in alone)
        if any(a<64 and a.bit_count()==1 and not a&s for a in h):return
        rem=cut-c-reserve(h)
        if rem<=0:return
        isolated=0
        for j,a in enumerate(h):
            if not a&63 or a&s or a.bit_count()==1:continue
            if (fast or pre[a.bit_count()]>=rem) and all(i==j or not a&b for i,b in enumerate(h)):
                isolated+=pre[a.bit_count()]
                if isolated>=rem:return
        key=canon(d,s,h)
        if c<seen.get(key,cut):
            seen[key]=c
            heappush(queue,(c,key))
    for d in (0,3,9):add(d,0,(),0)
    peak=0
    while queue:
        cost,key=heappop(queue)
        if seen[key]!=cost:continue
        d,s,h=key
        peak=max(peak,len(h))
        done=not h or (forks and all(a>=64 and a.bit_count()==1 and h.count(a)==2 for a in h))
        if len(seen)>limit or len(h)>10 or (d==63 and done):
            return False,(len(seen),peak,cost,key)
        l,u=mass(key)
        def zero(d1,s1,h1,move=True):
            b=mass((d1,s1,h1))[1]
            b*=D**(4*(len(h)-len(h1)))
            # Each vanished clause leaves a forced singleton.
            b=b//D**(len(h)-len(h1))*hi**(len(h)-len(h1))
            x=S-((D-lo)*S*b+D*l-1)//(D*l)
            if move:add(d1,s1,h1,cost+min(6000000000,max(0,x-Z)**2))
            return max(x,lo*S//D)
        def hit(d1,s1,h1):
            a,b=mass((d1,s1,h1))
            scale=D**(4*(len(h1)-len(h)))
            gap=max(0,S*a//(u*scale)-Z,Z-(S*b+l*scale-1)//(l*scale))
            add(d1,s1,h1,cost+gap*gap)
        used=0
        for a in h:used|=a
        probs={}
        for i in positions(s|(used if fast else used&~63)):
            probs[i]=zero(d|(s&i),s&~i,tuple(a&~i for a in h if a!=i),bool(i&(s|~63)))
        for i in positions(63&~(d|s)):
            if not used&i:hit(d|i,s,h)
            hit(d,s|i,h)
        if bound is not None and len(h)>=bound:continue
        fresh=1<<max(6,used.bit_length())
        existing=list(positions((63&~d)|(used&~63)))
        for k in (1,2,3):
            if k==3 and cost+four+reserve(h)>=cut:continue
            allowed=existing
            if fast:
                allowed=[i for i in existing if max(0,S-((S-probs.get(i,0))*(D-lo)**k+D**k-1)//D**k-Z)**2+cost+reserve(h)<cut]
            for j in range(1,k+1):
                for sub in combinations(allowed,j):
                    a=sum(sub)|((1<<(k-j))-1)*fresh
                    if not a&63:continue
                    if k==1 and not a&s:continue
                    if k>=2 and any(i in h for i in sub):continue
                    hit(d,s,h+(a,))
    return True,(len(seen),peak)

class Family(TestCase):
    def test_intervals(self):
        s=Q('.49046')
        R=(1-s)/s
        total=peak=0
        for start,end,price in [(1640,1690,1),(1690,1740,5),(1740,1760,7),
                (1760,1780,9),(1780,1800,12),(1800,1820,14),(1820,1840,16),
                (1840,1842,25)]:
            p=Q(end,D)
            rate=Q(100,103)-Q('.003')
            cut=360000000*price
            if end<=1840:
                self.assertLess(((1+p-p**3)/R**4)**1000*s**price,1)
            else:
                rate-=295*Q('.0012')
                cut=14200000000
            self.assertGreater(Q(cut,S*S)*rate*Q('2.88'),Q(price,1000))
            for lo in range(start,end,10):
                ok,out=search(lo,min(lo+10,end),cut)
                self.assertTrue(ok,(lo,out))
                n,m=out
                total+=n
                peak=max(peak,m)
        print('overlap states, peak',total,peak)

    def test_raw(self):
        ps=(1640,1842)
        mass=evaluator(*ps)
        count=0
        for d,s in ((0,0),(0,1),(0,3),(0,11),(16,3)):
            for h in ((193,66),(193,194),(67,70,65),(67,66,2),(64,64,64),
                      (3,6,5),(67,70,69,64),(65,129,193),(65,66,68),(7,11)):
                active=s
                for a in h:active|=a
                names={i:1<<(5+j) for j,i in enumerate(positions(active))}
                n=5+len(names)
                pools=[]
                for i,e in zip(bits,edges):
                    if i&d:pools.append(e)
                    if i&s:pools.append(e|names[i])
                for a in h:
                    pools.append(sum(names[i] for i in positions(a))|(1<<n))
                    n+=1
                hist=[0]*(n+1)
                for x in range(1<<n):
                    if all(x&e for e in pools):hist[x.bit_count()]+=1
                expected=tuple(D**(11+4*len(h)-n)*sum(v*p**k*(D-p)**(n-k)
                    for k,v in enumerate(hist)) for p in ps)
                self.assertEqual(mass((d,s,h)),expected)
                self.assertEqual(mass(canon(d,s,h)),expected)
                count+=1
        print('overlap direct expansions',count)

    def test_zero(self):
        ps=(1640,1842)
        mass=evaluator(*ps)
        for j,p in enumerate(ps):
            q=D-p
            # Setting the shared side label good creates two singletons.
            v=mass((0,3,(64,64,65,66)))[j]
            self.assertEqual(D*v,p*D**16*mass((0,3,()))[j]+q*p**2*D**6*mass((0,3,(1,2)))[j])
            # Clearing X1 also converts its selected hit to a direct edge.
            v=mass((0,3,(1,65,67)))[j]
            self.assertEqual(D*v,p*D**12*mass((0,2,()))[j]+q*p*D**3*mass((1,2,(64,66)))[j])

