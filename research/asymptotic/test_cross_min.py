"""Finite checks for the crossing and prefix drafts."""
from itertools import combinations, product
from math import comb, prod
from unittest import TestCase
from test_affine import tails
from test_ternary_runs import layer


def K(k, g, E):
    raw = 6997*k+1000*g
    return min((raw+2999)//3000+1, (raw+997*E+2999)//3000)


class Cross(TestCase):
    def test_model(self):
        self.assertLess(10000**25, 2062**25*2**57)
        self.assertLess(10000**3, 7938**3*2)
        for k in (997, 9997, 999997):
            g = 2*k+6
            h = K(k, g, 0)
            self.assertEqual(K(k, g, 3), h)
            self.assertEqual(10000*h-23990*k-3001*g-3990*3, -2*(k+3))
        for k in range(900, 1001):
            for g in range(2*k-9, 2*k+91):
                f = K(k, g, 0)
                for E in range(8):
                    t = K(k, g, E)
                    self.assertIn(t-f, [0, 1])
                    if E >= 4:
                        self.assertEqual(t, f+1)
                    else:
                        self.assertGreaterEqual(
                            30000*t-71970*k-9003*g-11970*E,
                            997*(g-2*k-2*E)-6*(k+E))
                    self.assertEqual(1+K(k, g-3, E), t)
                    self.assertLessEqual(2+K(k-1, g, E+1), t)
                    for j in (1, 2):
                        self.assertLessEqual(K(k, g+j, E+1), t+1)

    def test_linear_prefix(self):
        L = 999997
        for t in range(L//10000+1):
            for i in range(t+1):
                k, g = L-i, 2*L+6-3*(t-i)
                q = i+1
                h = K(k, g, 3+i)+q
                self.assertGreaterEqual(k+g+q-(5+3*i), 3)
                self.assertLessEqual(h+t, K(L, 2*L+6, 3)+1)
                self.assertLessEqual(h, k+g+q-1)
                self.assertGreaterEqual(75*h, 171*(k+q)+25*g)

    def test_offsets(self):
        a, A = 3990, 23990
        for B in (2996, 3001, 3004):
            self.assertLess(3*a+3*B-20000, 10000-3*B)
            self.assertLess(3*a+2*B-10000, 2*a)
            self.assertLess(3*a+4*B-20000, a)
            self.assertLess(3*a+6*B-30000, 0)
            self.assertLess(3*a+A+2*B-30000, 3*a)

    def test_contacts(self):
        count = 0
        for X, Y, Z in [({0, 1, 2, 3}, {4, 5, 6}, set()),
                        ({0, 1, 2}, {4, 5, 6}, {7, 8, 9})]:
            pools = [p for p in (X, Y, Z) if p]
            R = Z or X-{0}
            for choice in combinations(set.union(*pools, {10, 11, 12})-{0, 4}, 3):
                U = set(choice)
                if len(U & (X | Y)) > 1 or len(U & Z) > 1:
                    continue
                merged = U.copy()
                remaining = []
                for p in pools:
                    if p & U:
                        merged ^= p
                    else:
                        remaining.append(p)
                remaining.append(merged)
                self.assertEqual(sum(len(p)-2 for p in remaining), 4)
                self.assertTrue(all(len(p & {0, 4}) <= 1 for p in remaining))
                sizes = sorted(len(p-{0, 4}) for p in remaining)
                self.assertEqual([r for r in sizes if r > 2],
                                 [4] if R & U else [3, 3])
                count += 1
        self.assertGreater(count, 20)

    def test_product_shapes(self):
        for a in (3, 6):
            for s in range(4):
                dims = (3, a, 7)+(4,)*s
                cap = 1 << (prod(dims).bit_length()-1)
                possible = {tuple(sorted(p)) for p in
                            product(*(range(1, n+1) for n in dims))
                            if prod(dims)-cap <= prod(p) <= cap}
                expected = set()
                if s:
                    expected.add(tuple(sorted((2, 3, a, 7)+(4,)*(s-1))))
                if a == 6:
                    expected.add(tuple(sorted((3, 3, 7)+(4,)*s)))
                self.assertEqual(possible, expected)

    def test_crossing_tail(self):
        m, n, outside, d = 2, 3, 2, 3
        words = [w for w in layer(7, d) if w & 3 and w & 28]
        branches = [tails([w for w in words if bool(w & 5) == hit], 7)
                    for hit in (False, True)]
        for H in (6, 7):
            for threshold in range(1, H+1):
                lower = 0
                for t, u in product(range(1, m+1), range(1, n+1)):
                    if not 0 <= d-t-u <= outside:
                        continue
                    L = tails(layer(outside, d-t-u), outside)
                    a, b = comb(m-1, t), comb(n-1, u)
                    c = comb(m, t)*comb(n, u)-a*b
                    def apply(sizes, h, j):
                        if not sizes:
                            return L(h, j)
                        r = sizes[0]
                        if not r:
                            return 0
                        v = apply(sizes[1:], h, j)
                        if r > 1:
                            v += (r-1)*apply(sizes[1:], h-1, j-1)
                        return v
                    lower += sum(apply(s, H-1, threshold-1) for s in [(c,), (a, b)])
                actual = sum(L(H-1, threshold-1) for L in branches)
                self.assertLess(actual, float("inf"))
                self.assertGreaterEqual(actual, lower)
