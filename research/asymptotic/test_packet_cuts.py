"""Exact local comparisons for PACKET_CUTS.md."""

import unittest
from test_private_service import fam
from fractions import Fraction as Q
from test_delayed_contacts import one, power
from test_rational_pairs import Poly

y = Poly({1: 1})
x = power(y, 3)
u = one + x
L = Q("2.091")
R = Q("1.0224")
w = L * y
T = Q("7.15") * power(y, 4)


def P(k):
    return power(u, k) - one


D = L**3 * power(y, 4)
B = L * x * w


def leaf(k):
    return [0 * one, x, B, T][k]


def verify(groups, f, j, p, M, g=1):
    A = one
    V = one
    G = one
    k = f
    for n, r in groups:
        A = A * (D if n == 4 else T)
        V = V * P(n)
        G = G * P(n - r)
        k += n
    C = A * power(w, f) * Q(1, Q(g))
    p = Q(p)
    diff = L * (
        p * (V * power(u, j + f) - G) + (1 - p) * R ** (k + j) * M
    ) - R**k * C * power(u, j)
    if j:
        yield "forced", L * p * V * power(u, f) - R**k * C
    yield "full", diff


def qchecks():
    for r in range(1, 5):
        for j in [0, 1]:
            for f in range(4):
                if r == 1 and j == 0 and f == 2:
                    continue
                p = (".55", ".65", ".75", ".85" if j else ".97")[f]
                if r == 1 and not j and f < 2:
                    p = ["0", ".5"][f]
                for tag, v in verify([(4, r)], f, j, p, leaf(4 - r)):
                    yield (r, j, f, tag), v


def tchecks():
    for r in (1, 2):
        for f in range(4):
            for j in range(4):
                if r == 2:
                    p = (".8", ".8", ".9", "1")[f]
                    g = 1
                else:
                    p, g = [
                        [
                            ("0", ".783"),
                            (".584", "1.059"),
                            (".687", "1.034"),
                            (".81", ".983"),
                        ],
                        [
                            (".594", "1.172"),
                            ("1", "1.055"),
                            ("1", ".941"),
                            ("1", ".941"),
                        ],
                        [("1", "1.130"), ("1", "1.009"), ("1", ".932"), ("1", ".932")],
                        [("1", "1.114"), ("1", "1.034"), ("1", ".983"), ("1", ".983")],
                    ][f][j]
                for tag, v in verify([(3, r)], f, j, p, leaf(3 - r), g):
                    yield (r, f, j, tag), v


def combine():
    for sizes, j, f, g in [
        ("44", 1, 0, "1"),
        ("44", 0, 1, "1"),
        ("444", 0, 0, "1"),
        ("443", 0, 0, "1"),
        ("43", 1, 0, "1"),
        ("43", 0, 1, "1.033"),
        ("33", 0, 0, "1.178"),
        ("33", 1, 0, "1.059"),
        ("33", 2, 0, ".983"),
        ("433", 0, 0, "1.086"),
    ]:
        for tag, v in verify([(int(s), 1) for s in sizes], f, j, 1, 0 * one, g):
            yield (sizes, j, f, tag), v
    for i, j in [(4, 4), (4, 3), (3, 3)]:
        for a, b in [(2, 1), (1, 2)]:
            for tag, v in verify([(i, a), (j, b)], 0, 0, 1, 0 * one):
                yield (i, a, j, b, tag), v


def virtual_m():
    for e, h, b, c in [
        (1, 0, 354, 176),
        (0, 2, 455, 117),
        (1, 1, 455, 117),
        (0, 1, 397, 183),
        (0, 3, 523, 0),
    ]:
        for F in fam(e + 1):
            U = sum((power(x, i.bit_count()) for i in F), 0 * one)
            G = sum((power(x, i.bit_count()) for i in F if not i & 1), 0 * one)
            V = x if 1 in F else 0 * one
            hit = (u * U - G) * power(u, h) - V
            W = power(w, h)
            yield (
                (e, h, F),
                440 * R ** (2 + h) * G * W
                + L * b * hit
                + L * c * R ** (e + h + 2) * V
                - 1000 * R ** (1 + h) * U * y * W,
            )
    for V, Z in [(x, one), (one, 0 * one)]:
        U = V + Z
        target = 1000 * y * U - 440 * R * Z
        yield "anchor", L * 483 * R * w * V - target
        yield "b", L * (313 * x * U + 259 * R * V) - target
        yield "raw", 624 * (V * u + Z * x) - R * target


def virtual_t():
    for j, f, a, b in [
        (1, 0, 470, 357),
        (0, 1, 244, 621),
        (2, 0, 681, 127),
        (1, 1, 828, 0),
        (0, 2, 876, 0),
        (3, 0, 726, 0),
        (2, 1, 739, 0),
        (1, 2, 781, 0),
        (0, 3, 847, 0),
    ]:
        U = power(u, j)
        price = power(w, f) * (1000 * L**2 * x - 218 * one)
        yield (
            (j, f),
            L * (a * (P(3) * power(u, j + f) - P(2)) + b * B * R ** (j + f + 3))
            - price * U * R ** (f + 3),
        )
        if j:
            yield (j, f, "forced"), L * a * P(3) * power(u, f) - price * R ** (f + 3)


class PacketCost(unittest.TestCase):
    def test_reserves(self):
        for triple, quartet, cap in [
            (Q("1.086"), Q("1.086"), Q("1.086")),
            (Q("1.172"), Q("1.273"), Q(1)),
        ]:
            self.assertGreaterEqual(quartet, triple)
            self.assertGreaterEqual(triple**2, Q("1.178"))
            self.assertLessEqual(Q("1.172") / triple, cap)
            self.assertLessEqual((triple**2 + triple) / (2 * quartet), cap)
            self.assertLessEqual((1 + 3 * triple) / 4, Q("1.129"))
            for nt, nq in [(2, 0), (1, 1), (2, 1)]:
                self.assertLessEqual(Q("1.178") / (triple**nt * quartet**nq), 1)

    def test_tables(self):
        for fn in [qchecks, tchecks, combine, virtual_m, virtual_t]:
            for tag, poly in fn():
                self.assertTrue(poly.certified(), tag)

    def test_creation(self):
        self.assertTrue((L * (one + 3 * T) - 4 * power(w, 3)).certified())
        self.assertTrue((L * (T * T + T) - 2 * D * w * w).certified())
        self.assertTrue((L * T * T - D * D).certified())
        self.assertEqual(L * B, D)
        self.assertEqual(L * D, power(w, 4))
        self.assertGreater(Q("7.15") ** 3, L**8)
        self.assertTrue(
            (
                L**2 * x * (Q(".596") * u * u + Q(".104") * R**2 * w * w) - R**2 * T
            ).certified()
        )

    def test_discounts(self):
        self.assertTrue(
            (L * (473 * R**2 * one + 584 * P(2)) - 1000 * R * w * u).certified()
        )
        self.assertTrue((L * 584 * u - 1000 * R * w).certified())
        self.assertLess(473 + 584 * ((1 + 1 / R) / L) ** 2, 1000)
        self.assertLess(393 + 618 * 2 / L, 1000)
        self.assertLess(440 + 580 * 2 / L, 1000)
        self.assertLess(440 + 624 * (2 / L) ** 3, 1000)
        self.assertLess(440 + (624 + 530) / L, 1000)
        self.assertLess(218 + 876 * (2 / L) ** 3, 1000)
        self.assertLess(Q("1.178") * (2 / L) ** 4, 1)

    def test_virtual_partition(self):
        # All upward families on three old bits a,c,d. Partition by c, then d
        # only on c hit. All shadow tests exclude a, so each slice preserves
        # the two possible anchor fibers after the other bits are frozen.
        for F in fam(3):
            for first in [2, 4, 6]:
                for second in [2, 4, 6]:
                    cuts = [
                        tuple(i for i in F if not i & first),
                        tuple(i for i in F if i & first and not i & second),
                        tuple(i for i in F if i & first and i & second),
                    ]
                    self.assertEqual(sorted(sum(cuts, ())), sorted(F))
                    miss = [i for i in F if not i & 1]
                    self.assertEqual(
                        sorted(i for cut in cuts for i in cut if not i & 1),
                        sorted(miss),
                    )
                    for cut in cuts:
                        for i in cut:
                            self.assertIn(i | 1, cut)


if __name__ == "__main__":
    unittest.main()
