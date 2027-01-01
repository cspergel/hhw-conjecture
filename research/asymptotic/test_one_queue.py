"""Exact arithmetic for ONE_QUEUE.md."""

from contextlib import contextmanager
from fractions import Fraction as Q
from unittest.mock import patch
import unittest
import test_delayed_contacts as dc
from test_delayed_contacts import one, x, w, u, z, power


@contextmanager
def revised():
    table = dc.table.copy()
    table[2] = (1, 2, ".68", ".86", "2.841", 32, 2, "1.048")
    dc.terms.cache_clear()
    try:
        with patch.object(dc, "table", table):
            yield
    finally:
        dc.terms.cache_clear()


def revised_contacts():
    for fn in [dc.simple, dc.pairs, dc.rotated, dc.d5tests, dc.turn]:
        yield from fn()
    # discard redundant narrow checks for J2; its satellite exits are now free.
    for tag, poly in dc.narrow():
        if tag[0] != 2:
            yield tag, poly
    for i, ps in [(1, (".50", ".53", ".65")), (2, (".51", ".55", ".75"))]:
        for (h, e), p in zip([(0, 0), (0, 1), (1, 0)], ps):
            yield from dc.on_old(i, h, e, Q(p))
    yield from dc.j2leaf(0, Q(".40"))
    yield from dc.j2leaf(1, Q(".54"))
    _, _, _, A, D, _, _ = dc.prices(0)
    _, _, _, H, B, _, _ = dc.prices(1)
    for status in (0, 1):
        U = one if status else u * u
        V = U if status else U - one
        R = H if status else B + V * H
        rot = x * U * A + V * D
        raw = x * U * u + V * x
        yield (
            ("J1 partner", status),
            2 * (Q(".38") * (rot + raw) + Q(".24") * V) - R * w,
        )
    for status in (0, 1):
        V = one if status else x
        U = one if status else u
        R = A if status else D + x * A
        rot = x * U * A + V * D
        for g in (Q("1.079775") * z, Q("1.0177") * one):
            yield (
                ("M partner", status),
                2 * (Q(".693") * rot + Q(".307") * g * V) - R * w,
            )


def four():
    _, _, _, A, D, _, _ = dc.prices(0)
    yl = Q("1.047294122820") * z
    yh = Q("1.047294122821") * z
    L = Q(".629961") * power(yh, 56)
    B = u * u - one
    T = power(yl, 39)
    R = x * u * u * u + x * B
    yield "unpack", D * B + x * A * u * u - L
    g = Q("1.079776") * z
    yield "d singleton", 2 * x * (Q(".4") * T + Q(".6") * w * w) - L
    yield "d singleton service", 2 * x * (Q(".4") * T + Q(".6") * w * w) - L * g
    yield "d old forced", Q("1.1") * R - L
    yield "d old", Q("1.1") * (R * u - x * u * u) + Q(".9") * x * w * w - L * u
    yield (
        "d fresh",
        Q("1.28") * Q(".396851") * power(yl, 75) + Q(".72") * x * w * w - L * w,
    )
    yield (
        "F alternative",
        2 * (Q(".56") * (D * B + x * A * u * u) + Q(".44") * 2 * x * w)
        - Q("1.004") * power(yh, 39) * w,
    )
    yield "T singleton", Q(".5") * (D + x * A) + 3 * x * w - Q("1.24") * power(yh, 39)


class OneQueue(unittest.TestCase):
    def test_rejections(self):
        for i, e, p, c, bits in [
            (0, 0, ".61322", "1.08525", 1181),
            (0, 1, ".63870", "1.01196", 172),
            (1, 0, ".33966", "1.01780", 255),
            (1, 1, ".64459", "1.00911", 131),
        ]:
            q, g = Q(p), Q(c)
            self.assertLess(g**10000, 2**bits)
            zero, positive = dc.pieces(((i, 1),), 0, e)
            for R, T, M in (positive, tuple(a + b for a, b in zip(zero, positive))):
                self.assertTrue(
                    (2 * g * (q * T - (2 * q - 1) * M) - R).certified(), (i, e)
                )

    def test_dual(self):
        X = Q(".343")
        K = X**2 / (1 - X)
        for p0 in (0, 1):
            self.assertGreater(
                p0 + Q(".7") * (1 + X) - 1, 2 * X * p0 + 2 * K * (p0 - Q(".35"))
            )
        p = a = b = q = c = 0
        for i, h in [(57, 3920), (58, 5498), (85, 4822), (86, 1000)]:
            y = Q(i, 100)
            X = y**3
            W = 2 * y
            U = (1 + X) ** 2
            L = U - 1
            if i < 60:
                p += 2 * h
                a -= 2 * W * L * h
                b -= 2 * X * h
                c += h * (2 - W * U)
            else:
                p -= 2 * L * h
                a += W * L * h
                b += h * X
                q += 2 * (L - X * U) * h
        self.assertGreater(min(p, a - 2 * 3478, b, q), 0)
        self.assertLess(c - 3478, 0)

    def test_constants(self):
        self.assertLess(Q("1.079775") ** 30, 10)
        self.assertLess(Q("1.047294122820") ** 30, 4)
        self.assertGreater(Q("1.047294122821") ** 30, 4)
        self.assertGreater(Q("1.079776") ** 30, 10)
        self.assertGreater(Q(".629961") ** 3 * 4, 1)
        self.assertLess(Q("1.0177") ** 10000, 2**254)
        self.assertLess(Q("1.04") ** 1000, 2**57)
        self.assertLess(Q(".629961") ** 15 * 4**28, 2**60)
        self.assertLess(10**100, 2**333)

    def test_exits(self):
        with revised():
            for tag, poly in list(revised_contacts()) + list(four()):
                self.assertTrue(poly.certified(), tag)
            for j, f, p, a, b, k, d, c in dc.table[:3]:
                self.assertLess(Q(b) + Q(a) * 2**f, 2 ** (2 * f))
                self.assertTrue(f <= k - 30 <= 10 * f)

    def test_wide(self):
        with revised():
            count = 0
            for tag, poly in dc.wide():
                self.assertTrue(poly.certified(), tag)
                count += 1
            self.assertEqual(count, 12320)


if __name__ == "__main__":
    unittest.main()
