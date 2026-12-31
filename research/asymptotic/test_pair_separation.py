"""Finite checks for PAIR_SEPARATION.md."""
from fractions import Fraction as Q
from math import comb
from random import Random
from unittest import TestCase


class Separation(TestCase):
    def test_prices(self):
        for x,y,i,j,p,q in [
                (Q(98,100),Q(102,100),10050635,9950616,-1,10000),
                (Q(60,100),Q(210,100),11362194,8307019,2,125)]:
            u,v = Q(i,10**7),Q(j,10**7)
            self.assertGreater(u**4*x,1)
            self.assertGreater(v**4*y,1)
            self.assertLess(((u+v)/2)**q * Q(2)**p,1)
        self.assertLess(Q(98,100)**125 * 2**3,1)
        self.assertLess(Q(60,100)+Q(210,100)/8,1)
        self.assertLess((3*Q(60,100)+Q(210,100))/4,1)
        # exp(z) <= 1+z+z^2 for |z|<=1, 0<ln(2)<1.
        self.assertLess(Q(15,10000)*Q(51,100)**2,Q(1,100))
        self.assertLess(Q(5,10000)*Q(7,10)*Q(341,100)**2,Q(1,100))
        self.assertGreater(1+Q(7,10)+Q(7,10)**2/2+Q(7,10)**3/6,2)
        self.assertLess(Q(1,5)+Q(5,4*63),Q(22,100))
        self.assertGreater(Q(15,10000)*Q(25,100)-Q(1,10000),Q(25,100000))

        self.assertEqual(Q(15,10000)*Q(8,100)-Q(1,10000),Q(2,100000))
        self.assertLess(5+Q(3,1000)+Q(15,10000)*8000,18)

    def test_five_and_four(self):
        self.assertEqual([1-Q(comb(5-i,2)+4*comb(i,2),10) for i in range(6)],
                         [0,Q(4,10),Q(3,10),-Q(3,10),-Q(14,10),-3])
        for size in range(5,64):
            for i in range(size+1):
                self.assertLessEqual(1-Q(comb(size-i,2)+4*comb(i,2),comb(size,2)),
                                     Q(4,10))
        outcomes = set()
        for x in (1,2,4,8):
            yes = bool(x&3)
            outcomes.add((yes,bool(x&(1 if yes else 4))))
        self.assertEqual(len(outcomes),4)

    def test_exchangeable(self):
        for size in (64,65,72,128,257):
            for d in range(size+1):
                hit = 1-Q(comb(size-d,2),comb(size,2))
                double = Q(comb(d,2),comb(size,2))
                self.assertLess(hit-4*double,Q(22,100))

    def test_adaptive_orientation_and_terminal(self):
        # The orientation inequality and terminal bound need no class
        # size cutoff. Use adaptive partitions of small uniform layers.
        rng = Random(7341)
        covered = set()
        for n in (8,9,10):
            for d in range(2,n):
                for trial in range(4):
                    universe = (1<<n)-1
                    words = [x for x in range(1<<n) if x.bit_count()==d]
                    leaves = []
                    def run(family, used, pending, history, mass, a):
                        if len(family)==1:
                            w = family[0]
                            u = sum(w&p==p for p in pending)
                            leaves.append((len(history),u,a,mass))
                            return
                        def splits(q):
                            return any(w&q for w in family) and any(
                                not w&q for w in family)
                        op = 0
                        # Interleave new positive pairs with separations.
                        if len(pending)<3 or rng.randrange(2):
                            groups = {}
                            for i in range(n):
                                x = 1<<i
                                if not x&used:
                                    key = tuple(bool(x&t) for t in history)
                                    groups.setdefault(key,[]).append(x)
                            for group in groups.values():
                                if len(group)>=2 and splits(group[0]|group[1]):
                                    op = group[0]|group[1]
                                    break
                        q = op
                        if not q and len(pending)>=3:
                            q = sum(p&-p for p in pending)
                        while not splits(q):
                            q = rng.randrange(1,universe+1)
                        touched = [p for p in pending if (p&q).bit_count()==1]
                        k = len(touched)
                        covered.add(k)
                        for hit in (False,True):
                            child = [w for w in family if bool(w&q)==hit]
                            keep = [p for p in pending if p not in touched
                                    or (k>=3 and hit)]
                            if op and hit:
                                keep.append(op)
                            nxt = {}
                            for w in child:
                                factor = Q(1)
                                if k==1 and w&touched[0]!=touched[0]:
                                    factor = Q(98 if hit else 102,100)
                                if k>=2:
                                    factor = Q(60 if hit else 210,100)
                                nxt[w] = mass[w]*factor
                            run(child,used|op,keep,history+[q],nxt,a+(k>=2))
                    run(words,0,[],[],{w:Q(1) for w in words},0)
                    height = max(l for l,_,_,_ in leaves)
                    self.assertEqual(len(leaves),len(words))
                    self.assertLessEqual(sum(sum(m.values()) for _,_,_,m in leaves),
                                         len(words))
                    for length,u,a,_ in leaves:
                        self.assertGreaterEqual(height,length+2*u-a-1)
        self.assertTrue({0,1,2,3}<=covered)
