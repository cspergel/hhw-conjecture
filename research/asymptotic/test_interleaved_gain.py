"""Finite checks for the interleaved, overlapping and tilted bounds."""
from fractions import Fraction as F
from itertools import combinations
from functools import lru_cache
from math import log2
from unittest import TestCase

D = F(1,10**12)
L = F(694,1000)  # upper bound on ln 2
C = 4/(3*L)


@lru_cache(None)
def matching(edges):
    if not edges:
        return 0
    e = edges[0]
    return max(matching(edges[1:]), 1+matching(tuple(x for x in edges if not x&e)))


class Gains(TestCase):
    def test_constants(self):
        self.assertGreater(sum(L**i/j for i,j in enumerate([1,1,2,6,24,120])),2)
        q=F(794,1000)
        self.assertGreater(q**3,F(1,2))
        c=F(1,1000)
        A=F(1001,10**6)
        self.assertLess((1+(q*q*(1+A))**4)**3,2)
        self.assertGreater(C*(F(1,2)-q**4)**2,11*A)
        for b in [F(1,2)-F(9,19),1/(1+q)-F(1,2),
                  F(1,6),F(1,2)-F(588,1000)*q]:
            self.assertGreater(C*b*b,A)
        self.assertGreater(C*(F(1,2)-F(588,1000)**2)**2,3*A)
        self.assertGreater(c/2-L*c*c/8,F(49,100000))
        self.assertLess((15*D)**2,4*(2/L)*D/4)
        e=F(4,10**6)
        self.assertGreater(C*e*e,12*D)
        self.assertLess(2*e/(F(1,5)*F(4,9)*F(69,100)),F(14,100000))

    def test_exterior_updates(self):
        n=5
        bits=[1<<i for i in range(n)]
        pairs=[a|b for a,b in combinations(bits,2)]
        new=1<<n
        for mask in range(1<<len(pairs)):
            edges=tuple(e for i,e in enumerate(pairs) if mask>>i&1)
            before=2*n-matching(edges)
            for query in bits+pairs:
                if query in edges:
                    continue
                hit=2*(n+1)-matching(edges+((new|query,) if query in bits else ()))
                fixed=query
                for e in edges:
                    if e&query:
                        fixed|=e
                miss=2*(n-fixed.bit_count())-matching(tuple(e for e in edges if not e&fixed))
                # Twice L. Balanced drift <= -1/4 in L.
                self.assertLessEqual(hit+miss,2*before-1)
                self.assertLessEqual(hit-before,2)

    def test_reference_reset(self):
        # Conditional product mass ratio upon removing every clause at bit 0.
        for mask in range(1<<6):
            edges=[e for i,e in enumerate([3,5,6,9,10,12]) if mask>>i&1]
            for p in (F(21,100),F(1,3)):
                def mass(rows,require=False):
                    return sum(p**x.bit_count()*(1-p)**(4-x.bit_count())
                               for x in range(16) if all(e&x for e in rows)
                               and (not require or x&1))
                self.assertEqual(mass([e for e in edges if not e&1])*p,mass(edges,True))

    def test_overlap(self):
        q=F(7,10)
        self.assertGreater(q**7/((1-q)*(1+q+q*q+q**3)**2),F(4,100))
        self.assertLess(F(83,100)**40,F(1,1000))
        for a in range(2,101):
            c=F(41,10000)*F(20,41)**(a-2)
            self.assertLess(F(1,1000)**a,c/(16*a))
            self.assertLess(c/(16*a),q**a)
            self.assertLess(-2*log2(1-float(c/(16*a))),4*float(c/(16*a)))

    def test_tilt(self):
        p=F(238,1000)
        q=1-p
        a=1/(1+q+q*q)
        b=1/(1+q)
        P=F(131,10000)
        T=F(172,10000)
        C0=2000/(1001*L)
        half=F(1,2)
        self.assertGreater(C0*(b-half)**2,P)
        self.assertGreater(C0/36,T)
        for k,last in [(2,4),(5,19)]:
            self.assertGreater(C0*(half-(1-a)**k)**2,last*T)
        for r in (a,1-(1-a)*q):
            self.assertGreater(C0*(r-half)**2+P*(1-(half+1000*r)/1001)-P*P*L/8008,T)
        self.assertGreater(2*C0*(r-half),P)
        self.assertLess((float(1-a)**1000*2**float(T))**(20/1001),2**(1/1001)-1)
        x=p/q
        rate=1-log2(x)+float(1-p+p*p/3)*(float(T)+log2((1+x)**3-1))
        self.assertGreater(rate,2.9527489)
        self.assertLess(rate,2.952749)
