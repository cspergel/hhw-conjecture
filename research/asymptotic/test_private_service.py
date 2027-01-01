"""Rational checks for PRIVATE_SERVICE.md."""

from fractions import Fraction as Q
from itertools import product
from functools import lru_cache
import unittest
from test_rational_pairs import Poly, power

one = Poly({0: 1})

# f fresh, j old on the witness, e more old. Entry k:(low,high,p).
rows = {
    (2, 1, 0): {2: (7, 13, "1"), 3: (5, 12, "1"), 4: (4, 11, "1"), 5: (2, 11, "1")},
    (1, 1, 1): {
        2: (7, 12, "1"),
        3: (6, 12, "1"),
        4: (2, 0, ".8"),
        5: (1, 0, ".72"),
        6: (0, 0, ".65"),
        7: (0, 0, ".65"),
    },
    (1, 2, 0): {3: (8, 12, "1"), 4: (7, 12, "1"), 5: (6, 11, "1"), 6: (5, 11, "1")},
    (1, 1, 0): {2: (6, 10, "1"), 3: (1, 0, ".69")},
}


def service():
    for base, lo, hi in [(10, ".928317", ".928318"), (4, "1.259921", "1.259922")]:
        assert Q(lo) ** 3 < Q(8, base) < Q(hi) ** 3
        x = Poly({30: Q(1, base)})
        u, w, W = one + x, Poly({10: Q(lo)}), Poly({10: Q(hi)})
        for (f, j, e), cases in rows.items():
            for k, (low, h, p) in cases.items():
                p = Q(p)
                C = power(u, k) - one
                D = power(u, k - j) - one
                R = 2 * x * w if (f, j, e, k) == (1, 1, 0, 3) else D
                hit = C * power(u, e + f) - D
                for t in {0, low if base == 10 else h}:
                    tag = (base, f, j, e, k, t)
                    cost = power(W, f) * Poly({t: 1})
                    yield tag, 2 * (p * hit + (1 - p) * R) - C * power(u, e) * cost
                    yield tag + ("forced",), 2 * p * power(u, f) - cost


def shapes():
    for j, f in ((1, 1), (1, 2), (2, 1)):
        for r, s in product(range(j + 1), range(f + 1)):
            if not r + s:
                continue
            for t in range(4 - r - s):
                for h in range(4 - r - s - t):
                    if 2 <= t + h + r + s <= 3 and t + h:
                        yield j, f, t, h, r, s


@lru_cache(None)
def fam(m):
    words = range(2**m)
    return [
        tuple(i for i in words if mask >> i & 1)
        for mask in range(1, 1 << (2**m))
        if all(
            not (mask >> i & 1) or all(mask >> (i | 1 << a) & 1 for a in range(m))
            for i in words
        )
    ]


def layers(j, f, t, h, r, s):
    for F in fam(j + t):
        A = [0] * (1 + j + t + f + h)
        B = A.copy()
        C = A.copy()
        D = A.copy()
        for i in F:
            A[i.bit_count()] += 1
            if not i % (2**j):
                B[i.bit_count()] += 1
            for b in range(2**f):
                if not (b or i % (2**j)):
                    continue
                for d in range(2**h):
                    if i >> j or i % (2**r) or b % (2**s) or d:
                        C[i.bit_count() + b.bit_count() + d.bit_count()] += 1
                    else:
                        D[i.bit_count() + b.bit_count() + d.bit_count()] += 1
        yield A, B, C, D


data = """
110201 3 0.62992 0.00301
111101 2 0.5284 0.07059
112001 1 0.4162 0.14846
110110 2 0.51832 0.00633
110210 3 0.57855 0.00698
111010 2 0.4706 0.02958
111110 3 0.53184 0.02355
112010 4 0.51852 0.00462
110111 10 0.80998 0.01102
111011 10 0.72181 0.01222
120201 4 0.80377 0.01462
121101 4 0.715 0.00228
122001 3 0.6114 0.0508
120102 12 0.99561 0.00372
121002 12 0.88572 0.02338
120110 0 0.60914 0.03241
120210 4 0.80377 0.01462
121010 0 0.53704 0.05655
121110 4 0.715 0.00228
122010 3 0.60131 0.04143
120111 12 0.99566 0.00368
121011 12 0.88325 0.01439
210201 3 0.65959 0.0021
211101 3 0.57076 0.0542
212001 1 0.41358 0.15832
210210 3 0.65914 0.00267
211110 3 0.57152 0.05419
212010 1 0.41231 0.15949
210111 11 0.81198 0.02777
211011 7 0.60113 0.11611
210120 11 0.81252 0.01523
211020 11 0.75266 0.00222
"""


def blocks(table=data):
    w = Poly({10: Q(".928317")})
    W = Poly({10: Q(".928318")})

    def val(a):
        return Poly({30 * i: Q(n, 10**i) for i, n in enumerate(a) if n})

    for line in table.strip().splitlines():
        key, low, p, q = line.split()
        z = tuple(map(int, key))
        j, f, t, h, r, s = z
        p, q = Q(p), Q(q)
        assert min(p, q, 1 - p - q) >= 0
        for ix, (A, B, C, D) in enumerate(layers(*z)):
            lhs = 2 * (1 - p - q) * val(B) * power(w, h) + 4 * (p * val(C) + q * val(D))
            for i in {0, int(low)}:
                yield (key, ix, i), lhs - val(A) * power(W, f + h) * Poly({i: 1})


# Third query touches one of the old or fresh labels of the block and two new slots.
def triples(z, k):
    j, f, t, h, r, s = z
    n = j + t + f + h
    for F in fam(j + t):
        A, B, C, D = [[0] * (n + 3) for _ in range(4)]
        for i in F:
            a = i.bit_count()
            A[a] += 1
            if not i % (2**j):
                B[a] += 1
            for b in range(2**f):
                if not (b or i % (2**j)):
                    continue
                for d in range(2**h):
                    m = a + b.bit_count() + d.bit_count()
                    if i >> j or i % (2**r) or b % (2**s) or d:
                        bit = (i + (b << (j + t)) + (d << (j + t + f))) >> k & 1
                        C[m] += bit
                        C[m + 1] += 2
                        C[m + 2] += 1
                    else:
                        D[m] += 1
        yield A, B, C, D


third_data = """
110101 0 0.34498 0.13019
110101 1 0.37442 0.26903
110101 2 0.41485 0.12426
111001 0 0.44396 0.03617
111001 1 0.34562 0.16814
111001 2 0.79873 0.08431
120101 0 0.46911 0.1405
120101 1 0.33529 0.29966
120101 2 0.45394 0.18162
120101 3 0.4036 0.24416
121001 0 0.40613 0.11595
121001 1 0.39716 0.19728
121001 2 0.43918 0.26307
121001 3 0.39163 0.20633
210101 0 0.34639 0.22692
210101 1 0.34639 0.22692
210101 2 0.31239 0.36394
210101 3 0.38634 0.18922
211001 0 0.33715 0.22304
211001 1 0.33715 0.22304
211001 2 0.31338 0.21763
211001 3 0.79628 0.084
210110 0 0.36969 0.25234
210110 1 0.36861 0.12567
210110 2 0.34639 0.22692
210110 3 0.43138 0.13581
211010 0 0.7894 0.09251
211010 1 0.48041 0.01315
211010 2 0.41886 0.13257
211010 3 0.33715 0.22304
"""


def three_checks():
    w = Poly({1: 2})

    def val(a):
        return Poly({3 * i: n for i, n in enumerate(a) if n})

    for line in third_data.strip().splitlines():
        key, k, p, q = line.split()
        z = tuple(map(int, key))
        j, f, t, h, r, s = z
        p, q = Q(p), Q(q)
        assert min(p, q, 1 - p - q) >= 0
        for ix, (A, B, C, D) in enumerate(triples(z, int(k))):
            lhs = (
                2 * (1 - p - q) * val(B) * power(w, h + 2)
                + 8 * p * val(C)
                + 4 * q * val(D) * w * w
            )
            yield (key, k, ix), lhs - Q("1.005") * val(A) * power(w, f + h + 2)


class ServiceTests(unittest.TestCase):
    def test_padded_hit(self):
        keys = "110201 110210 120201 120210 210201 210210".split()
        for tag, p in blocks("\n".join(f"{key} 2 .72 0" for key in keys)):
            self.assertTrue(p.certified(), tag)

    def test_pair_obstruction(self):
        t = Q(".622")
        x, w = t**3, 2 * t
        u = 1 + x
        y, scale = Q(".183"), Q(".056")
        z = 1 + y
        A = u * u - 1
        D = x * u**3 + x * A
        target = u * w * w / 2 + scale * 4 * y
        self.assertGreater(target, 1)
        self.assertGreater(target, 2 * D / w + scale * 2 * z * (z * z - 1))
        self.assertGreater(target, 2 * A / w + scale * 2 * z)

    def test_three(self):
        todo = set(shapes()) - {
            tuple(map(int, s.split()[0])) for s in data.strip().splitlines()
        }
        expected = {(z, k) for z in todo for k in range(sum(z[:4]))}
        actual = {
            (tuple(map(int, line.split()[0])), int(line.split()[1]))
            for line in third_data.strip().splitlines()
        }
        self.assertEqual(actual, expected)
        self.assertEqual(len(actual), 30)
        for tag, p in three_checks():
            self.assertTrue(p.certified(), tag)

    def test_private(self):
        for tag, p in service():
            self.assertTrue(p.certified(), tag)

    def test_overlap(self):
        covered = {tuple(map(int, s.split()[0])) for s in data.strip().splitlines()}
        self.assertEqual(len(covered), 32)
        self.assertEqual(len(data.strip().splitlines()), 32)
        self.assertEqual(len(set(shapes())), 40)
        self.assertEqual(
            set(shapes()) - covered,
            {
                tuple(map(int, s))
                for s in "110101 111001 120101 121001 210101 211001 210110 211010".split()
            },
        )
        self.assertEqual([len(fam(m)) for m in range(1, 5)], [2, 5, 19, 167])
        for tag, p in blocks():
            self.assertTrue(p.certified(), tag)

    def test_half_count(self):
        def rising(a, n):
            v = Q(1)
            for i in range(n):
                v *= a + i
            return v

        for n in range(1, 18):
            for a in range(n + 1):
                for b in range(n - a + 1):
                    c = n - a - b
                    prob = 1 / rising(Q(3, 2), n)
                    best = Q(1)
                    for i in (a, b, c):
                        prob *= rising(Q(1, 2), i)
                        best *= Q(i, n) ** i
                    self.assertGreaterEqual(prob * (2 * n + 1), best)

    def test_tilts(self):
        for raw, block, miss, s, cap, bits in [
            (52914, 7780, 39306, 57, 104031, 336),
            (56000, 14970, 29030, 171, 112585, 563),
        ]:
            self.assertEqual(raw + block + miss, 100000)
            self.assertGreater(Q(cap, 100000) ** 1000, 2**s)
            v = (raw + Q(block, 2) + miss * Q(cap, 100000)) / 100000
            self.assertLess(v**10000 * 2**bits, 1)
            self.assertLess(
                (v - Q(block, 200000)) ** 100 * 2 ** (9 if s == 57 else 17), 1
            )


if __name__ == "__main__":
    unittest.main()
