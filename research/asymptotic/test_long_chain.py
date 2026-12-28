"""Finite anchors for LONG_CHAIN.md. Exact arithmetic modulo 4p^2=6p-1."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_joint_draw import P0,P1,pairmul


def lower(a):
    return min(a[0]+P0*a[1],a[0]+P1*a[1])


def add(a,b):
    return tuple(x+y for x,y in zip(a,b))


def scaled(z,a):
    return tuple(z*x for x in a)


def event(m,mask,j,hit):
    # Bits 0,1,2 are x,b,c. Bit i+2 is y_i.
    n=m+3+j
    edges=[9]+[3<<i for i in range(3,m+2)]
    full=mask|(((1<<j)-1)<<(m+3))
    counts=[0]*(n+1)
    for a in range(1<<n):
        if not a&7 or not all(a&e for e in edges) or bool(a&full)!=hit:
            continue
        h=int(m==3 and mask==8 and j==0 and a&48==48)
        counts[a.bit_count()]+=1<<h
    Z=M=(0,0)
    for i,c in enumerate(counts):
        t=(c<<(m+2),0)
        for k in range(n):
            t=pairmul(t,(0,1) if k<i else (1,-1))
        Z=add(Z,t)
        M=add(M,scaled(i,t))
    return Z,M


def exits(m):
    for i in range(m):
        yield 1 if not i else 1<<(i+2),0,True
    end=1<<(m+2)
    for member in (2,4,end):
        yield member,0,False
    for member in (2,4):
        yield member,1,False
    for j in (1,2,3):
        yield 0,j,False
    for subset in (6,2|end,4|end):
        yield subset,0,True
    for member in (2,4,end):
        yield member,2,True
    yield 0,4,True


class LongChain(TestCase):
    def test_anchors(self):
        self.assertGreater((3-4*P0)**2,5)
        self.assertLess((3-4*P1)**2,5)
        for m in (2,3,4):
            for mask,j,hit in exits(m):
                z,w=event(m,mask,j,hit)
                self.assertGreaterEqual(lower(z),1,(m,mask,j))
                M=(F(1,2),m+4+j)
                self.assertGreater(lower(add(w,scaled(-1,pairmul(z,M)))),0)
                if m==2 and mask in (2,4) and j==1:
                    self.assertEqual(z,(1,0))

    def test_classification(self):
        for m in range(2,13):
            rules=list(exits(m))
            for mask,j in product(range(1<<(m+3)),range(5)):
                if not mask+j or (mask==1<<(m+2) and j==1):
                    continue
                # All nonterminal path vertices admit a private hit.
                if mask & (((1<<(m+2))-1)^6):
                    continue
                self.assertTrue(any((a&mask==a and b<=j) if hit else
                                    (a==mask and b==j) for a,b,hit in rules))

    def test_internal(self):
        A0=2*(1-(1-P0)**3)
        A1=4*(P0+(1-P1)*P0*(1-(1-P0)**2))
        B1=2*(1-(1-P0)**2)
        B2=4*(P0+(1-P1)*P0**2)
        self.assertGreater(A0,F(94,100))
        self.assertGreater(A1,F(977,1000))
        self.assertGreater(2*P0*A1+4*P0*(1-P1)*A0,F(954,1000))
        self.assertGreater(B1,F(69,100))
        self.assertGreater(B2,F(88,100))
        self.assertGreater(2*P0*B2+4*P0*(1-P1)*B1,F(76,100))
        self.assertGreater(8*P0*F(954,1000)*F(69,100),1)
        self.assertGreater(8*P0*F(94,100)*F(76,100),1)
        self.assertGreater(8*P0*F(69,100),1)
        for m in (5,6):
            self.assertGreater(1+m//2,F(1,2)+(m+8)*P1)
        self.assertLess(2*P1,1)
