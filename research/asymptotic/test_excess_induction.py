"""Arithmetic and forest checks for EXCESS_INDUCTION.md."""
from functools import lru_cache
from itertools import combinations, product
from unittest import TestCase
from test_vertical_forests import model,tile

def marks():
    return [(d,g) for d in range(5,521) for g in range(4,2*d+1) if tile(model,d,2*d-g)]

def window(d,g,N,cost=model):
    t=cost(d,d+g)
    for b in range(N):
        for r in range(2*N-1):
            k=d-2*b-r
            G=g-2*b
            H=t-5*b-2*r
            for j in range(3):
                if j==1 and r>N-1-b:continue
                if j==2 and r>1:continue
                if cost(k,k+G-j)!=H:return b,r,j


def drift(Q):
    def cost(d,n):
        g=n-d
        s,u=divmod((Q//2+1)*g-(Q+1)*d,Q)
        s-=1
        if s==0 and u==Q-1:
            s=1
        return n-1-max(0,(g+1)//2-d,s)
    return cost


# Components are trees of core pools. Edges stand for positive
# two-label links. Vertex weights are the core sizes minus two.

def canon(w,A):
    seen=set()
    def root(i,p):
        seen.add(i)
        return w[i],tuple(sorted(root(j,i) for j in A[i] if j!=p))
    out=[]
    for i in w:
        if i not in seen and (w[i] or A[i]):
            old=seen.copy()
            root(i,None)
            out.append(min(root(j,None) for j in seen-old))
    return tuple(sorted(out))


def graph(s):
    w,A={},{}
    def load(t,p):
        i=len(w)
        w[i]=t[0]
        A[i]=set()
        if p is not None:
            A[i].add(p)
            A[p].add(i)
        for sub in t[1]:
            load(sub,i)
    comps=[]
    for t in s:
        start=len(w)
        load(t,None)
        comps.append(range(start,len(w)))
    return w,A,comps


def remove(w,A,i):
    for j in A.pop(i):
        A[j].remove(i)
    del w[i]


def choices(w,A,cs,p):
    for subset in combinations(cs,p):
        for picks in product(*[[i for i in c if len(A[i])<w[i]+2]
                                for c in subset]):
            yield picks


def explore(N):
    stats=set()
    @lru_cache(None)
    def visit(s,b,r,T,P):
        w,A,cs=graph(s)
        e=sum(w.values())
        J=len(w)-len(cs)
        delta=r-J
        if not (0<=b<N and 0<=r<=2*N-2 and 0<=delta==T-2*b
                and e>=T-b and P<=max(0,T-1) and len(w)<=T
                and T+P+b<=5*N-4 and all(len(A[i])<=w[i]+2 for i in w)):
            raise AssertionError((s,b,r,T,P))
        if e==N:
            return
        if not delta<=N-1-b:
            raise AssertionError("representative outside width-one range")

        def copy():
            return w.copy(),{i:a.copy() for i,a in A.items()}

        # Any three selected labels, one private contact per component.
        for p in range(4):
            for picks in choices(w,A,cs,p):
                x,Y=copy()
                n=len(w)
                x[n]=1+sum(w[i] for i in picks)
                Y[n]=set()
                for i in picks:
                    for j in Y[i]:
                        Y[n].add(j)
                        Y[j].add(n)
                    remove(x,Y,i)
                stats.add(('triple',p))
                visit(canon(x,Y),b,r+1,T+1,P)

        for i,j in choices(w,A,cs,2):
            x,Y=copy()
            Y[i].add(j)
            Y[j].add(i)
            stats.add('link')
            visit(canon(x,Y),b,r+1,T,P+1)

        if delta<2:
            return
        stats.add('empty')
        visit(s,b+1,r-2,T,P)
        for (i,) in choices(w,A,cs,1):
            x,Y=copy()
            if w[i]:
                x[i]-=1
                stats.add('shorten')
                visit(canon(x,Y),b+1,r-2,T,P)
            else:
                # Private label on a nonisolated two-label core.
                if len(Y[i])!=1:
                    raise AssertionError
                remove(x,Y,i)
                stats.add('forced')
                visit(canon(x,Y),b+1,r-3,T,P)
    visit((),0,0,0,0)
    return visit.cache_info().misses,stats


class Growth(TestCase):
    def test_transitions(self):
        cases,branches=explore(5)
        print("core forest states",cases,branches)
        self.assertEqual(len(branches),8)

    def test_windows(self):
        self.assertEqual(len(marks()),9)
        for d,g in marks():
            self.assertIsNone(window(d,g,50))
            self.assertEqual(window(d,g,51),(0,100,0))
        self.assertEqual(model(104,606),456)
        self.assertEqual(3*104+502//4,437)
        for N in [2,3,5,10,20,50,100]:
            self.assertIsNone(window(10*N,20*N,N,drift(2*N)))
