"""Rational cut and local checks for PROJECTED_RESERVE.md."""
from test_star_returns import Q, H, P, log, entropy
from unittest import TestCase
RATE=Q(1,5000)
TOP=Q(419,100)
MARGIN=Q(5,10**6)


def valid(lo,hi):
    q=1-lo
    f,g=1-q*q,1-q**3
    L=min(1+log(g**i-q**3*f**i)/(1+i) for i in (1,2,3))
    a=log(1/hi)
    z=log(1/(1-lo))
    for R,c in [(2,Q(53,100)),(TOP,Q(1,40))]:
        SHIFT=R*RATE+Q(1,10**8)
        base=Q(239,100)+Q(305,1000)*R
        for B in (0,1):
            D=1-SHIFT-c*B*(1+P)
            E=R+SHIFT-c*B*(2-P)
            result=D*a+E*z+c*((1-B)*L+B*(Q(28343,10000)+H))+SHIFT
            if result<=base+MARGIN:
                return False
    return True


def cover(lo,hi,depth=0):
    if valid(lo,hi):
        return 1
    if depth>=20:
        raise AssertionError((float(lo),float(hi)))
    mid=(lo+hi)/2
    return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)


from itertools import combinations
from math import comb


class ProjectedReserve(TestCase):
    def test_boundary(self):
        self.assertEqual(cover(Q(1,100),Q(2,5)),723)
        alpha = TOP*RATE+Q(1,10**8)
        self.assertGreater((1+TOP)*entropy((1-alpha)/(1+TOP))+alpha,
                           Q(239,100)+Q(305,1000)*TOP+MARGIN)
        self.assertGreater(1-alpha-Q(53,100)*(1+P),Q(26,100))
        self.assertLess(alpha,Q(1,1000))
        self.assertGreater(MARGIN-Q(1,10**8), Q(1,10**6))
        self.assertEqual(Q(239,100)+2*Q(305,1000),3)
        self.assertEqual(2*Q(239,100)-3,Q(178,100))
        self.assertEqual(1-Q(178,100)*Q(55,100),Q(21,1000))

    def test_changed_rows(self):
        from test_wide_timing import K
        mixed = (Q(1362,1000),Q(2191,1000),Q(2191,1000))
        self.assertLess((mixed[1]/Q(319,1000))**50,2**139)
        # Upper approximation of H(P) using lower logs of P and 1-P.
        upper = -P*log(P)-(1-P)*log(1-P)
        for row in (*K,mixed):
            prob = ((681,258,61) if row==mixed else (660,300,40))
            law = [Q(x,1000) for x in prob]
            self.assertEqual(sum(law),1)
            self.assertEqual(sum(i*x for i,x in enumerate(law)),P)
            self.assertGreater(sum(x*log(y/x) for x,y in zip(law,row)),
                               upper+Q(8343,10000))

    def test_shortened_clauses(self):
        # The chosen pair is 0,1. Last slot bit is represented by bit 1.
        for n in range(3,7):
            for rows in combinations(range(1,1<<n),2):
                shortened = [r&~3 for r in rows]
                for x in range(0,1<<n,4):
                    if not all(x&r for r in rows):
                        continue
                    self.assertTrue(all(x&r for r in shortened))
                    for slot in (0,2):
                        y = x|slot
                        for orientation in (1,2):
                            word = x|orientation if not slot else x|3
                            self.assertTrue(all(word&r for r in rows))
                            self.assertEqual(word.bit_count(),y.bit_count()+1)
                            self.assertEqual(n-word.bit_count(),n-1-y.bit_count())

    def test_uniform_pairs(self):
        p = Q(1,3)
        law = [(1-p)**2,p*(1-p),p*(1-p),p*p]
        self.assertEqual(sum(x*t for x,t in zip(law,[1,2,3,3])),Q(17,9))
        self.assertEqual((law[2]+law[3])/law[0],Q(3,4))
        for n in (6,12,30):
            k = n//3
            total = comb(n,k)
            self.assertEqual(sum(comb(n-2,k-i) for i in (0,1,1,2)),total)
