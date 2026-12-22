"""Research checks for SIXTH_PATH.md. Enumerate supports independently."""

from math import comb
from unittest import TestCase
from test_forest_prefix import excluded, reduce_state, count

path = (17,3,38,76,136)
P,Q = 272,1792


def supports(p):
    width = max(x.bit_length() for x in p)
    return width,[s for s in range(1<<width) if s.bit_count()<=8 and all(s&x for x in p)]


def boundaries(p,budget,depth):
    # Each occupied item gets its own bit, even for twins. Only the
    # completely unused positions are grouped. Sum over defective supports.
    w,possible = supports(p)
    free = 24-w
    total = sum(comb(free,8-s.bit_count()) for s in possible)
    cap = 1<<(budget-1)
    assert total>cap
    for occupied in range(1<<w):
        hist = [0]*9
        for s in possible:
            if not s&occupied:
                hist[8-s.bit_count()] += 1
        for j in range(free+1):
            z = sum(a*comb(free-j,k) for k,a in enumerate(hist))
            if z<total-cap:
                break
            if z>cap:
                continue
            q = occupied | (((1<<j)-1)<<w)
            miss = reduce_state(tuple(x&~q for x in p))
            hit = reduce_state(p+(q,))
            m = 24-q.bit_count()
            assert count(8,m,miss)==z and count(8,24,hit)==total-z
            if not any(excluded(8,m,miss,budget-1,d) or excluded(8,24,hit,budget-1,d)
                       for d in (2,4,depth)):
                yield q,z,total-z
            count.cache_clear()
            excluded.cache_clear()


class SixthPath(TestCase):
    def test_path(self):
        self.assertEqual(count(8,24,path),89369)
        self.assertEqual(sorted(boundaries(path,17,6)),[(P,38137,51232),(Q,36232,53137)])

    def test_hits(self):
        for q in (P,Q):
            with self.subTest(q=q):
                self.assertEqual(list(boundaries(path+(q,),16,6)),[])

    def test_origin(self):
        # Vertex order 0 to 4. Delete the sixth pair, one private and one fresh.
        p = (49,3,70,140,264)
        self.assertEqual(tuple(sum(1<<j for j,i in enumerate([0,1,2,3,5,6,7,8])
                                   if x>>i&1) for x in p),path)
        self.assertEqual([x&528 for x in p],[16,0,0,0,0])
