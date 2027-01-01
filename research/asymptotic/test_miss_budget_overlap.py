"""Finite checks for OVERLAP_BUDGET.md."""
import unittest
from math import comb
from fractions import Fraction as Q
from itertools import product

A = (8,18,15,6,1)


def mul(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return tuple(c)


def add(a,b):
    n = max(len(a),len(b))
    return tuple(x+y for x,y in zip(a+(0,)*(n-len(a)), b+(0,)*(n-len(b))))


def model(j):
    p = mul(A,A)
    if j == -1:
        return p
    gain = (1,2,1)
    for _ in range(j):
        gain = mul(gain,(2,1))
    return add((0,)+p, gain)


def profile(q,i):
    hits = {w for w in range(64) if all(w & a for a in q)}
    piv = {w for w in range(64) if w not in hits and (w | (1<<i)) in hits}
    def poly(words,n):
        return tuple(sum(w.bit_count()==k for w in words) for k in range(n+1))
    return bool((q[1]|q[2]) & (1<<i)), poly(hits,6), poly(piv,5)


def joint(left,right):
    a,p,d = left
    b,q,e = right
    return add(mul(p,q), (0,)+mul(d,e))


def tilt(j,r,b):
    # Per pair, factoring out x^4 leaves an x^-1 for shared labels.
    coeff = model(j)
    shift = int(j>=0)
    def value(x):
        return sum(c*x**i for i,c in enumerate(coeff))
    def sign(x):
        mean = sum(i*c*x**i for i,c in enumerate(coeff))/value(x)
        return r*(mean-shift)/2 + (3-b)*x/(1+x)-1

    lo, hi = Q(1,8), Q(2)
    assert sign(lo)<-Q(1,10)<0<sign(hi)
    for _ in range(23):
        mid = (lo+hi)/2
        if sign(mid)<0:
            lo = mid
        else:
            hi = mid
    power = 2*r.denominator
    ratio = ((value(lo)/(64*hi**shift))**r.numerator *
             (1+lo)**((3-b)*power) / (hi**power * 2**((6-b)*power//2)))
    return ratio > 1+Q(power,5000)


class Overlap(unittest.TestCase):
    def test_sharp(self):
        triples = [w for w in range(64) if w.bit_count()==3]
        profiles = {profile((15,b,c),i) for b,c,i in product(triples,triples,range(6))
                    if (15|b|c) & (1<<i)}
        for l,r in product(profiles,repeat=2):
            expected = (0,0,0)+model(l[0]+r[0])
            self.assertTrue(all(x>=y for x,y in zip(joint(l,r),expected)))
        example = [profile((15,56,38),i) for i in (0,4)]
        for l,r in product(example,repeat=2):
            self.assertEqual(joint(l,r), (0,0,0)+model(l[0]+r[0]))

    def test_rates(self):
        for j,x,y in [(-1,190,590),(0,188,590),(1,186,590),(2,181,589)]:
            c = model(j)
            self.assertTrue(all(c[i]**2 >= c[i-1]*c[i+1] for i in range(1,len(c)-1)))
            self.assertTrue(tilt(j,Q(x,1000),0))
            self.assertTrue(tilt(j,Q(y,1000),0))
            self.assertTrue(tilt(j,Q(y,1000),3))

    def test_dummy_projection(self):
        for m in range(1,60):
            for n in range(3*m,6*m+1):
                self.assertGreaterEqual((8**m)*comb(n,2*m),2**(n-3*m)*comb(6*m,2*m))


if __name__ == '__main__':
    unittest.main()
