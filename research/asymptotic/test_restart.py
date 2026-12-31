"""Checks for LINK_SPLICE, RESTART and RATE_BOUNDS."""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import log2
from unittest import TestCase
from test_descent import MOVES


def words(n, weight, pools):
    return {frozenset(x) for x in combinations(range(n), weight)
            if all(set(x) & p for p in pools)}


class Checks(TestCase):
    def test_splice_offsets(self):
        for b in range(500):
            T = b+3
            H = -2*(T-1)-b  # relative to t

            def lb(i, z):
                self.assertTrue(0 <= z <= 2*i)
                return -3*i+(2*i-z)//3+1

            self.assertEqual(lb(T-1, 2*b), H)
            self.assertEqual(lb(T-1, 2*b+4), H-1)
            self.assertEqual(lb(T, 2*b), H-2)
            for q in (2, 3):
                budget = H-2+q
                self.assertEqual(H-(3-q), budget-1)  # hit
                self.assertEqual(H-2+(q-1), budget-1)  # miss

    def test_splice_families(self):
        # Compare actual surviving sets on both sides of the opening.
        P, S, link = {0, 1, 2}, {3, 4, 5}, {0, 3}
        for overlap, k in product((False, True), range(1, 5)):
            Q = {1, 6, 7} if overlap else {6, 7, 8}
            pools = [(P | Q)-{1}, S] if overlap else [P, S, Q]
            # Use a nonconsecutive label set in the overlap case.
            n = 11
            old = words(n, k+3, [P, S, Q, link])
            new = words(n, k+len(pools), pools)
            if overlap:
                new = {w for w in new if 1 not in w}
            hit = {w for w in new if w & link}
            miss = new-hit
            self.assertTrue(hit and miss)
            if not overlap:
                self.assertEqual(hit, old)
            else:
                # Star lift: w plus the shared label, or w plus a
                # fresh member of the opposite remainder when needed.
                for w in hit:
                    self.assertIn(w | {1}, old)
                    if w & (P-{1}) and w & (Q-{1}):
                        for v in set(range(n))-w-{1}:
                            self.assertIn(w | {v}, old)
                    for remainder in (P-{1}, Q-{1}):
                        if w.isdisjoint(remainder):
                            for v in remainder:
                                self.assertIn(w | {v}, old)
            shrunk = [p-link for p in pools]
            self.assertEqual(sorted(map(len, shrunk)), [2]*(len(pools)-1)+[3])
            # Simulate one test per known positive pair.
            remaining = miss
            for p in shrunk:
                if len(p) != 2:
                    continue
                a, b = sorted(p)
                reduced = set()
                for w in remaining:
                    v = a if a in w else b
                    self.assertIn(v, w)
                    reduced.add(w-{v})
                remaining = reduced
            triple = next(p for p in shrunk if len(p) == 3)
            self.assertTrue(all(len(w) == k+1 and w & triple for w in remaining))

    def test_restart(self):
        # Units of 1/2000. Drop the favorable e terms.
        self.assertGreater(3125**1000, 256**1000 * 2**3601)
        for i, z, c in MOVES:
            self.assertLessEqual(4798*i+601*z-2000*c, -197)
            self.assertLessEqual(3*i-c-(2*i-z)//3, 0)
        self.assertLess(788-798, 0)
        for first, terminal in product((True, False), repeat=2):
            max_v = 2+int(first)+3*int(terminal)
            loss = 1+int(terminal)
            for v in range(-1, max_v+1):
                delta = 798*v-2000*loss
                self.assertLessEqual(delta, 788 if first else -10)
                for r in range(3, 32):
                    self.assertGreaterEqual(r+2*v, 0)
                    self.assertLessEqual(v-loss+r//3-(r+2*v)//3, 0)
        self.assertEqual(788//10, 78)

    def test_rates(self):
        for i, z, c in MOVES:
            self.assertLessEqual(7*i+z, 3*c)
            self.assertLessEqual(25*i+3*z, 10*c)
        for N in range(3, 101):
            a = Fr(1, N-1)
            A, B = 2+a, (1-a)/2
            self.assertEqual(A+2*B, 3)
            self.assertEqual(a*(N-1), 1)
            self.assertEqual(a*(2*N-2), 2)
            R = 2**float(A)-1
            entropy = (1+R)*log2(1+R)-R*log2(R)
            threshold = 1-float(a)+2*log2(1-2**(-float(A)))
            self.assertAlmostEqual(entropy, float(A)+(float(B)-threshold/2)*R)
            if N == 5:
                self.assertTrue(.069 < threshold < .0691)
