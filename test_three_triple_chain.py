"""Boundary checks for THREE_TRIPLE_CHAIN.md. Negative depth means miss."""
from unittest import TestCase
from test_forest_prefix import count,excluded,reduce_state
from test_four_triple_bound import coefficient

# n, number of representatives from distinct triples, fresh count,
# signed sufficient depth, size of the excluded child
bounds = [
    (17,0,2,-7,2484), (17,0,3,7,3024),
    (17,1,0,-3,2679), (17,1,1,10,2787),
    (17,2,0,7,3222), (17,-1,0,3,3591),
    (20,0,4,7,6696), (20,1,1,-7,4692), (20,1,2,7,6588),
    (20,2,0,7,6663), (20,-1,0,7,7533),
    (24,0,5,6,14445), (24,1,1,-8,11346), (24,1,2,10,13182),
    (24,2,0,6,14219), (24,-1,0,3,16275)]


class Chain(TestCase):
    def test_boundaries(self):
        p = (7,56,448)
        for n,x,f,d,size in bounds:
            with self.subTest(n=n,x=x,f=f):
                q = 3 if x<0 else sum(1<<(3*i) for i in range(x)) | (((1<<f)-1)<<9)
                m = n-q.bit_count()
                miss = tuple(a&~q for a in p)
                z = coefficient(6,m,[a.bit_count() for a in miss])
                expected = z if d<0 else coefficient(6,n,[3]*3)-z
                self.assertEqual(size,expected)
                child = (m,reduce_state(miss)) if d<0 else (n,reduce_state(p+(q,)))
                self.assertEqual(count(6,*child),size)
                self.assertTrue(excluded(6,*child,{17:12,20:13,24:14}[n],abs(d)))
            excluded.cache_clear()
            count.cache_clear()

    def test_coverage(self):
        for n in [17,20,24]:
            for x in [-1,0,1,2]:
                entries = [(f,d) for nn,y,f,d,_ in bounds if nn==n and y==x]
                for fresh in range(n-8):
                    if x==0 and fresh==0:
                        continue
                    inherited = (x==0 and ((n==20 and fresh<=3) or
                                             (n==24 and fresh<=4)))
                    self.assertTrue(inherited or any(
                        fresh>=f if d>0 else fresh<=f for f,d in entries))
