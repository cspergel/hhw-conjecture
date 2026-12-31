"""Finite checks for CAPACITY_EDGE.md. Reuse both existing split solvers."""
from functools import lru_cache
from unittest import TestCase
from test_two_base import can, start, direct
from test_or_frontier import prefix
from test_cross_min import K

@lru_cache(None)
def height(d,g,pools=()):
    # d is the total number of defectives including pool reservations.
    P=start(d+g-len(pools),pools)[1]
    return next(t for t in range(d+g) if can(d,P,t,t))

class Edge(TestCase):
    def test_plateaus(self):
        rows=[]
        for d,limit in [(2,31),(3,13),(4,10)]:
            prev=0
            for g in range(1,limit+1):
                t=height(d,g)
                if height(d,g+1)==t:continue
                w=g-prev
                prev=g
                if w<2:continue
                gap=t-height(d-1,g)
                rows.append((d,g,t,w,gap))
                self.assertEqual(height(d,g,(w,)),t-1)
                self.assertEqual(height(d,g+1,(w+1,)),t)
                self.assertLessEqual(gap,1+(w-1).bit_length())
                if w==2:self.assertEqual(gap,2)
        self.assertEqual(rows,[(2,5,5,2,2),(2,8,6,3,2),(2,13,7,5,3),
                               (2,20,8,7,3),(2,29,9,9,4),(3,7,8,2,2),
                               (3,10,9,3,2),(4,9,11,2,2)])

    def test_direct(self):
        for g,t in [(5,5),(8,6),(13,7),(20,8),(29,9)]:
            self.assertTrue(direct(2+g,(),t,t))
            self.assertFalse(direct(2+g,(),t-1,t-1))
            self.assertFalse(direct(3+g,(),t,t))
        for d,g,r,h in [(2,5,2,4),(2,6,3,5),(3,7,2,7),(3,8,3,8)]:
            self.assertIsNone(prefix(d-1,g,(r,),h))
            self.assertIsNotNone(prefix(d-1,g,(r,),h-1))

    def test_first_miss(self):
        checked=0
        for d in (2,3):
            for g in range(5,13):
                t=height(d,g)
                widths=tuple(g-max(x for x in range(g) if height(d,x)<=t-1-l)
                             for l in (1,2))
                if sum(widths)>d+g:continue
                self.assertGreaterEqual(height(d,g,widths),t-2)
                checked+=1
        self.assertGreater(checked,0)

    def test_model(self):
        # Artificial values, not realizable strategies.
        ends=drops=0
        for d in range(100,1101):
            for g in range(2*d+5,2*d+10):
                t=K(d,g,0)
                if K(d-1,g,0)==t-3:
                    drops+=1
                    self.assertEqual(K(d,g-1,0),t-1)
                    self.assertEqual(K(d,g+2,0),t)
                if K(d,g+1,0)==t:continue
                ends+=1
                self.assertEqual(K(d,g-2,0),t)
                self.assertEqual(K(d,g-3,0),t-1)
                self.assertEqual(K(d-1,g,0),t-2)
                self.assertEqual(K(d-1,g,1)+1,t-1)
                self.assertEqual(K(d-1,g+1,2)+1,t)
        self.assertGreater(min(ends,drops),0)
