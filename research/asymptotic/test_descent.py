"""Finite checks for DESCENT.md. These do not prove the cutoff."""
from functools import lru_cache
from fractions import Fraction
from unittest import TestCase
from test_affine import height
from test_excess_induction import graph, canon, choices, remove

MOVES = [(0, 3, 1), (1, 1, 3), (2, 0, 5), (1, 5, 4), (2, 2, 6)]


class Descent(TestCase):
    def test_five_triples(self):
        from itertools import product
        from math import prod
        self.assertFalse(any(115 <= prod(x) <= 128
                             for x in product(range(4), repeat=5)))

    def test_rows(self):
        for i, z, c in MOVES:
            self.assertLessEqual(24*i+3*z-10*c, -1)
            for r in range(3, 101):
                self.assertGreaterEqual(r+2*i-z, 0)
                self.assertLessEqual(3*i-c+r//3-(r+2*i-z)//3, 0)
        for u in range(1, 7):
            self.assertEqual(u-(2*u)//3-1, int(u >= 4))
        for u in range(1, 5):
            for a in range(8):
                if u-(2*u+a)//3-1 > 0:
                    self.assertEqual((u, a), (4, 0))

    def test_small(self):
        # Smaller than the sufficient cutoffs, with room for the restrictions.
        for k, g in [(3, 6), (3, 7), (4, 6)]:
            h = height(k, g)
            if any(height(k-i, g-z) <= h-c for i, z, c in MOVES):
                continue
            self.assertTrue(any(height(k-2, G, sizes) == height(k-2, G)+len(sizes)
                                for G in (g, g-2) for sizes in [(5,), (4, 3)]
                                if sum(sizes) <= k-2+G+len(sizes)))

    def test_wall(self):
        for n in range(3, 80):
            for R in [Fraction(201, 100), 3, 4, 20]:
                e = Fraction(1, 200)
                eta = min(e, Fraction(1, 2*(n-1)))
                a = Fraction(1, n-1)-eta
                A, B = 2+a, (1-a)/2-e
                self.assertLess(A+B*R, 2+R*Fraction(1, 2)-(R*Fraction(1, 2)-1)/(n-1))
                self.assertLess(a*(2*n-2), 2)
                self.assertEqual(A+2*B, 3-2*e)

    def test_forests(self):
        for target in (4, 5, 6):
            stats = set()

            @lru_cache(None)
            def visit(s, b, T):
                w, A, comps = graph(s)
                E = sum(w.values())
                J = len(w)-len(comps)
                self.assertTrue(T-b <= E <= target and len(w) <= T)
                self.assertTrue(all(len(A[v]) <= 2+w[v] for v in w))
                self.assertTrue(all(w[v] or len(A[v]) == 2 for v in w))
                if b and T == b:
                    return
                self.assertTrue(not T or b < T)
                large = sum(bool(u) for u in w.values())
                self.assertTrue(all(any(w[v] for v in c) for c in comps))
                # Orient each tree from a large vertex and pin each zero.
                kept = []
                for c in comps:
                    root = next(v for v in c if w[v])
                    pending = [(root, None)]
                    while pending:
                        v, p = pending.pop()
                        if p is not None and w[v]:
                            kept.append((v, p))
                            if not w[p]:
                                stats.add('dangling')
                        pending.extend((u, v) for u in A[v] if u != p)
                self.assertEqual(len(kept), large-len(comps))
                self.assertEqual(len(kept), J-(len(w)-large))
                if E == target:
                    self.assertLessEqual(len(kept), target-2)
                    stats.add(len(kept))
                    return

                def copy():
                    return w.copy(), {v: a.copy() for v, a in A.items()}

                for p in range(4):
                    for selected in choices(w, A, comps, p):
                        x, Y = copy()
                        n = len(w)
                        x[n] = 1+sum(w[v] for v in selected)
                        Y[n] = set()
                        for v in selected:
                            self.assertTrue(w[v])
                            for j in Y[v]:
                                Y[n].add(j)
                                Y[j].add(n)
                            remove(x, Y, v)
                        visit(canon(x, Y), b, T+1)
                for i, j in choices(w, A, comps, 2):
                    x, Y = copy()
                    Y[i].add(j)
                    Y[j].add(i)
                    visit(canon(x, Y), b, T)
                if b >= 3 or not T:
                    return
                visit(s, b+1, T)
                for (v,) in choices(w, A, comps, 1):
                    x, Y = copy()
                    x[v] -= 1
                    while True:
                        leaf = next((u for u in x if not x[u] and len(Y[u]) < 2), None)
                        if leaf is None:
                            break
                        remove(x, Y, leaf)
                    visit(canon(x, Y), b+1, T)

            visit((), 0, 0)
            self.assertTrue(set(range(target-1)) <= stats)
            self.assertIn('dangling', stats)
            print('target', target, 'states', visit.cache_info().misses)
