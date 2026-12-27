"""Finite part of the graph price lemma. Standard library only."""
from functools import cache
from fractions import Fraction as Q
from unittest import TestCase
from itertools import combinations

def partitions(n,least=1):
    if n==0:
        yield ()
    for k in range(least,n+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest

def exact_depth(n):
    # States are sets of good masks. Enumerate every OR, including mixed pools.
    masks=[sum(1<<g for g in range(1<<n) if g&pool==pool)
           for pool in range(1,1<<n)]
    @cache
    def fits(states,t):
        if states.bit_count()<=1:return True
        if states.bit_count()>1<<t:return False
        for mask in masks:
            miss=states&mask
            hit=states^miss
            if not hit or not miss:continue
            if max(hit.bit_count(),miss.bit_count())>1<<(t-1):continue
            if fits(hit,t-1) and fits(miss,t-1):return True
        return False
    def solve(states):
        bits=sum(1<<g for g in states)
        return next(t for t in range(n) if fits(bits,t))
    solve.cache_clear=fits.cache_clear
    return solve

class Settlement(TestCase):
    def test_cliques(self):
        checks=0
        for n in range(2,9):
            solve=exact_depth(n)
            for parts in partitions(n):
                if max(parts)==1:continue
                groups=[((1<<k)-1)<<sum(parts[:i]) for i,k in enumerate(parts)]
                for g in range(1,len(parts)+1):
                    states=frozenset(x for x in range(1<<n) if x.bit_count()==g
                                     and all((x&mask).bit_count()<=1 for mask in groups))
                    depth=solve(states)
                    self.assertGreaterEqual(depth,n-len(parts),(parts,g))
                    if g==1:self.assertEqual(depth,n-1)
                    if g==len(parts):self.assertEqual(depth,n-len(parts))
                    checks+=1
            solve.cache_clear()
        print('exact clique settlements',checks)

# A tuple is the unordered forest of children of a universal vertex.
@cache
def size(t):return 1+sum(map(size,t))
@cache
def edges(t):return size(t)-1+sum(map(edges,t))
def grow(nodes,left,first=0):
    if not left:
        yield ()
        return
    for i in range(first,len(nodes)):
        if size(nodes[i])<=left:
            for rest in grow(nodes,left-size(nodes[i]),i):
                yield (nodes[i],)+rest

def shapes():
    nodes=[()]
    for n in range(2,7):
        nodes.extend(list(grow(tuple(nodes),n-1)))
    return nodes

@cache
def plans(t):
    # (fixed, pending credits, retained forks)
    m=size(t)
    if m==1:return {(0,0,0)}
    if m==3 and edges(t)==2:return {(0,0,1)}
    accum={(1,0,0)}
    for child in t:
        accum={tuple(i+j for i,j in zip(x,y)) for x in accum for y in plans(child)}
    return accum|{(0,m-1,0)}

@cache
def prob(t,p):
    value=p
    for child in t:value*=prob(child,p)
    return value+(1-p)*p**(size(t)-1)

s=Q('.49046')
R=(1-s)/s
r=Q('1.0322')

def fifth_weight(y,f,k,c,base=s):
    return y**(4*(f+k)+5*c)*base**(3*(f+k)-5*k)

def verify():
    nodes=shapes()
    count=0
    for j in range(1140,1842):
        p=Q(j,10000)
        rate=R if j<1840 else r
        y=(p+(1-p)*p*p)/R**2
        @cache
        def cost(f,k,c):
            return fifth_weight(y,f,k,c)
        for t in nodes:
            if size(t)==1 or plans(t)=={(0,0,1)}:continue
            upper=prob(t,p+Q(1,10000))/rate**edges(t)
            if upper**5>max(cost(*plan) for plan in plans(t)):
                return False,(j,t,plans(t),float(upper**5/max(cost(*plan) for plan in plans(t))))
            count+=1
    return True,count

class Price(TestCase):
    def test_conversion(self):
        for b in (Q(0),Q(1,5),Q(2,7)):
            a=3-2*b
            for f,k,c in set().union(*map(plans,shapes())):
                price=f*a+k*(a-1)+c*(a-b/2)
                power=price.denominator*(a-b/2).denominator
                self.assertEqual(fifth_weight(s**int(power*(a-b/2)),f,k,c,s**power),
                                 s**int(5*power*price))

    def test_graphs(self):
        ok,runs=verify()
        self.assertTrue(ok,runs)
        print('graph and parameter interval checks',runs)
    def test_induction(self):
        self.assertTrue(r**1000<R**1000*s**9)
        self.assertGreater(R*R*s**3,Q('.114')+(1-Q('.114'))*Q('.114')**2)
        self.assertGreater(r**6,R*(1+Q('.151')))
        self.assertGreater(r**6,R*(1+Q('.029'))*(R/r)**4)
        self.assertGreater(r,(R/r)**2)
        self.assertGreater(r**21,7*R**6*s**6)
        self.assertGreater(r**7,Q(8,7)*R*s)

