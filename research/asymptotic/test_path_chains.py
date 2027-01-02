"""Exact checks for PATH_CHAINS.md."""

from fractions import Fraction as Q
import unittest
from test_delayed_contacts import one, power
from test_rational_pairs import Poly

y = Poly({1: 1})
x = power(y, 3)
u = one + x
L = Q("2.091")
R = Q("1.0224")
w = L * y
rows = [
    (2, 0, 80300, 1000000),
    (4, 17370, 78404, 1000000),
    (5, 37438, 63761, 1011991),
    (6, 28680, 70200, 1000000),
    (7, 35331, 65168, 1011994),
    (8, 31634, 68002, 1004245),
    (9, 34228, 65968, 1011595),
    (10, 32681, 67193, 1008381),
    (11, 33718, 66358, 1012283),
    (12, 33073, 66883, 1011473),
    (13, 33502, 66528, 1013666),
    (14, 33245, 66740, 1013905),
    (15, 33373, 66639, 1015344),
]


class PathChains(unittest.TestCase):
    def test_small(self):
        P = [one, u]
        for n in range(2, 17):
            P.append(x * (P[-1] + P[-2]))
        D = {0: Q(1), 1: Q(1), 3: Q(1), 16: Q("1.016")}
        D.update({n: Q(d, 10**6) for n, _, _, d in rows})
        self.assertTrue((R * (one + L * x * w) - 2 * y * u).certified())
        self.assertTrue(
            (
                R**3 * x * w * (514 * one + 346 * L * x * w)
                + 88 * P[4] * (1 / R)
                - 1000 * y * P[3]
            ).certified()
        )
        for n, b, c, d in rows:
            with self.subTest(n=n):
                self.assertTrue(
                    (
                        b * x * R**2 * P[n - 2] + Q(c, R) * P[n + 1] - 100000 * y * P[n]
                    ).certified()
                )
                self.assertLessEqual(b * D[n - 2] + c * D[n + 1], 100000 * D[n])
                self.assertTrue(1 <= D[n] <= Q("1.017"))
        for n in (14, 15, 16):
            self.assertLessEqual(
                D[n] if n < 16 else 1, Q("1.016") * (1 - Q(".61") ** (n + 2))
            )
        self.assertLess(Q("1.016") * (1 + Q(".61") ** 18), Q("1.017"))

    def test_gap(self):
        self.assertTrue(
            (
                (y + 2 * one) * (one + x) - Q(".62") * power(one + y + y * y, 2)
            ).certified()
        )

    def test_tangent(self):
        lo, hi = Q(".64835383023"), Q(".64835383024")
        self.assertTrue(lo * (1 + lo) < R**3 < hi * (1 + hi))
        a, b = Q(".2550196938"), Q(".2550196940")
        self.assertTrue(a < lo**2 / (1 + lo) < hi**2 / (1 + hi) < b)
        self.assertLess(1 / (1 + lo), Q(".61"))
        lower, h = 1 / (1 + b), 1 / (1 + a)
        v, w0 = a / (1 + b) ** 2, b / (1 + a) ** 2

        def check(lower, h, v, cap):
            den = a * lower + (1 + a) * v
            self.assertGreater(3 * den, (1 - 2 * a) * (1 + b - lower))
            self.assertLess((1 - 2 * a) * (cap - lower), Q(".62") * den)
            self.assertTrue(0 < lower <= h < 1 and v > 0)

        for n in range(1, 13):
            check(lower, h, v, 1 if n % 2 else Q(n, n + 2))
            if n == 12:
                break
            i, j = 1 - h, 1 - lower
            lower, h = i / (i + b), j / (j + a)
            v, w0 = a * (i - w0) / (b + j) ** 2, b * (j - v) / (a + i) ** 2
        self.assertTrue(Q(".605") <= lower <= h <= Q(".608"))
        self.assertTrue(Q(".14") <= v <= w0 <= Q(".157"))
        lower, h, v, w0 = map(Q, (".605", ".608", ".14", ".157"))
        check(lower, h, v, 1)
        i, j = 1 - h, 1 - lower
        self.assertTrue(lower <= i / (i + b) < j / (j + a) <= h)
        self.assertGreater(a - j + 2 * v, 0)
        self.assertTrue(
            v <= a * (i - w0) / (b + i) ** 2 < b * (j - v) / (a + j) ** 2 <= w0
        )
