"""Restricted cross-check for OVERLAP_FAMILY.md."""
from functools import cache
from heapq import heappop,heappush
from unittest import TestCase
from test_hub_network import choices,bits,D,S,Z
from test_live_padding import masses

def canon(d,s,h,r):
    return min((m[d],m[s],tuple(sorted((m[a],t) for a,t in h)),r) for m in choices(d,s))

def evaluator(lo,hi):
    @cache
    def table(p):
        return masses(p)
    @cache
    def core(p,d,s):
        # Unconditional six selected source requirements, using
        # independent placeholders even at unused coordinates.
        x=s
        total=0
        while True:
            k=x.bit_count()
            total+=p**k*(D-p)**(s.bit_count()-k)*table(p)[d|(s^x)]
            if not x:return total*D**(6-s.bit_count())
            x=(x-1)&s
    @cache
    def mass(key):
        d,s,h,r=key
        # Inclusion-exclusion of helper failures. A failure sets all
        # its extras good, so incident padded sources become direct.
        def value(p):
            q=D-p
            def term(a,t):
                n=a.bit_count()+t
                assert n<=8
                return core(p,d|(s&a),s&~a)*q**n*D**(8-n)
            v=term(0,0)
            for a,t in h:v-=term(a,t+r)
            if len(h)==2:
                (a,t),(b,u)=h
                v+=term(a|b,t+u+r)
            return v
        return value(lo),value(hi)
    return mass

def search(lo,hi,cut,limit=300000):
    mass=evaluator(lo,hi)
    seen={}
    queue=[]
    def add(key,c):
        if c<seen.get(key,cut):
            seen[key]=c
            heappush(queue,(c,key))
    for d in (0,3,9):add(canon(d,0,(),0),0)
    while queue:
        cost,key=heappop(queue)
        if seen[key]!=cost:continue
        d,s,h,r=key
        if len(seen)>limit or (d==63 and len(h)==2 and r==0 and all(t==1 for a,t in h)):
            return False,(len(seen),cost,key)
        l,u=mass(key)
        def step(d1,s1,h1,r1,zero=False):
            child=canon(d1,s1,h1,r1)
            a,b=mass(child)
            if zero:
                x=S-((D-lo)*S*b+D*l-1)//(D*l)
                price=min(6000000000,max(0,x-Z)**2)
            else:
                price=max(0,S*a//u-Z,Z-(S*b+l-1)//l)**2
            add(child,cost+price)
        for i in bits:
            if d&i:continue
            if s&i:
                step(d|i,s^i,tuple((a&~i,t) for a,t in h),r,True)
            else:
                if not any(a&i for a,t in h):step(d|i,s,h,r)
                step(d,s|i,h,r)
        if r:step(d,s,h,r-1,True)
        for j,(a,t) in enumerate(h):
            if t>1 and (len(h)==2 or t>2):
                step(d,s,h[:j]+((a,t-1),)+h[j+1:],r,True)
        if len(h)==2:continue
        for a in range(1,64):
            if a&d or a.bit_count()>2:continue
            for t in range(2,5-a.bit_count()):
                if not h:step(d,s,((a,t),),0)
                else:
                    b,v=h[0]
                    for k in range(1,min(t,v)):
                        step(d,s,((a,t-k),(b,v-k)),k)
    return True,len(seen)

class TwoOverlaps(TestCase):
    def test_high(self):
        ok,out=search(1840,1842,15000000000)
        self.assertTrue(ok,out)
        print('two overlapping helpers, high interval',out)

