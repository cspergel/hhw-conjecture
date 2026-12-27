"""Helper networks searched by exact integer intervals. See REVERSE_FOUR.md.

Use bits 0..5 for the six sources. A hub code stores the incident extras in
these bits and 64 times the count of cleared arms above them. Codes 1024+i
are private two-item helpers. Codes 2048+i+j connect two extras. Code 1024
alone integrates out a free position when computing a marginal. Codes
4096+i represent a four-item helper with three private positions,
8192+i its shortening to two.
"""
from functools import cache,lru_cache
from heapq import heappush,heappop
from itertools import permutations
from unittest import TestCase
from test_live_padding import masses,edges
D=10000
S=1000000
Z=509540
bits=tuple(1<<i for i in range(6))
maps=[]
for row in (0,3):
    for order in permutations(range(3)):
        maps.append(tuple(sum(1<<((3*(i//3)+row)%6+order[i%3]) for i in range(6) if m>>i&1)
                          for m in range(64)))
@cache
def choices(d,s):
    best=min((r[d],r[s]) for r in maps)
    return [r for r in maps if (r[d],r[s])==best]
def canonical(d,s,h):
    return min((r[d],r[s],tuple(sorted((m&~63)|r[m&63] for m in h))) for r in choices(d,s))

def evaluator(lo,hi):
    tables={p:masses(p) for p in (lo,hi)}
    @cache
    def hub(p,m):
        if m>=4096:
            t=2 if m>=8192 else 3
            return tuple(D**t if m&x else D**t-(D-p)**t for x in range(64))
        if m>=1024:
            return tuple(D if m==1024 or m&x else p for x in range(64))
        q=D-p
        n=(m>>6)+(m&63).bit_count()
        return tuple(p*D**n+q*p**(n-(m&x).bit_count())*D**(m&x).bit_count()
                     for x in range(64))
    @cache
    def support(active,p):
        return tuple((x,p**x.bit_count()*(D-p)**(active.bit_count()-x.bit_count())*
                      D**(6-active.bit_count())) for x in range(64) if x&active==x)
    @lru_cache(maxsize=180000)
    def mass(d,s,h):
        result=[]
        for p in (lo,hi):
            core=tables[p]
            active=s
            for m in h:active|=m&63
            factors=[hub(p,m) for m in h]
            total=0
            for x,a in support(active,p):
                for f in factors:a*=f[x]
                total+=a*core[d|(s&~x)]
            result.append(total)
        return tuple(result)
    return mass

def after_zero(m,i):
    if not m&i:return m
    if m<1024:return m-i+64
    if m>=4096:return m-i
    return m-i-1024 if (m&63).bit_count()==2 else m-i

def search(lo,hi,cut,limit=450000,clear_hubs=False,links=False,wide=False,multi=False):
    mass=evaluator(lo,hi)
    queue=[]
    seen={}
    @lru_cache(maxsize=100000)
    def reserve_cost(pairs):
        # A wide helper ending in a singleton pays via the last private
        # zero after detachment, or becomes a pair on its own extra.
        # Assign each link to the later clearance. Ignoring cycles only
        # reduces this minimum. Charge once per endpoint, including ties
        # broken by the sequential ordering within a wide miss.
        if pairs and pairs[-1]>=2048:
            last=pairs[-1]
            values=[reserve_cost(tuple(sorted(pairs[:-1]+(1024+j,)))) for j in bits if j&last]
            if last>=4096:values.append(one+reserve_cost(pairs[:-1]))
            return min(values)
        return sum(one if pairs.count(m)==1 else 6000000000 for m in set(pairs))
    def add(key,paid):
        if paid>=cut:return
        _,s,h=key
        reserve=reserve_cost(tuple(m for m in h if m>=1024))
        pads=set()
        for m in h:
            if m&s:continue
            if 1024<=m<2048:return
            if m>=4096 and (m&63).bit_count()==1:pads.add(m&63)
        reserve+=sum(pre[8192+i in h] for i in pads)
        if paid+reserve>=cut:return
        isolated=0
        for k,m in enumerate(h):
            if m&s or (m not in bits and not (2048<=m<4096 or m>=8192 and (m&63).bit_count()==2)):continue
            if all(k==j or not m&b&63 for j,b in enumerate(h)):
                isolated=max(isolated,pre[m in bits or m<4096 and (m&63).bit_count()==2])
        reserve+=isolated
        if paid+reserve>=cut:return
        if paid<seen.get(key,cut):
            seen[key]=paid
            heappush(queue,(paid,key))
    one=max(0,D*S//(2*D-lo)-Z)**2
    def pre_cost(t):
        # X survives until its selected hit. With t private positions
        # still present its marginal is at least p / (1-q**(t+1)).
        den=D**(t+1)-(D-lo)**(t+1)
        num=lo*D**t
        hit=S*(D**2*den-(D-lo)**2*(den-num))//(D**2*den)
        return max(0,hit-Z)**2
    pre=[pre_cost(3),pre_cost(2)]
    four=max(0,S*(D**4-(D-lo)**4)//D**4-Z)**2
    masks=[m for m in range(64) if 2<=(m.bit_count())<=3]
    for d in (0,3,9):add((d,0,()),0)
    peak=0
    while queue:
        paid,key=heappop(queue)
        if paid!=seen[key]:continue
        d,s,h=key
        peak=max(peak,sum(1 if m>=1024 else (m>>6)+(m&63).bit_count() for m in h))
        if len(seen)>limit or d==63:
            return False,(len(seen),peak,paid,key)
        L,H=mass(*key)
        if clear_hubs:
            for k,m in enumerate(h):
                if m>=4096:
                    shorter=(8192 if m<8192 else 1024 if (m&63).bit_count()==1 else 2048)+(m&63)
                    add(canonical(d,s,h[:k]+(shorter,)+h[k+1:]),paid)
                if m>=1024 or (k and h[k-1]==m):continue
                rest=h[:k]+h[k+1:]
                n=(m>>6)+(m&63).bit_count()
                x=mass(*canonical(d,s,rest))[0]*lo*D**n*S//H
                pairs=tuple(1024+i for i in bits if m&i)
                add(canonical(d,s,rest+pairs),paid+min(6000000000,max(0,x-Z)**2))
        def hit(d1,s1,h1,factor):
            child=canonical(d1,s1,h1)
            a,b=mass(*child)
            u,v=L*factor,H*factor
            gap=max(0,S*a//v-Z,Z-(S*b+u-1)//u)
            add(child,paid+gap*gap)
        pending=tuple(m for m in h if m>=1024)
        prepay=sum(pre[8192+j in h] for j in bits if not s&j and (4096+j in h or 8192+j in h))
        budget=cut-paid-prepay-reserve_cost(pending)
        if multi and four<budget:
            banned=d|sum(j for j in bits if 1024+j in h)
            for mask in masks:
                if mask&banned:continue
                if four+min(one,6000000000-one)>=budget and not any(mask&m&63 for m in pending):continue
                if mask.bit_count()==2:hit(d,s,h+(8192+mask,),D**2)
                else:hit(d,s,h+(2048+mask,),D)
        for i in bits:
            if d&i or (1024+i in h and not s&i):continue
            if s&i:
                # x_i defective makes its source and all incident helpers automatic.
                reduced=tuple((1024 if m>=1024 else m^i) if m&i else m for m in h)
                n=sum((1 if m>=8192 else 2 if m>=4096 else int(m<1024)) for m in h if m&i)
                num=mass(*canonical(d,s^i,reduced))[0]*lo*D**n
                x=S*num//(D*H)
                fixed=tuple(after_zero(m,i) for m in h if m not in (1024+i,4096+i,8192+i))
                future=one*(h.count(4096+i)+h.count(8192+i))
                add(canonical(d|i,s^i,fixed),paid+future+min(6000000000,max(0,x-Z)**2))
            else:
                if not any(m&i for m in h):hit(d|i,s,h,1)
                hit(d,s|i,h,1)
            if s&i and h.count(1024+i)<2:hit(d,s,h+(1024+i,),D)
            if 1024+i in h:continue
            for k,m in enumerate(h):
                if m>=1024 or m&i or (k and h[k-1]==m):continue
                hit(d,s,h[:k]+(m|i,)+h[k+1:],D)
            hit(d,s,h+(i,),D*D)
            if wide and four<budget:
                hit(d,s,h+(4096+i,),D**3)
            if links:
                for j in bits:
                    if j>i and not j&d and 2048+i+j not in h and 1024+i not in h and 1024+j not in h:
                        hit(d,s,h+(2048+i+j,),D)
    mass.cache_clear()
    return True,(len(seen),peak)

class Network(TestCase):
    def test_intervals(self):
        total=peak=0
        from fractions import Fraction as Q
        s=Q('.49046')
        R=(1-s)/s
        for start,end,step,price in [(1640,1690,10,1),
                (1690,1740,10,5),(1740,1760,10,7),
                (1760,1780,10,9),(1780,1800,10,12),
                (1800,1820,10,14),(1820,1840,10,16),(1840,1842,2,25)]:
            p=Q(end,D)
            rate=Q(100,103)-Q('.003')
            if end<=1840:
                self.assertLess(((1+p-p**3)/R**4)**1000*s**price,1)
            else:rate-=Q('.372')
            cut=int(Q(price,1000)*S*S/(rate*Q('2.8')))+1
            self.assertGreater(Q(cut,S*S)*rate*Q('2.8'),Q(price,1000))
            for lo in range(start,end,step):
                ok,out=search(lo,lo+step,cut,clear_hubs=True,links=True,wide=True,multi=True)
                self.assertTrue(ok,(lo,out))
                n,m=out
                total+=n
                peak=max(m,peak)
        print('network states, peak retained helpers',total,peak)

    def test_reserve(self):
        from fractions import Fraction as Q
        self.assertLess((1/(2-Q('.1842'))-Q('.50954'))**2,Q('.006'))
        forced=1/(1+Q('.185')*Q('.836'))
        self.assertGreater(forced-Q('.50954'),Q('.123'))
        self.assertGreater((forced-Q('.50954'))**2,Q('.006'))
        self.assertGreater(1/(1+Q('.836')**2/(1+Q('.836')))-Q('.50954'),Q('.123'))
        self.assertGreater(1-Q('.836')**2*(1-1/Q('1.836'))-Q('.50954'),Q('.123'))

    def test_reverse_order(self):
        from fractions import Fraction as Q
        p=Q('.184')
        q=1-p
        z=Q('.50954')
        a=1-q**4
        b=1-q*q*(1-p/a)
        cost=(a-z)**2+(b-z)**2
        self.assertTrue(Q('.0042167')<cost<Q('.0042168'))
        mass=evaluator(1840,1842)
        self.assertEqual(Q(mass(0,0,(4097,))[0],mass(0,0,())[0]*D**3),a)
        self.assertEqual(Q(mass(0,1,(4097,))[0],mass(0,0,(4097,))[0]),b)

    def test_conditioning(self):
        # R has one shortened and two live arms. X1 also has a
        # direct pair and a link to X2. Partition the parent both ways.
        ps=(1640,1842)
        mass=evaluator(*ps)
        for t,p in enumerate(ps):
            q=D-p
            parent=mass(0,3,(67,2051,1025))[t]
            r_yes=p*D**3*mass(0,3,(2051,1025))[t]
            r_no=q*p*mass(0,3,(1025,1026,2051,1025))[t]
            self.assertEqual(parent,r_yes+r_no)
            x_yes=p*D*mass(0,2,(66,1024,1024))[t]
            x_no=q*p*mass(1,2,(130,1026))[t]
            self.assertEqual(D*parent,x_yes+x_no)
            # Mixed link and two private bundles sharing X1.
            joint=mass(0,3,(2051,4097,8193))[t]
            yes=p*D**3*mass(0,2,(1024,1024,1024))[t]
            no=q*(D**3-q**3)*(D**2-q**2)*mass(1,2,(1026,))[t]
            self.assertEqual(D*joint,yes+no)
            self.assertEqual(joint,p*D**2*mass(0,3,(2051,8193))[t]
                             +q*mass(0,3,(2051,8193,8193))[t])

    def test_raw(self):
        # Expand actual positive clauses. Skip all unused placeholder bits.
        ps=(1640,1842)
        mass=evaluator(*ps)
        count=0
        for d,s in [(0,0),(0,1),(0,3),(0,9),(16,3),(24,7)]:
            for h in [(),(1,),(3,),(1,1),(3,3),(3,5),(65,66),
                      (3,65,1025),(1025,1025),(1,2,1026),(128,),(64,3,5),
                      (2051,),(2051,65,1026),(2051,2053,3),(2051,2053,2054),
                      (4097,),(4097,4097),(4097,2051,3),(4097,4098,1025),
                      (8193,),(8193,2051,4097),(8195,),(2055,),(8195,2055,65),
                      (8195,8197,2054),(2055,2059,8195)]:
                if any(m&d for m in h):continue
                active=s
                for m in h:active|=m&63
                n=5
                x={}
                pools=[]
                for i,e in zip(bits,edges):
                    if active&i:
                        x[i]=1<<n
                        n+=1
                    if s&i:pools.append(x[i]|e)
                    if d&i:pools.append(e)
                for m in h:
                    if m>=1024:
                        width=2 if m>=8192 else 3 if m>=4096 else 1
                        pools.append(sum(x[i] for i in bits if i&m)|(((1<<width)-1)<<n))
                        n+=width
                    else:
                        r=1<<n
                        n+=1
                        for pad in [x[i] for i in bits if i&m]+[0]*(m>>6):
                            pools.append(pad|r|(1<<n))
                            n+=1
                hist=[0]*(n+1)
                for g in range(1<<n):
                    if all(g&e for e in pools):hist[g.bit_count()]+=1
                expected=tuple(D**(6-len(x))*sum(v*p**k*(D-p)**(n-k) for k,v in enumerate(hist)) for p in ps)
                self.assertEqual(mass(d,s,h),expected)
                self.assertEqual(mass(*canonical(d,s,h)),expected)
                count+=1
        print('network direct checks',count)

    def test_multi_zero(self):
        ps=(1640,1842)
        mass=evaluator(*ps)
        h=(8195,2055,2059)
        self.assertEqual(tuple(after_zero(m,1) for m in h),(8194,2054,2058))
        for t,p in enumerate(ps):
            q=D-p
            joint=mass(0,15,h)[t]
            yes=p*D**4*mass(0,14,())[t]
            no=q*mass(1,14,(8194,2054,2058))[t]
            self.assertEqual(D*joint,yes+no)
            self.assertEqual(joint,p*D*mass(0,15,h[1:])[t]+q*mass(0,15,(2051,2055,2059))[t])

