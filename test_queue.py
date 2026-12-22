"""Exact checks for QUEUE.md, including adaptive slot assignment."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_settlement import m,w,e,p,z,eta,mu,g,conv,power


def ratios(other,k,t):
    n=power(m,k)
    d=conv(conv(w,other),power(m,k-2))+[0,0]
    return [z**i/(1-t+(2*t-1)*F(x,y))
            for i,(x,y) in enumerate(zip(d,n))]


def good(s,weights):
    return sum(x*y for x,y in zip(s,weights))/sum(x*y for x,y in zip(m,weights))


class Queue(TestCase):
    def test_hidden_misses(self):
        for group,k,t,bound in [(w,10,F(999,1000),F(768,1000)),
                                (e,7,F(220,1000),F(1))]:
            r=ratios(group,k,t)
            for s in [w,e]:
                base=good(s,[z**j for j in range(4)])
                for i in range(3*(k-1)+1):
                    self.assertGreater(good(s,r[i:i+4]),base*bound)
        self.assertGreater(F(768,1000)*F(467,1000),F(358,1000))

    def test_permutation(self):
        # Each ordered label tuple has a unique final assignment even
        # when a later answer chooses which slot is assigned to which block.
        patterns=tuple(p)
        seen=set()
        for a,b,c,d in product(patterns,repeat=4):
            # a,b are the two primary patterns, c the hidden extra.
            # Pick the first of two physical blocks from the birth answer.
            first=int(bool((a|b)&2))
            # Select hidden vs new input using another public answer.
            use_hidden=bool(a&4)
            out=[None,None]
            out[first],out[1-first]=(c,d) if use_hidden else (d,c)
            seen.add((a,b,*out))
        self.assertEqual(len(seen),len(p)**4)

    def test_rolling(self):
        drift=eta-mu-F(1,3)
        endpoint=F(283705,10**6)
        stock=F(3,10000)*F(2616,1000)
        h=F(8,3)-eta
        # dt, dk, dP*, dvertices, dlinks, dM, dU, dD, exposed, tariff
        changes=[
            (2,-2,2,0,0,-1,-F(2,3),-h,0,583),
            (1,-1,2,0,0,-1,F(1,3),eta-F(5,3),0,0),
            (1,-1,1,0,0,-1,0,eta-F(4,3),0,32),
            (1,-2,4,0,0,-2,-F(1,3),2*eta-F(10,3),0,338),
            (1,0,1,1,2,-1,0,drift,1,292),
            (1,0,1,1,2,-1,0,drift,2,583),
            (1,0,2,2,3,-2,0,2*drift,2,583)]
        for t,k,f,v,l,M,u,d,a,cap in changes:
            self.assertEqual(t+2*k+F(f,3)-l-F(2*M,3),u)
            self.assertEqual(k-F(f,3)-v*mu-M*eta,d)
            self.assertLess(-u+a*endpoint+stock+F(87,1000)*d,F(cap,1000))
            self.assertIn(t+2*k-v-l-2*M,(0,1))
            if d>0:
                self.assertLess(h+d,F(1334,1000))
        self.assertGreater(F(467,1000)*(F(29,100000)-F(583,10**7))/(5*g),
                           F(536,100000))

    def test_no_crossing(self):
        # H-scaled upper estimates with 2R possible M conversions.
        X=(.271+.045*3.5+1.11*.31+.396*3.5+.667*3.6+
           .502*3.5+.223*10.5+.2*.38+.27*1.24)
        self.assertLess(X,10)
        self.assertLess(10.5*10+10.5+3+4*(.43+.31+2.48)+
                        2*(3.5+.41+.38)+3.6+.1+1.24,240)
