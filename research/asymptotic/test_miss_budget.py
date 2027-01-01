"""Small exhaustive minimax and projection checks for MISS_BUDGET.md."""
from functools import lru_cache
from itertools import combinations
from math import comb
import unittest


def cap(s, z):
    return sum(comb(s+z, i) for i in range(s+1))


def probes(n, words):
    return {sum(1 << i for i,w in enumerate(words) if w & q)
            for q in range(1,1 << n)}


def costs(n, words, budgets):
    queries = probes(n, words)

    @lru_cache(None)
    def best(state,z):
        if z < 0:
            return -1000
        if state.bit_count() == 1:
            return 0
        ans = 1000
        for yes in {state & q for q in queries} - {state,0}:
            ans = min(ans, 1 + max(best(yes,z),best(state ^ yes,z-1)))
        return ans

    return [best((1 << len(words))-1,z) for z in budgets]


def edges(n):
    return [(1 << a) | (1 << b) for a,b in combinations(range(n),2)]


class MissBudget(unittest.TestCase):
    def test_layers(self):
        for n in range(2,7):
            for d in range(1,n):
                words = [w for w in range(1<<n) if w.bit_count()==d]
                budgets = range(min(d,n-d-1)+1)
                self.assertEqual(costs(n, words, budgets),
                                 [d+z for z in budgets], (d,n))

    def test_projection(self):
        for z in range(20):
            for s in range(10):
                self.assertEqual(cap(s,0), 2**s)
                self.assertEqual(cap(s,1), 2**(s+1)-1)
                self.assertEqual(cap(0,z), 1)
                if s:
                    self.assertGreaterEqual(cap(s,z),2*cap(s-1,z))
                    if z:
                        self.assertEqual(cap(s,z),cap(s-1,z)+cap(s,z-1))

    def test_cycle(self):
        # Bit order a,b,c,d,e,f.
        qs = [15,49,38]
        words = [w for w in edges(6) if all(w & q for q in qs)]
        self.assertEqual(words, [3,5,33,18,34,20,36,40])
        self.assertFalse(any(all((1<<i) & q for q in qs) for i in range(6)))
        self.assertEqual(costs(6,words,[8]),[3])
        self.assertGreater(7**7, 2**8*5**5)
        # By symmetry fix the first pool and enumerate all other triples.
        triples = [w for w in range(64) if w.bit_count()==3]
        for x in triples:
            for y in triples:
                counts = [sum(all(w & q for q in (15,x,y))
                              for w in range(64) if w.bit_count()==size)
                          for size in range(2,7)]
                self.assertTrue(all(a>=b for a,b in zip(counts,[8,18,15,6,1])))
        for m in range(1,25):
            self.assertLess(cap(3*m-1,1),8**m)
            self.assertGreaterEqual(cap(3*m,1),8**m)
