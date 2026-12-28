"""Exact local checks for DELAYED_PAIR.md and the split-pool calculation."""
from fractions import Fraction as F
from itertools import product, combinations
from unittest import TestCase
from test_padding_odds import base,log,u,v,w


class Split(TestCase):
    def test_split(self):
        # Masks x,b,c,P,Q. Miss at step j indexes the leaf weights.
        for mask,weights,bounds in [
                (16,(1,23,8),(0,None)),
                (18,(1,46,17),(F(23,1000),None)),
                (22,(45,1,18),(0,F(8,100)))]:
            for t in (F(72,100),F(87,100)):
                for d in (bounds[0],bounds[1] or 1-t):
                    ans=base
                    for pad,mass in [(0,t),(8,d),(24,1-t-d)]:
                        for k,prob in enumerate([u,v,w],1):
                            terms=[]
                            for i in range(1,8):
                                if i.bit_count()!=k:
                                    continue
                                if not (i|pad)&9:
                                    z=2*weights[0]*(2 if k==2 else 1)
                                else:
                                    z=4*weights[2 if (i|pad)&mask else 1]
                                terms.append(F(z,sum(weights)))
                            ans+=mass*prob*log(sum(terms)/len(terms))
                    self.assertGreater(ans,F(1,1000),(mask,t,d,ans))


def mul(A,B):
    # rational coordinates in Q[sqrt(5)]
    a,b=A
    c,d=B
    return a*c+5*b*d,a*d+b*c


def scale(n,A):
    return tuple(n*x for x in A)


class Delayed(TestCase):
    def test_normalization(self):
        p=(F(3,4),F(-1,4))
        q=(F(1,4),F(1,4))
        single=scale(2,mul(p,mul(q,q)))
        double=scale(2,mul(mul(p,p),q))
        triple=scale(2,mul(mul(p,p),p))
        self.assertEqual(single,(F(1,4),0))
        masses=[single]*3+[double]*2+[scale(2,double),triple]
        self.assertEqual(tuple(map(sum,zip(*masses))),(1,0))
        mean=[scale(k,m) for k,m in zip([1,1,1,2,2,2,3],masses)]
        self.assertEqual(tuple(map(sum,zip(*mean))),(F(7,2),-1))

    def test_cube(self):
        for n in range(1,7):
            # One row per simultaneous triple, bit 0 is the good pivot.
            old=sum(6<<(3*j) for j in range(n))
            pivots=sum(1<<(3*j) for j in range(n))
            assignments=set()
            for choices in product((6,5,3),repeat=n):
                new=sum(m<<(3*j) for j,m in enumerate(choices))
                self.assertEqual(new.bit_count(),old.bit_count())
                self.assertEqual(bool(new&pivots),new!=old)
                assignments.add(new)
            self.assertEqual(len(assignments),3**n)

    def test_separation(self):
        # Pivot x=1 (mask), b=2,c=4. Old positions have masks 8 and 16.
        # A history consistent with x good, b,c defective.
        for outside in (0,8,16,24):
            before=outside|6
            clauses=[i for i in range(1,32) if before&i]
            for pos in combinations(clauses,3):
                for member in (2,4):
                    after=before^member^1
                    blocked=any(not after&m for m in pos)
                    witness=any(before&m==member and not m&1 for m in pos)
                    self.assertEqual(blocked,witness)
                if all(m&6 in (0,6) for m in pos):
                    self.assertTrue(all((outside|5)&m and (outside|3)&m for m in pos))
