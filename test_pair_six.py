"""Research tests for PAIR_SIX.md. Forest vertices are numbered 0 through 4."""
from itertools import combinations, permutations
from unittest import TestCase
from test_sixth import shape
from test_forest_prefix import count, excluded, reduce_state

path = [(0,1),(1,2)]
extensions = [[],[(2,3)],[(3,4)],[(2,3),(3,4)],[(2,3),(2,4)],[(2,3),(0,4)]]
cases = [(path+e,[1]) for e in extensions]
cases += [(path+extensions[i],[1,j]) for i,j in [(2,4),(3,4),(3,3)]]
cases += [([(0,1),(2,3)],[1]), ([(0,1),(2,3),(3,4)],[1])]


def signature(edges, pairs):
    return min((tuple(sorted(perm[v] for v in pairs)),
                tuple(sorted(tuple(sorted((perm[i],perm[j]))) for i,j in edges)))
               for perm in permutations(range(5)))


def forest(edges):
    components = [{i} for i in range(5)]
    for a,b in edges:
        x,y = [next(c for c in components if j in c) for j in (a,b)]
        if x==y:
            return False
        components.remove(y)
        x.update(y)
    return True


def patterns():
    # Use all time-labelled forests, even allowing the old pair at any early slot.
    for size in range(5):
        for edges in combinations(list(combinations(range(5),2)),size):
            if not forest(edges):
                continue
            old = [e for e in edges if 4 not in e]
            touched = {i for i,j in edges if j==4}
            for first in [None,0,1,2,3]:
                if first is not None and sum(first in e for e in old)!=2:
                    continue
                for fifth in [False,True]:
                    pairs = [i for i in (first,4 if fifth else None) if i is not None]
                    if not pairs or any(sum(i in e for e in edges)>2 for i in pairs):
                        continue
                    # A fifth miss cannot leave two intact nonpair pools after
                    # fixing an old edge. Include every previously shortened pool.
                    if fifth and any(touched.union(pairs[:-1]) <= set(e) for e in old):
                        continue
                    if len(edges) <= 1:
                        continue
                    yield signature(edges,pairs)


class PairSix(TestCase):
    def test_coverage(self):
        expected = {signature(e,p) for e,p in cases}
        self.assertEqual(len(expected),11)
        self.assertEqual(set(patterns()),expected)

    def test_lower_bounds(self):
        for edges,pairs in cases:
            pools = shape(5,edges,pairs)
            for i in range(-1,5):
                with self.subTest(edges=edges,pairs=pairs,position=i):
                    degree = sum(i in e for e in edges)
                    if i>=0 and i not in pairs:
                        other = reduce_state(tuple(x for j,x in enumerate(pools) if i!=j))
                        self.assertTrue(excluded(7,25,other,16,7))
                    if i in pairs and degree==2:
                        continue
                    miss = list(shape(5,edges,pairs+[i]))
                    if i in pairs:
                        # Shared bits precede private ones. The remaining bit is shared.
                        self.assertEqual(degree,1)
                        miss[i] &= -miss[i]
                    self.assertTrue(excluded(8,25,reduce_state(tuple(miss)),17,7))
                count.cache_clear()
                excluded.cache_clear()
