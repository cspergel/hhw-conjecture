"""Research tests for FOUR_TRIPLE_BOUND.md, using the bounded checker."""
from itertools import product
from math import comb
from unittest import TestCase
from test_six_widths import layout
from test_forest_prefix import reduce_state, count, excluded


def coefficient(k,n,sizes):
    p = [comb(n-sum(sizes),j) for j in range(k+1)]
    for x in sizes:
        p = [sum(comb(x,j)*p[i-j] for j in range(1,i+1)) for i in range(k+1)]
    return p[k]


def query(a,j):
    p = layout([3]*4,False)
    q = sum(1 << (3*i) for i in range(a)) | (((1<<j)-1)<<12)
    return ((24-a-j,reduce_state(tuple(x&~q for x in p))),
            (24,reduce_state(p+(q,))))


class FourTripleBound(TestCase):
    def check(self,k,n,p,b,d,size):
        self.assertEqual(count(k,n,p),size)
        self.assertTrue(excluded(k,n,p,b,d))
        count.cache_clear()
        excluded.cache_clear()

    def test_boundaries(self):
        self.assertEqual(coefficient(7,23,[3]*3),67509)
        self.assertGreater(67509,2**16)
        for a,j,side,d,size in [(0,2,0,5,89559),(0,3,1,7,93717),
                                (1,1,0,8,68463),(1,2,1,7,108576),
                                (2,0,1,5,106661)]:
            with self.subTest(a=a,j=j):
                n,p = query(a,j)[side]
                self.check(8,n,p,17,d,size)

    def test_count_audit(self):
        total = coefficient(8,24,[3]*4)
        self.assertEqual(total,158814)
        for a,j in product(range(5),range(13)):
            if not a+j:
                continue
            miss,hit = query(a,j)
            z = coefficient(8,24-a-j,[2]*a+[3]*(4-a))
            self.assertEqual((count(8,*miss),count(8,*hit)),(z,total-z))

    def test_fifth_miss(self):
        for widths,size in [([3,3,5],89819),([3,4,4],95384)]:
            self.assertEqual(coefficient(7,23,widths),size)
            self.check(7,23,layout(widths,False),17,8,size)

    def test_sixth(self):
        # k,n,linked widths,budget,depth,assignment count
        for k,n,w,b,d,size in [
                (7,25,[2,3,3,3],16,7,58294),
                (8,25,[2,3,3,3,3],17,4,114489),
                (8,25,[2,2,3,3,3],17,6,101826),
                (7,24,[2,3,4,3],16,8,56893)]:
            with self.subTest(w=w,n=n):
                self.check(k,n,layout(w,True),b,d,size)
        self.check(6,24,layout([3,3,4],False),15,6,27621)
    def test_singleton_projection(self):
        self.check(7,24,layout([2,3,3,3],True),16,9,47149)

    def test_exception_padding(self):
        p = layout([2,3,3,3,3],True)
        self.assertEqual(p,(3,14,112,896,7168))
        for extra,depth,size in [
                ([4,7],5,120533),([4,13],7,113266),([0,13],7,103788),
                ([4,0],5,113266),([13,14,15],7,113967)]:
            q = 12 | sum(1<<i for i in extra)
            self.check(8,26,reduce_state(p+(q,)),17,depth,size)
