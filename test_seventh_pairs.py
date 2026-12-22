"""Research tests for SEVENTH_PAIRS.md."""
from itertools import combinations, permutations, product
from unittest import TestCase
from test_sixth import shape, choose, replay
from test_forest_prefix import count, excluded
from test_pair_six import cases


def graphs(n,r):
    # First r vertices are pairs. Permute the two color classes independently.
    edges = list(combinations(range(n),2))
    perms = [l+h for l,h in product(permutations(range(r)),permutations(range(r,n)))]
    for length in range(1,len(edges)+1):
        for e in combinations(edges,length):
            if any(sum(i in edge for edge in e)>2 for i in range(r)):
                continue
            if any(tuple(sorted(tuple(sorted((p[a],p[b]))) for a,b in e))<e
                   for p in perms):
                continue
            yield e


class SeventhPairs(TestCase):
    def test_small_tables(self):
        for n,r,expected in [(4,2,21),(5,1,58)]:
            reps = list(graphs(n,r))
            self.assertEqual(len(reps),expected)
            for e in reps:
                if n==4 and e==((2,3),):
                    continue  # both pairs isolated
                p = shape(n,e,range(r))
                if count(7,25,p)>2**(20-n):
                    continue
                depth = 10 if (n,e) in [(4,((0,2),)),(5,((1,2),))] else 7
                with self.subTest(n=n,e=e):
                    self.assertTrue(excluded(7,25,p,20-n,depth))
                count.cache_clear()
                excluded.cache_clear()

    def test_three_pairs(self):
        witnesses = [(tuple(pairs),edge) for edges,pairs in cases if len(pairs)==2
                     for edge in edges if set(edge).isdisjoint(pairs)]
        self.assertEqual(witnesses,[((1,4),(2,3))])
        path = [(0,1),(1,2),(2,3),(3,4)]
        for touched in [[],[2],[3]]:
            pools = shape(5,path,[1,4]+touched)
            self.assertTrue(excluded(8,24,pools,17,7))
            count.cache_clear()
            excluded.cache_clear()

    def test_widths(self):
        from test_six_widths import layout
        for widths in [[3,3,3,5],[3,3,4,4]]:
            self.assertTrue(excluded(6,24,layout(widths,False),14,8))
            count.cache_clear()
            excluded.cache_clear()

    def test_projection_ceiling(self):
        # Reuse the verified positive branch of the one-triple strategy.
        query = choose(5,23,(7,),15)
        self.assertEqual((query.bit_count(),(query&7).bit_count()),(2,1))
        paths = []
        for bits in combinations(range(23),5):
            if bits[0]>=3 or not any(query>>i & 1 for i in bits):
                continue
            path = replay(set(bits))
            self.assertEqual(path[0],'1')
            paths.append(path[1:])
        paths.sort()
        self.assertEqual(len(paths),9424)
        self.assertEqual(max(map(len,paths)),14)
        self.assertFalse(any(b.startswith(a) for a,b in zip(paths,paths[1:])))
