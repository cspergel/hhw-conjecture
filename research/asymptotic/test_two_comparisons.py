"""Numerical and combinatorial checks for TWO_COMPARISONS.md."""
from math import comb
from unittest import TestCase
from test_excess_induction import graph, canon, choices, remove, drift, window
from test_cross_or_miss import count
from functools import lru_cache


def compare(F,d,g,N):
    t=F(d,g)
    i=2*N-1
    return (d+g-1-t>=N+1 and F(d-4*N,g)>=t-8*N
            and F(d-i,g-2*N)>t-2*i-N)


def partitions(n,low=1):
    if n==0:
        yield ()
    for a in range(low,n+1):
        for rest in partitions(n-a,a):
            yield (a,)+rest


def explore(N):
    stats=set()
    @lru_cache(None)
    def visit(s,b,i,T,P,a):
        w,A,cs=graph(s)
        e=sum(w.values())
        J=len(w)-len(cs)
        if not (0<=b<=N and i==T+J and i<=4*N and T<=e+b
                and P<=max(0,T-1) and T+P+b<=5*N-3 and a<=b):
            raise AssertionError((s,b,i,T,P,a))
        if a>=2 or b==N:
            if not (a>=2 or T<=2*N-1):
                raise AssertionError
            stats.add("cut")
            return
        if e==N:
            return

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
                visit(canon(x,Y),b,T+J+1,T+1,P,a)

        for i,j in choices(w,A,cs,2):
            x,Y=copy()
            Y[i].add(j)
            Y[j].add(i)
            stats.add('link')
            visit(canon(x,Y),b,T+J+1,T,P+1,a)

        for single in (0,1):
            stats.add('empty')
            visit(s,b+1,T+J,T,P,a+single)
            for (v,) in choices(w,A,cs,1):
                x,Y=copy()
                if w[v]:
                    x[v]-=1
                    stats.add('shorten')
                    visit(canon(x,Y),b+1,T+J,T,P,a+single)
                else:
                    if len(Y[v])!=1:
                        raise AssertionError
                    remove(x,Y,v)
                    stats.add('forced')
                    visit(canon(x,Y),b+1,T+J-1,T,P,a+single)
    visit((),0,0,0,0,0)
    return visit.cache_info().misses,stats



class Comparisons(TestCase):
    def test_game(self):
        n,stats=explore(4)
        self.assertEqual(len(stats),9)
        print("states including cuts",n)

    def test_costs(self):
        for N in (2,3,5,10,25,50):
            Q=4*N+2
            d=(N+2)*Q
            g=2*d
            for F in (lambda k,G:drift(Q)(k,k+G),
                      lambda k,G:2*k+G-1-(Q//2+1)*G//Q+1):
                self.assertTrue(compare(F,d,g,N))
                t=F(d,g)
                for i in range(4*N+1):
                    for z in range(2*N+1):
                        self.assertGreaterEqual(F(d-i,g-z),t-2*i-(z+1)//2)
                    if i<=2*N-1:
                        self.assertGreater(F(d-i,g-2*N),t-2*i-N)
                if N>=25:
                    for q in range(1,N+1):
                        self.assertLessEqual(comb(3*d+q,d+q),1<<(t-9*N+q))
            # The constant vertical slope example misses the old equalities.
            self.assertIsNotNone(window(d,g,N,lambda k,n:F(k,n-k)))

    def test_extremum(self):
        cases=0
        for N in range(1,11):
            for p in partitions(N):
                q=len(p)
                sizes=tuple(a+2 for a in p)
                extreme=(N-q+3,)+(3,)*(q-1)
                n=sum(sizes)+2
                for d in range(q,n+1):
                    self.assertGreaterEqual(count(n,d,sizes),count(n,d,extreme))
                    cases+=1
        print("partition comparisons",cases)
