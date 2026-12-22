"""Local checks for CHOICE.md. No search over testing strategies."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase
from test_plateau import count, disjoint
from test_masks import miss
from test_lineage import g
from test_restart import free

class Choice(TestCase):
    def test_fours(self):
        for k,h in [(2,1),(3,2),(4,2),(5,3),(6,3),(7,4),(8,4)]:
            self.assertGreater(count(3*k+5,k,list(disjoint([4]*h))),2**(3*k-h))
        for k in (7,8):
            sets=list(disjoint([4]*3))
            self.assertGreater(count(3*k+5,k,sets+[{0,4,12}]),2**(3*k-4))
            self.assertGreater(count(3*k+5,k,sets+[{0,1,12}]),2**(3*k-4))
        self.assertLess(count(32,9,list(disjoint([4]*4))),2**23)

    def test_all_fourth_misses(self):
        # The first three pools have pairwise intersections 0 or 1,
        # no triple point. Queries never remove a shared point here.
        for i,j,l in product(range(2),repeat=3):
            edges=[{0,1} if i else set(),{0,2} if j else set(),{1,2} if l else set()]
            pools=[{x for x,e in enumerate(edges) if t in e} for t in range(3)]
            for t,p in enumerate(pools):
                p.update(range(3+4*t,3+4*t+4-len(p)))
            for w in range(1,4):
                for q in combinations(sorted(set.union(*pools)-{0,1,2}|{15,16,17}),w):
                    live=[p-set(q) for p in pools]
                    if w==3 and sum(map(len,live))<=10:
                        continue  # excluded on hit
                    if any(len(p)==2 and p.isdisjoint(set.union(*(a for a in live if a!=p))) for p in live):
                        continue  # isolated pair
                    if any(len(live[c])==4 and live[a]&live[b] and w<=2
                           for a,b,c in [(0,1,2),(0,2,1),(1,2,0)]):
                        continue  # shared singleton
                    self.assertTrue(any(len(live[c])==4 and len(live[a]|live[b])>=6
                                        and min(len(live[a]),len(live[b]))>=3
                                        for a,b,c in [(0,1,2),(0,2,1),(1,2,0)]))

    def test_two_covers(self):
        for r in range(1,6):
            for common in range(r):
                A=set(range(r))
                B=set(range(r-common,2*r-common))
                for w in range(r,len(A|B)):
                    possible=[s for s in combinations(A|B,w) if A<=set(s) or B<=set(s)]
                    self.assertGreaterEqual(len(possible),2)

    def test_delayed(self):
        t=F(1097,1000)
        low=F(639,1000)
        self.assertGreater(F(467,1000)/miss(2),low)
        self.assertGreater(F(468,1000)/miss(8),t*low)
        v=F(373,639)
        self.assertLess(free-F(437,1000),v*low)
        self.assertLess(F(79,639),F(124,1000))
        wedge=F(563,1000)*t+F(437,1000)*v
        self.assertLess(F(533,1000)*t+F(467,1000)*wedge,F(993,1000))
        self.assertLess(F(470,1000)+F(530,1000)*2*v,F(993,1000)*t)
        self.assertGreater(F(7,1000)*F(2342,10**7)/g/t,F(370,10**6))
