"""Targeted research checks for SHARED_SINGLETON.md."""
from unittest import TestCase
from test_forest_prefix import count, excluded, reduce_state, representatives

parent = (49,3,70,140,264,528)


def remaining(n,p,budget):
    cap = 1 << (budget-1)
    total = count(8,n,p)
    assert total > cap
    for q in representatives(8,n,p,total-cap):
        m = n-q.bit_count()
        miss = tuple(x & ~q for x in p)
        z = count(8,m,miss)
        if z>cap:
            continue
        a,b = reduce_state(miss),reduce_state(p+(q,))
        if not any(excluded(8,m,a,budget-1,d) or excluded(8,n,b,budget-1,d)
                   for d in [2,4,6]):
            yield q,z,total-z
        count.cache_clear()
        excluded.cache_clear()


class Shared(TestCase):
    def test_singleton_miss(self):
        p = reduce_state(tuple(x & ~4 for x in parent))
        self.assertEqual(count(8,25,p),51613)
        self.assertEqual(list(remaining(25,p,16)),[(3584,24046,27567)])
        self.assertEqual(3584,7<<9)
        self.assertTrue(all(x<512 for x in p))
        self.assertEqual(list(remaining(22,p,15)),[])
        self.assertEqual(list(remaining(25,p+(3584,),15)),[])

    def test_pair_hit(self):
        p = reduce_state(parent+(1028,))
        self.assertEqual(count(8,26,p),47781)
        possible = list(remaining(26,p,16))
        self.assertEqual(len(possible),29)
        shared = sum(1<<i for i in range(11) if sum(x>>i&1 for x in p)>=2)
        self.assertEqual(shared,31)
        self.assertEqual([q for q,_,_ in possible if q&shared],[2])
        self.assertEqual([q for q,_,_ in possible if q<2048 and not q&shared],
                         [224,544,1216,576,384,640,256,512])
        self.assertEqual(sorted(q.bit_count() for q,_,_ in possible if not q&2047),
                         [3,4])
