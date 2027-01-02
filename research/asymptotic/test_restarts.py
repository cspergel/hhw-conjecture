"""Exact weighted restart comparisons for RESTARTS.md."""

from fractions import Fraction as Q
import unittest
from test_path_chains import one, x, w, u, L, R, power
from test_mixed_spine import E, C

tables = [
    (
        "1.52",
        [
            (1186, 529180, 541040, 0),
            (1044, 469060, 490310, 170430),
            (1037, 262220, 280230, 516190),
        ],
    ),
    (
        "3",
        [
            (1500, 529180, 541040, 0),
            (1310, 585510, 612030, 0),
            (1171, 398530, 425910, 312390),
        ],
    ),
    (
        "5",
        [
            (1630, 529180, 541040, 0),
            (1440, 585510, 612030, 0),
            (1255, 647810, 692320, 0),
        ],
    ),
]


class Restart(unittest.TestCase):
    def test_prices(self):
        for h, rows in tables:
            for f, (z, a, b, c) in enumerate(rows, 1):
                with self.subTest(h=h, f=f):
                    a, b, c = [Q(v, 10**6) for v in (a, b, c)]
                    self.assertLessEqual(
                        a / Q(h) + Q(z, 1000) * (b * (E if f == 1 else 1) + c), C
                    )
                    P = [None, 0 * one, L * x * w, Q("7.15") * x * w * (1 / L)][f]
                    for V, Z in ((u, one), (one, 0 * one)):
                        gap = (
                            L * (a * Z + b / R**f * (power(u, f) * V - Z) + c * P * V)
                            - power(w, f) * V
                        )
                        self.assertTrue(gap.certified())

    def test_rates(self):
        self.assertLessEqual((1 + E) / L * Q("1.039"), C)
        for (h, rows), counts in zip(tables, [(3, 10, 12), (3, 5, 7), (4, 5, 8)]):
            for (z, *_), k in zip(rows, counts):
                self.assertGreaterEqual(Q(z, 1000) ** k, Q(h))
        self.assertGreaterEqual(Q("1.52") * Q("1.037") ** 19, 3)

    def test_private(self):
        rows = [
            [(806, 0)] * 3,
            [(542, 375), (896, 0), (866, 0)],
            [(591, 357), (838, 132), (906, 0)],
        ]
        for m, row in enumerate(rows, 1):
            V = x * power(u, m)
            Z = power(u, m) - one
            M = [None, x, L * x * w, Q("7.15") * x * w * (1 / L)][m]
            for f, (b, a) in enumerate(row, 1):
                with self.subTest(m=m, f=f):
                    a, b = Q(a, 1000), Q(b, 1000)
                    self.assertLessEqual(b * (E if f == 1 else 1) + a, Q(".992"))
                    if m < 3:
                        self.assertLessEqual(
                            b * (E if f == 1 else 1) * Q("1.108") + a, 1
                        )
                    self.assertTrue(
                        (
                            L * (b / R**f * ((V + Z) * power(u, f) - Z) + a * R**m * M)
                            - power(w, f) * (V + Z)
                        ).certified()
                    )
                    self.assertTrue(
                        (L * b * power(u, f) - R**f * power(w, f)).certified()
                    )
                    self.assertLessEqual(b, Q(".98"))
                    self.assertLessEqual(Q(".98") * E, Q(".992"))
                    self.assertTrue(
                        (
                            L
                            * Q(".98")
                            * ((V + Z) * power(u, f) - (power(u, m - 1) - one))
                            - R**f * power(w, f) * (V + Z)
                        ).certified()
                    )

    def test_several(self):
        for f, j, a, b in [
            (1, 3, 354, 626),
            (1, 4, 319, 618),
            (2, 3, 169, 755),
            (2, 4, 131, 719),
            (3, 2, 28, 888),
            (3, 3, 0, 814),
        ]:
            a, b = Q(a, 1000), Q(b, 1000)
            self.assertLessEqual(a + b * (E if f == 1 else 1), Q(".992"))
            self.assertTrue(
                (
                    L * (a * one + b / R**f * (power(u, f + j) - one))
                    - power(w, f) * power(u, j)
                ).certified()
            )
            self.assertTrue((L * b * power(u, f) - R**f * power(w, f)).certified())

    def test_five(self):
        from functools import lru_cache

        y = Q(".63")
        t = L * y
        d = y**3
        prices = {2: L * d * t, 3: Q("7.15") * y**4, 4: L**3 * y**4}
        self.assertGreater(t, 1)
        self.assertGreater(R * t, 1 + d)
        self.assertTrue(all(v <= t**k for k, v in prices.items()))

        def maximum(mask, clauses):
            @lru_cache(None)
            def best(left, required):
                # All remaining labels ordinary, or extract one independent factor.
                val = (
                    sum(
                        d ** a.bit_count()
                        for a in range(32)
                        if not a & ~left and all(a & c for c in required)
                    )
                    / R ** left.bit_count()
                )
                part = left
                while part:
                    k = part.bit_count()
                    if k == 1:
                        val = max(
                            val,
                            d
                            * best(
                                left ^ part, tuple(c for c in required if not c & part)
                            ),
                            t * best(left ^ part, required),
                        )
                    elif k <= 4:
                        val = max(
                            val,
                            prices[k]
                            * best(
                                left ^ part,
                                tuple(c for c in required if c & part != part),
                            ),
                        )
                    part = (part - 1) & left
                return val

            return best(mask, clauses)

        self.assertEqual(maximum(31, ()), t**5)
        self.assertEqual(maximum(24, ()), t**2)
        self.assertEqual(maximum(6, (6,)), prices[2])
        self.assertEqual(
            maximum(31, (7, 25)), (d * (1 + d) ** 4 + ((1 + d) ** 2 - 1) ** 2) / R**5
        )
        for k, left, clauses in [(1, 24, ()), (2, 6, (6,)), (2, 31, (7, 25))]:
            self.assertLess(L**k * maximum(left, clauses), Q(".915") * t**5)

    def test_any_root(self):
        from pathlib import Path
        import json

        data = json.loads(
            Path(__file__).with_name("wide_roots.json").read_text(encoding="ascii")
        )
        pending = ["2", "3"]
        seen = set()
        while pending:
            word = pending.pop()
            k = len(word)
            if word not in data:
                self.assertLess(k, 13)
                pending.extend(word + d for d in "23")
                continue
            seen.add(word)
            digits = list(map(int, word))
            s = sum(digits)
            self.assertLessEqual(s, 30)
            row = data[word]
            self.assertEqual(len(row), k + 1)
            self.assertTrue(all(type(z) is int and z >= 0 for z in row))
            self.assertLessEqual(
                Q("1.017")
                * (
                    sum(v / C**i for i, v in enumerate(row[:-1], 1))
                    + row[-1] * Q("1.52") / C**k
                ),
                100000,
            )
            for V, Z in ((u, one), (one, 0 * one)):
                gap = -100000 * V * power(w, s)
                t = 0
                for i, g in enumerate(digits, 1):
                    gap += (
                        row[i - 1]
                        * L**i
                        * R ** (int(i > 1) - t)
                        * Z
                        * power(w, s - t - g)
                    )
                    V, Z = power(u, g) * V - Z, power(u, g - 1) * V - Z
                    t += g
                gap += row[-1] * L**k * R ** (-s) * V
                self.assertTrue(gap.certified(), word)
        self.assertEqual(seen, set(data))
        self.assertEqual(len(seen), 311)

    def test_next(self):
        H = Q("1.108")
        for f, (a, b) in enumerate([(497, 571), (325, 783), (98, 948)], 1):
            a, b = Q(a, 1000), Q(b, 1000)
            insertion = E if f == 1 else 1
            self.assertLessEqual(a + b * insertion, H)
            self.assertTrue(
                (
                    L * (a * one + b / R**f * (power(u, f + 1) - one)) - u * power(w, f)
                ).certified()
            )
            self.assertTrue((L * b * power(u, f) - R**f * power(w, f)).certified())
            for m in range(1, 4):
                for F, Z in [
                    (x * power(u, m), 0 * one),
                    (power(u, m + 1) - one, power(u, m - 1) - one),
                ]:
                    self.assertTrue(
                        (
                            780 * L * (F * power(u, f) - Z)
                            - 1000 * R**f * power(w, f) * F
                        ).certified()
                    )
            self.assertLessEqual(780 * insertion * H, 1000)
        T = Q("7.15") * x * w * (1 / L)
        # Defective padding, anchor unrestricted.
        total = power(u, 4) - one
        self.assertTrue(
            (
                L * (471 / R * total * u + 111 * R**3 * x * power(w, 4))
                - 1000 * w * total
            ).certified()
        )
        for f, j, a, b, c in [
            (1, 0, 357, 471, 111),
            (2, 1, 41, 823, 0),
            (3, 0, 0, 758, 159),
        ]:
            insertion = E if f == 1 else 1
            self.assertLessEqual(a + b * insertion * H + c, 1000)
            for forced in [False, True]:
                F = (
                    x * power(u, 3)
                    if forced and f == 1
                    else one
                    if forced
                    else power(u, 4 + j) - one
                )
                Z = 0 * one if forced else power(u, 3) - one
                extra = R**3 * x * power(w, 4) if f == 1 else T * F
                miss = 0 * one if forced else a * R**3 * T
                self.assertTrue(
                    (
                        L * (b / R**f * (F * power(u, f) - Z) + miss + c * extra)
                        - 1000 * power(w, f) * F
                    ).certified(),
                    f,
                )
        self.assertLessEqual(838 * H * ((1 + E) / L) ** 2 + 132, 1000)
