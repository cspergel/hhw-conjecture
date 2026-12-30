"""Local swaps and temporal pair constraints. Run with python -B -m unittest."""
from itertools import combinations
from math import comb
from unittest import TestCase


def endpoints(n):
    return tuple((1<<i)|(1<<j) for i,j in combinations(range(n),2))


def blocked(edges,n):
    counts=[sum(bool(e & (1<<i)) for e in edges) for i in range(n)]
    ans=0
    for i,d in enumerate(counts):
        if d==1:
            v=1<<i
            ans |= next(e for e in edges if e&v)^v
    return ans


def grow(n,initial):
    seen={initial}
    todo=[initial]
    pairs=endpoints(n)
    while todo:
        edges=todo.pop()
        lock=blocked(edges,n)
        for e in pairs:
            if e in edges or e & lock:
                continue
            new=edges | {e}
            if new not in seen:
                seen.add(new)
                todo.append(new)
    return seen


class Center(TestCase):
    def test_swap(self):
        # Arbitrary extra clauses that avoid the leaf or include the center.
        # Use center 1 and leaf 2 as bit masks.
        for n in range(2,6):
            extras=[e for e in range(1,1<<n)
                    if (not e&2 or e&1) and e!=3]
            for w in range(1<<n):
                if not w&3:
                    continue
                image=w if w&1 else w^3
                self.assertTrue(image&1)
                self.assertEqual(w.bit_count(),image.bit_count())
                for e in extras:
                    if w&e:
                        self.assertTrue(image&e)

    def test_layer(self):
        for k in range(1,51):
            for weight in range(1,k+2):
                after=comb(k,weight-1)
                before=after+int(weight==k)
                self.assertGreaterEqual(after*(k+1),before*k)
                self.assertEqual(after*(k+1)==before*k,weight==k)

    def test_clean(self):
        for n,count in enumerate([1,1,2,4,10,26,76,232,764]):
            seen=grow(n,frozenset())
            self.assertEqual(len(seen),count)
            for edges in seen:
                self.assertTrue(all(not a&b for a,b in combinations(edges,2)))

    def test_seeded(self):
        n=6
        seed=frozenset([3,6,12])
        seen=grow(n,seed)
        self.assertGreater(len(seen),1)
        for edges in seen:
            for i in range(n):
                center=1<<i
                direct=[e for e in edges-seed if e & center and
                        all(not ((e^center)&f) for f in edges if f!=e)]
                self.assertLessEqual(len(direct),1)

    def test_transient(self):
        # Two leaf edges can survive if one leaf lost an old extra edge.
        edges=frozenset([6,12])
        self.assertFalse(blocked(edges,4)&3)
        edges=edges|{3}
        # Fix vertex 8 defective, satisfying edge 12.
        self.assertEqual({e for e in edges if not e&8},{3,6})
