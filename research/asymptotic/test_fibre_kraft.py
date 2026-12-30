"""Exact finite models for FIBRE_KRAFT.md. No floating point entropy."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations
from math import prod
from unittest import TestCase
from test_batch_miss import bounds


def run(word, tree):
    path = ''
    while tree:
        pool, miss, hit = tree
        positive = bool(pool & word)
        path += str(int(positive))
        tree = hit if positive else miss
    return path


def certify(fibres, copies, tree, allowed):
    # Each retained word of class i is replicated copies[i] times.
    # Equal-mass atoms yield a rational mixture of uniform redraws.
    assert all(not b.startswith(a) for a in allowed for b in allowed if a != b)
    kraft = sum(F(1, 2**len(t)) for t in allowed)
    samples = []
    for words, mult in zip(fibres, copies, strict=True):
        f = len(words)
        keep = [t for x in words if (t := run(x,tree)) in allowed]
        assert len(keep) >= kraft*f and keep and mult > 0
        samples.extend([(t,F(f,len(keep))) for t in keep]*mult)
    probs = Counter(t for t,_ in samples)
    ratios = [fg*len(samples)/(2**len(t)*probs[t]) for t,fg in samples]
    assert sum(ratios) <= len(samples)
    assert prod(ratios) <= 1
    return prod(ratios)


X = [5,6,10,18,34,66,12,20]
Y = [5,9,17,33,65,6,12,20]
pair = (1,(2,None,None),None)
keep = {'1','01'}


class Fibre(TestCase):
    def test_fixed_count(self):
        # Two selector bits and seven inside bits. Each forbidden
        # triple is excluded by requiring a hit on its complement.
        words = {x|128 for x in X} | {y|256 for y in Y}
        layer = {sum(1<<i for i in c) for c in combinations(range(9),3)}
        pools = [511^w for w in layer-words]
        self.assertEqual({w for w in layer if all(w&p for p in pools)},words)
        self.assertEqual([[sum(run(w,pair)==t for w in f) for t in ('1','01','00')]
                          for f in [X,Y]],[[1,5,2],[5,1,2]])
        self.assertEqual(certify([X,Y],[1,3],pair,keep),1)
        self.assertLess(certify([X,Y],[1,1],pair,keep),1)

    def test_intervening(self):
        # The selector question after the first miss reveals the class.
        tree = (1,(128,(2,None,None),(2,None,None)),None)
        for a in range(1,8):
            for b in range(1,8):
                certify([X,[y|128 for y in Y]],[a,b],tree,{'1','001','011'})

    def test_all_small_mixtures(self):
        rows = []
        for f in range(1,9):
            for a in range(f+1):
                for b in range(f-a+1):
                    if 4*(a+b) >= 3*f:
                        rows.append([1]*a+[2]*b+[0]*(f-a-b))
        for i,x in enumerate(rows):
            for y in rows[:i+1]:
                certify([x,y],[1,2],pair,keep)

    def test_staggered_pairs(self):
        # t singleton probes, no guard, m pairs.
        for t,m in enumerate([2,6,9,11,14,16,19,22],1):
            def enough(k):
                return all(p >= (2**t-1)*q for _,p,q in bounds(t,0,k))
            self.assertTrue(enough(m))
            self.assertFalse(enough(m-1))

    def test_stars(self):
        # Ratio of the all-on and miss masses for two stars, one gate.
        star = [0,1,3,1]
        from math import comb
        for j in range(7):
            q=sum(star[i]*star[j-i] for i in range(4) if 0<=j-i<4)
            p=comb(6,j-1) if j else 0
            self.assertGreaterEqual(5*p,6*q)

    def test_weighted(self):
        # Tilt each word by 2^depth times the integer transcript weight.
        X2 = [5,6,10,18,34,12,20,24]
        Y2 = [3,5,9,17,33,65,6,12]
        slots={'1':6,'01':5}
        self.assertLess(sum(run(w,pair) in slots for w in X2),6)
        for copies in [(4,7),(2,1),(1,1)]:
            atoms=[]
            for words,m in zip((X2,Y2),copies,strict=True):
                allowed=[run(w,pair) for w in words if run(w,pair) in slots]
                weighted=[t for t in allowed for _ in range(slots[t]*2**len(t))]
                self.assertEqual(len(weighted),92)
                atoms.extend(weighted*m)
            counts=Counter(atoms)
            ratios=[F(len(atoms)*slots[t]*8,counts[t]*92) for t in atoms]
            self.assertEqual(sum(ratios),len(atoms)*F(22,23))
            self.assertLessEqual(prod(ratios),F(22,23)**len(atoms))
            if copies==(4,7):
                self.assertEqual(set(ratios),{F(22,23)})
        # Dual bound with outside probabilities 4/11,7/11.
        self.assertEqual(4*2*1+7*2*6,92)
        self.assertEqual(4*4*4+7*4*1,92)
