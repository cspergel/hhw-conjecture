"""Checks for PREFIX_FILTER.md. The finite base trees are external inputs."""
from unittest import TestCase
from itertools import combinations


class PrefixFilter(TestCase):
    def test_budget(self):
        for d in range(10, 501):
            n = 3*d
            r = d//2
            m = r-1
            self.assertGreater(r, n/10)
            self.assertLessEqual(3*m, n-2*r)
            self.assertTrue(0 < d-m < n-2*r-m)
            self.assertEqual(r+m+n-2*r-1, n-2)
            for i in range(r):
                g = 2*d-2*i
                fallback = (2*(d-1)+g//2-2 if i < 2 else n-2*i-2)
                self.assertLessEqual(i+2+fallback, n-2)
                if i < 2:
                    self.assertGreaterEqual(g, 18)
            self.assertGreaterEqual(m*(m+1)*100, n*n)

    def test_longest_path(self):
        for d in (10,11,19,20,51,100):
            n = 3*d
            r = d//2
            m = r-1
            live = list(range(2*r, n))
            first = live[:3*m:3]
            tail = live[3*m:] + [x for x in live[:3*m] if x not in first]
            order = first + tail
            # One defective among the final two, the rest earlier.
            defective = set(order[:d-1]+[order[-1]])
            self.assertEqual(len(defective), d)
            for i in range(r):
                self.assertFalse(defective.intersection((2*i,2*i+1)))
            triples = [live[j:j+3] for j in range(0,3*m,3)]
            self.assertTrue(all(defective.intersection(e) for e in triples))
            # Every individual query can have its status reversed by
            # swapping with an unqueried label while preserving all hits.
            for i,x in enumerate(order[:-1]):
                y = triples[i][1] if i<m else next(
                    y for y in reversed(order[i+1:]) if (x in defective)!=(y in defective))
                alt = defective ^ {x,y}
                self.assertTrue(all(alt.intersection(e) for e in triples))
            self.assertEqual(r+len(triples)+len(order)-1,n-2)

    def test_ambiguity(self):
        # Exhaust every residual assignment for d=10 after the pair misses.
        live = (1<<20)-1
        triples = [7<<(3*i) for i in range(4)]
        seen = [[0,0] for _ in range(5)]
        for D in combinations(range(20),10):
            bits = sum(1<<x for x in D)
            for i in range(5):
                seen[i][0] |= bits
                seen[i][1] |= live^bits
                if i<4 and not bits&triples[i]:
                    break
        self.assertEqual(seen, [[live,live]]*5)

    def test_checkpoint(self):
        # Check both endpoint relaxations. x counts fixed witnesses,
        # h hidden reservations, c ordinary forks.
        for x in range(9):
            for h in range(9):
                for c in range(9):
                    D = x+h+c
                    for U in range(h+1):
                        for f in range(x+1):
                            self.assertGreaterEqual(2*D-2*U-c, 2*(f+h-U))
                            self.assertGreaterEqual(3*D-U, 2*D+f+h-U)
        for cliques in range(9):
            for blocks in range(9):
                h = cliques+2*blocks
                U = cliques+blocks
                for i in range(cliques+1):
                    for j in range(blocks+1):
                        self.assertLessEqual(i+2*j, i+j+h-U)
        for L in range(1,101):
            G,t = 40*L,2*L
            self.assertLessEqual(G+2*G+t, 166*L)
            self.assertLessEqual(2*(G+t)+2*G+t, 166*L)
