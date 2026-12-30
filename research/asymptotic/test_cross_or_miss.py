"""Checks for CROSS_OR_MISS.md. No external packages."""
from itertools import combinations
from math import comb
from unittest import TestCase

from test_ternary_runs import fits, layer
from test_vertical_forests import model
from test_saving_grid import tile


def exact(n,d,pools):
    words=[w for w in layer(n,d) if all(w&a for a in pools)]
    if not words:
        raise ValueError("empty family")
    for b in range((len(words)-1).bit_length(),n+1):
        if fits(words,n,b):
            return b
    raise AssertionError


def shape(k,g):
    t=model(k,k+g)
    def deficit(i,j):
        return t-2*i-model(k-i,k-i+g-j)
    return (all(deficit(i,0)==0 for i in range(5))
            and all(deficit(i,1)==0 for i in range(4))
            and all(deficit(i,2)==0 for i in range(2))
            and all(deficit(i,j)==1 for i in (2,3) for j in (2,3,4))
            and deficit(4,2)==1)


def count(n,d,blocks):
    return sum((-1)**r * comb(n-sum(S),d)
               for r in range(len(blocks)+1) for S in combinations(blocks,r))


class Checks(TestCase):
    def test_grid(self):
        marks=[(d,g) for d in range(5,521) for g in range(8,2*d+1)
               if tile(model,d,2*d-g)]
        self.assertEqual(len(marks),9)
        for d,g in marks:
            self.assertTrue(shape(d,g))
            for j in (0,2):
                for blocks in [(5,),(4,3),(3,3,3)]:
                    D=d-4+len(blocks)
                    N=D+g-j
                    self.assertLessEqual(count(N,D,blocks),
                                         1<<(model(d-4,N-len(blocks))+len(blocks)))
        self.assertEqual(marks[0],(300,600))

    def test_counts(self):
        for sizes in [(5,),(4,3),(3,3,3)]:
            n=sum(sizes)+1
            masks=[((1<<w)-1)<<sum(sizes[:i]) for i,w in enumerate(sizes)]
            for d in range(len(sizes),n):
                self.assertEqual(count(n,d,sizes),
                                 sum(all(w&a for a in masks) for w in layer(n,d)))

    def test_cross(self):
        # A={0,1,2}, B={3,4,5}, cross={0,3}. Delete 0,3.
        checks=0
        for n in (6,7):
            for d in range(3,n):
                pools=[7,56,9]
                def project(mask):
                    return sum(1<<j for j,i in enumerate([1,2,4,5,6][:n-2])
                               if mask>>i&1)
                for q in (0,2,18,64,66):
                    if q>=1<<n or (q==64 and d==3):
                        continue
                    lifted=exact(n,d,pools+([q] if q else []))
                    reduced=exact(n-2,d-2,[15]+([project(q)] if q else []))
                    self.assertGreaterEqual(lifted,2+reduced)
                    checks+=1
        print("cross contractions",checks)

    def test_common_root(self):
        # After the cross, fix either center. Enumerate both
        # children of each noncenter test on seven labels.
        n=7
        checks=0
        for d in range(3,6):
            for q in range(1,1<<n):
                if q&9:
                    continue
                for hit in (False,True):
                    words=[w for w in layer(n,d)
                           if all(w&a for a in [7,56,9]) and bool(w&q)==hit]
                    if not words:
                        continue
                    h=next(b for b in range(n+1) if fits(words,n,b))
                    for x,p in [(1,56),(8,7)]:
                        child=[w for w in layer(n,d-1)
                               if not w&x and w&p and bool(w&q)==hit]
                        if child:
                            self.assertEqual(set(child),{w^x for w in words if w&x})
                            self.assertTrue(fits(child,n,h))
                            checks+=1
        print("fixed-center children",checks)
