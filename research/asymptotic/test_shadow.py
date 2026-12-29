"""Rational constants, Gibbs updates and private restrictions for SHADOW.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_compensation import mu,t0,s,p,q
from test_padding_odds import ln,log


L=F('.184')
H=F('.222')


def C(x):return 3-3*x+x*x
def S(x):return 1-1/C(x)
def U(x):return 1+(2-S(x))*x
def V(x):return 3/C(x)


def private(n,masks,good):
    raw=[]
    for w in range(1<<n):
        if w&good or not all(w&i for i in masks):continue
        raw.append((w.bit_count(),L**w.bit_count()*(1-L)**(n-w.bit_count())))
    z=sum(y for k,y in raw)
    mean=sum(k*y for k,y in raw)/z
    entropy=sum(y/z*log(z/y) for k,y in raw)
    credit=1+n//3+entropy+mean*log(p.interval()[0])+(n-mean)*log(q.interval()[0])
    return mean,credit


class Shadow(TestCase):
    def test_slope(self):
        self.assertLess(C(L),F('2.482'))
        self.assertGreater(C(H),F('2.383'))
        self.assertGreater(3*(3-2*H)/C(L)**2,F('1.24'))
        self.assertGreater(1+1/C(L),F('1.24'))
        self.assertLess(3*(3-2*L)/C(H)**2,F('1.40'))
        self.assertLess((3-2*L)/C(H)**2,F('.47'))
        self.assertGreater(S(H),F('.58'))
        self.assertLess(U(L),mu.interval()[0])
        self.assertGreater(V(H),mu.interval()[1])
        self.assertLess(F('.05075'),F('1.24')*F('.041'))
        self.assertTrue((s*(1-s)).between('.24','.25'))
        self.assertTrue((p*q).between('.154','.155'))
        self.assertGreater(L*(1-L),F('.15'))
        self.assertLess(F('.47')**2/F('.24')+F('1.42')/F('.154'),11)
        self.assertLess(F('1.40')/(2*F('.15')),11)
        margin=2*F('.59407')**2-11*F('.041')**2
        self.assertGreater(margin,F('.98')*ln(F(2))[1])
        self.assertGreater(2*F('.27')**2-11*F('.041')**2,
                           F('.98')*F('.04')*ln(F(2))[1])
        gap=t0.interval()[0]-(1-L)**2
        self.assertGreater(F('.98')*gap**2,F('.01717816')+F('.00030'))

    def test_private(self):
        for n,clauses,good,credit in [(3,(7,3),6,'.32'),(6,(7,56,9),2,'.12')]:
            a,x=private(n,clauses,good)
            b,y=private(n,clauses,0)
            for target in mu.interval():
                m=target*(n//3)
                self.assertTrue(a<m<b)
                self.assertGreater((b-m)*x+(m-a)*y,(b-a)*F(credit))

    def test_posterior(self):
        # Old clauses share bit 1. Test fresh x against several old pools.
        for xs in [(L,H,L),(H,L,H)]:
            old={}
            for w in range(8):
                if not (w&3 and w&6):continue
                prob=F(1)
                for i,x in enumerate(xs):prob*=x if w>>i&1 else 1-x
                old[w]=prob
            for mask,x in product(range(8),(L,F('.2'),H)):
                new={w:x**w.bit_count()*(1-x)**(3-w.bit_count()) for w in range(1,8)}
                D=sum(new.values())
                self.assertEqual(D,x*C(x))
                self.assertEqual(U(x)-V(x),x*(1-x)**2/C(x))
                hits={}
                misses={}
                for w,v in old.items():
                    for a,z in new.items():
                        if w&mask:hits[w,a]=v*z/D
                        elif a&1:hits[w,a]=v*(1-S(x))*z/x
                    if not w&mask:
                        for b in (0,1):misses[w,b]=v*S(x)*(x if b else 1-x)
                self.assertEqual(sum(hits.values())+sum(misses.values()),sum(old.values()))
                self.assertEqual(hits,{(w,a):v*z/D for w,v in old.items()
                                      for a,z in new.items() if w&mask or a&1})
                for k in range(1,64):
                    z=sum(hits.values())
                    m=sum(v for (w,a),v in hits.items() if not (w|(a<<3))&k)
                    self.assertLessEqual(m,z*(1-L)**k.bit_count())
