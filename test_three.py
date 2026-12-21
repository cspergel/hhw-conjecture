"""Finite set checks of the third-query reduction in THREE.md."""
from itertools import combinations, product
from unittest import TestCase


def signatures(b, overlap):
    # Five outside labels suffice once the size cap has been applied.
    C = frozenset(range(3))
    D = frozenset(range(3-overlap, 3-overlap+b))
    universe = range(len(C|D)+5)

    def classify(Q):
        i,j = len(C&Q), len(D&Q)
        if b == 3:
            i,j = sorted((i,j),reverse=True)
        return i,j,len(Q)

    def pair_triple(Q):
        # A pair certifies two hits, a disjoint triple the third.
        for X,Y,Z in [(C,D,Q),(C,Q,D),(D,Q,C)]:
            for pair in combinations(X&Y,2):
                if len(Z.difference(pair))>=3:
                    return True
        return False

    shapes = set()
    for size in range(1,6):
        for query in combinations(universe,size):
            Q = frozenset(query)
            if C&D&Q or pair_triple(Q):
                continue
            if size<=2:
                if C&D or max(len(C-Q),len(D-Q))>=3:
                    continue
            assert max(len(Q&C),len(Q&D))<=1
            if not overlap and len(C-Q)==len(D-Q)==2 and size>3:
                Q = (Q&(C|D)) | {min(Q-C-D)}
            elif not overlap and sorted([len(C-Q),len(D-Q)])==[2,3] and size>4:
                Q = Q-{min(Q-C-D)}
            shapes.add(classify(Q))
    return shapes


class ThirdTests(TestCase):
    def test_menu(self):
        for b, overlap, expected in [
            (3,1,{(0,0):'345',(1,0):'345',(1,1):'345'}),
            (3,0,{(0,0):'345',(1,0):'34',(1,1):'23'}),
            (4,0,{(0,0):'345',(1,0):'345',(0,1):'345',(1,1):'34'})]:
            self.assertEqual(signatures(b,overlap),
                             {(i,j,int(s)) for (i,j),sizes in expected.items()
                              for s in sizes})

    def test_dense_triangle(self):
        for a,b,c in product(range(2),repeat=3):
            self.assertEqual(bool((a or b) and (a or c) and (b or c)),
                             a+b+c>=2)

    def test_miss_budgets(self):
        for d in range(3,100):
            k = d-1
            budget = 3*d-4
            self.assertEqual(1+(3*k-2), budget)
            self.assertEqual(2+3*(d-2), budget)
            # Positive triple in 3k items, test a member.
            self.assertEqual(1+max(3*(k-1),1+3*(k-1)-1),3*k-2)
