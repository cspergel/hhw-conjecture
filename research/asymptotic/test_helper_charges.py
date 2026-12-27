"""Integer interval search for HELPER_CHARGES. Standard library."""
from functools import cache
from heapq import heappush,heappop
from fractions import Fraction as F
from unittest import TestCase
from test_live_padding import masses

D=10000
Z=509540
S=10**6
def canonical(s):
    # Sort the three columns, allowing row exchange.
    a=tuple(sorted(zip(s[:3],s[3:])))
    b=tuple(sorted(zip(s[3:],s[:3])))
    c=min(a,b)
    return (c[0][0],c[1][0],c[2][0],c[0][1],c[1][1],c[2][1])

def verify(l,u,cut):
    # -1 absent, -2 direct, () bare pad, tuple of sizes for a helped pad.
    left,right=masses(l),masses(u)
    @cache
    def weights(t):
        n=sum(t)
        def pair(p):
            a=p*D**n
            b=D-p
            for k in t:b*=D**k-(D-p)**k
            return a,b
        return pair(l),pair(u)

    @cache
    def mass(s):
        for i,t in enumerate(s):
            if isinstance(t,tuple):
                a,b=mass(s[:i]+(-1,)+s[i+1:])
                c,d=mass(s[:i]+(-2,)+s[i+1:])
                (x,y),(v,w)=weights(t)
                return x*a+y*c,v*b+w*d
        mask=sum(1<<i for i,t in enumerate(s) if t==-2)
        return left[mask],right[mask]

    def cost(a,b,c,d):
        # Numerator endpoints a,b and denominator endpoints c,d.
        return max(0,a*S//d-Z,Z-(b*S+c-1)//c)**2

    pre=[]
    def extend(t,paid):
        pre.append((t,paid))
        (x,y),(v,w)=weights(t)
        for k in range(1,5):
            h=tuple(sorted(t+(k,)))
            (a,b),(c,d)=weights(h)
            charge=cost(a+b,c+d,(x+y)*D**k,(v+w)*D**k)
            if paid+charge<cut:
                assert len(h)<6
                extend(h,paid+charge)
    extend((),0)
    queue=[]
    seen={}
    def offer(s,c):
        if c>=cut:return
        key=canonical(s)
        if c<seen.get(key,cut):
            seen[key]=c
            heappush(queue,(c,key))
    # Avoid comparisons of tuple and int in the priority queue and canonicalizer:
    # internally encode helper lists by their base-ten digits (0 is empty).
    def encode(t):return t if isinstance(t,int) else int('0'+''.join(map(str,t)))
    def decode(n):return n if n<0 else (() if n==0 else tuple(map(int,str(n))))
    for mask in (0,3,9):
        offer(tuple(-2 if mask>>i&1 else -1 for i in range(6)),0)
    while queue:
        paid,key=heappop(queue)
        if seen[key]!=paid:continue
        if key==(-2,)*6:return False,paid
        s=tuple(map(decode,key))
        L,H=mass(s)
        for i,t in enumerate(s):
            if t==-2:continue
            def replace(x):return s[:i]+(x,)+s[i+1:]
            def advance(x,loss):
                if paid+loss<cut:offer(key[:i]+(encode(x),)+key[i+1:],paid+loss)
            if t==-1:
                a,b=mass(replace(-2))
                advance(-2,cost(a,b,L,H))
                for h,early in pre:
                    (x,y),(v,w)=weights(h)
                    advance(h,early+cost(x*L+y*a,v*H+w*b,(x+y)*L,(v+w)*H))
            else:
                (x,y),(v,w)=weights(t)
                a,b=mass(replace(-1))
                low=x*a*S//H
                advance(-2,min(6*10**9,max(0,low-Z)**2))
                for k in range(1,5):
                    h=tuple(sorted(t+(k,)))
                    # Subtract the mass of a good pad and k fresh goods.
                    A=L*D**k-(D-l)**k*(L-x*a)
                    B=H*D**k-(D-u)**k*(H-v*b)
                    # Evaluate joint endpoints directly.
                    advance(h,cost(A,B,L*D**k,H*D**k))
    result=True,len(seen)
    weights.cache_clear()
    mass.cache_clear()
    return result

class Helpers(TestCase):
    def test_certificates(self):
        s=F('.49046')
        R=(1-s)/s
        total=0
        for start,end,step,cut,price in [(1640,1690,10,400000000,1),
                (1690,1740,10,3000000000,8),(1740,1760,10,3700000000,10),
                (1760,1840,10,6700000000,18),(1840,1842,2,15000000000,25)]:
            p=F(end,D)
            rate=F(100,103)-F('.003')
            if end<=1840:
                self.assertLess(((1+p-p**3)/R**4)**1000*s**price,1)
            else:rate-=F('.372')
            self.assertGreater(F(cut,S*S)*rate*F('2.8'),F(price,1000))
            for l in range(start,end,step):
                ok,n=verify(l,l+step,cut)
                self.assertTrue(ok,(l,n))
                total+=n
        print('helper interval states',total)

    def test_misses(self):
        q=F('.836')
        z=F('.50954')
        self.assertGreater(1-q**6-z,F('.123'))
        self.assertGreater(F('.123')**2,F('.015'))
        self.assertGreater(1/(1+F('.836')*F('.185'))-z,F('.123'))
        for w in range(2,33):
            # In the unsaturated region x in [z,z+sqrt(.006)] the
            # ratio (1-(1-x)q^(w-1)-z)/(x-z) decreases.
            self.assertGreater((1-(1-z-F('.078'))*q**(w-1)-z)**2,
                               w*F('.078')**2)
        self.assertGreater(F('.078')**2,F('.006'))
        self.assertLess(33*F('.006')*q**33,F('.003')*(1-q**33-z)**2)
        self.assertLess(34*q,33)
        # Earlier six-source and live-padding checks still have room.
        for low,high,price in [(F('.0037691874'),F('.0158905938'),F('.008')),
                               (F('.0080476253'),F('.0158905938'),F('.018')),
                               (F('.012072811705'),F('.016179603149'),F('.018'))]:
            rate=F(100,103)-F('.003')
            self.assertGreater(rate*F('2.8')*low,price)
            self.assertGreater((rate-F('.372'))*F('2.8')*high,F('.025'))

