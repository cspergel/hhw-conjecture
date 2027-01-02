"""Exact checks for PATH_SURGERY.md."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement
import unittest
from test_path_chains import rows, L, R, u, x, y, w, one, power

B = L * x * w
P = [one, u]
for _ in range(2, 10):
    P.append(x * (P[-1] + P[-2]))
D = Q("1.017")
prices = [Q(1)] * 16
for n, _, _, d in rows:
    prices[n] = Q(d, 10**6)

# miss, hit with free slots, hit with ordinary singletons (extra hit for f=1 below)
menus = {
    1: [(182, 0, 786), (441, 286, 197), (476, 0, 373)],
    2: [(41, 188, 741), (237, 0, 740), (469, 373, 103)],
    3: [(0, 397, 566), (80, 0, 903), (274, 0, 728)],
}


class Surgery(unittest.TestCase):
    def test_interior(self):
        for f, table in menus.items():
            for i, j in combinations_with_replacement(range(1, 5), 2):
                with self.subTest(f=f, i=i, j=j):
                    k = (i == 2) + (j == 2)
                    b, a, h = table[k]
                    V = P[i] * P[j]
                    Z = x * x * P[i - 1] * P[j - 1]
                    W = (B if i == 2 else P[i]) * (B if j == 2 else P[j])
                    ordinary = power(u * (1 / R), f)
                    rhs = L * (
                        b * R**3 * Z
                        + x * R ** (1 + 2 * k) * W * (a * power(w, f) + h * ordinary)
                    )
                    if f == 1:
                        rhs += L * x * u * V * [0, 2, 35][k]
                    self.assertTrue(
                        (rhs - 1000 * power(w, f) * (Z + x * V)).certified()
                    )

    def test_stock(self):
        low = Q("1.016") * (1 - Q(".61") ** 18)
        for i in range(1, 16):
            for j in range(1, 16):
                n = i + j + 1
                cap = [Q("1.023"), Q("1.01"), 1 / prices[5]][(i == 2) + (j == 2)]
                for s in (0, 1):
                    self.assertLessEqual(
                        prices[i - s] * prices[j - s],
                        cap * (prices[n] if n < 16 else low),
                    )
        self.assertLessEqual(D**2, Q("1.023") * low)
        self.assertLessEqual(D, Q("1.01") * low)
        for f, table in menus.items():
            for k, cap in enumerate([Q("1.023"), Q("1.01"), 1 / prices[5]]):
                self.assertLessEqual(
                    (sum(table[k]) + ([0, 2, 35][k] if f == 1 else 0)) * cap, 1000
                )

    def test_cycle(self):
        for f, (b, a) in enumerate([(114, 760), (71, 796), (52, 812)], 1):
            self.assertLess(D * (b + a), 1000)
            for n in [3, 4]:
                Z = x * x * P[n - 3]
                V = P[n - 1]
                self.assertTrue(
                    (
                        L * (b * R**3 * Z + a * R * x * V * power(w, f))
                        - 1000 * power(w, f) * (Z + x * V)
                    ).certified()
                )

    def test_ends(self):
        for n in [4, 5, 6, 7, 8]:
            b, h = {4: (21, 690), 5: (440, 548), 6: (150, 704)}.get(n, (362, 610))
            Z = x * x * P[n - 4]
            U = R * w * x * x if n == 5 else Z
            self.assertTrue(
                (L * (b * R**4 * U + h * w * (P[n] - Z)) - 1000 * w * P[n]).certified(),
                n,
            )
            self.assertLess(h + D * b, 1000)

    def test_short_tips(self):
        triple = Q("7.15") * power(y, 4)
        quartet = power(w, 4) * (1 / L)
        self.assertTrue(
            (
                L * (331 * one + 606 * triple + 11 * x * u * u * (1 / R**2))
                - 1000 * u * w * w * (1 / R)
            ).certified()
        )
        self.assertTrue(
            (
                L * (148 * one + 618 * quartet + 224 * triple * u * (1 / R))
                - 1000 * u * power(w, 3) * (1 / R)
            ).certified()
        )
        self.assertTrue((803 * P[3] * (1 / R) - 1000 * y * P[2]).certified())
        self.assertTrue(
            (
                L * (69 * R**2 * x * P[2] + 919 * w * P[5] * (1 / (R * prices[5])))
                - 1000 * P[4] * w * w
            ).certified()
        )
        self.assertTrue(
            (
                L
                * P[5]
                * (1 / (R * prices[5]))
                * (823 * w * w + 163 * u * u * (1 / R**2))
                - 1000 * P[4] * power(w, 3)
            ).certified()
        )

    def test_tip_barrier(self):
        self.check_barrier(Q(".59"), [3, 5, 6, 7, 8], [5, 6, 7, 8])

    def check_barrier(self, t, three, two):
        z = t**3
        v = L * t
        pair = L * z * v
        triple = Q("7.15") * t**4
        quartet = v**4 / L
        C = [Q(1), v, pair] + [
            sum(c * t**e for e, c in P[i].items()) / R**i for i in range(3, 10)
        ]
        self.assertTrue((1 + z) / R <= v and z * (2 + z) / R**2 <= pair <= v**2)
        self.assertTrue(
            z * v**2 <= pair * v <= triple <= v**3 and triple * v <= quartet <= v**4
        )
        self.assertLess(((1 + z) ** 3 - 1) / R**3, triple)
        self.assertLess(Q(".99") ** 76 * L * D, 1)
        for i in range(5):
            for j in range(5):
                self.assertLessEqual(z * C[i] * C[j], Q(".981") * C[i + j + 1])
        for n in three:
            for child in [
                z * C[n - 2],
                z * C[n - 1] * v**3,
                C[n] * triple,
                C[n + 1] * v**2,
                z * C[n - 2] * quartet,
            ]:
                self.assertLess(
                    L * (prices[n] if n < 7 else D) * child, Q(".99") * C[n] * v**3, n
                )
        for n in two:
            for child in [
                z * C[n - 2],
                z * C[n - 1] * v**2,
                C[n] * pair,
                C[n + 1] * v,
                z * C[n - 2] * triple,
            ]:
                self.assertLess(
                    L * (prices[n] if n < 7 else D) * child, Q(".99") * C[n] * v**2, n
                )

    def test_two_points(self):
        # positions 0,1,2 form path; query 2,3,4
        def layouts(rest):
            if not rest:
                yield ()
                return
            from itertools import permutations

            for n in range(1, len(rest) + 1):
                for ids in permutations(rest, n):
                    if min(rest) not in ids:
                        continue
                    for name in {1: "dgwo", 2: "bp", 3: "tp", 4: "qp", 5: "p"}[n]:
                        if name != "p" and tuple(sorted(ids)) != ids:
                            continue
                        if name == "p" and ids[0] > ids[-1]:
                            continue
                        for tail in layouts(rest - set(ids)):
                            yield ((name, ids),) + tail

        def value(name, n, t):
            z = t**3
            v = L * t
            if name == "p":
                return sum(c * t**e for e, c in P[n].items()) / R**n
            return dict(
                d=z,
                g=1,
                w=v,
                o=(1 + z) / R,
                b=L * z * v,
                t=Q("7.15") * t**4,
                q=v**4 / L,
            )[name]

        from math import prod

        best = Q(0)
        winner = ()
        for layout in layouts(set(range(5))):
            edges = []
            good = set()
            for name, ids in layout:
                if name == "g":
                    good.update(ids)
                elif name in "dbtq":
                    edges.append(set(ids))
                elif name == "p":
                    edges.extend(set(e) for e in zip(ids, ids[1:]))
            if not all(any(e <= clause for e in edges) for clause in [{0, 1}, {1, 2}]):
                continue
            if not ({2, 3, 4} <= good or any(e <= {2, 3, 4} for e in edges)):
                continue
            score = Q(0)
            for t, mass in [(Q(".575"), Q(".843")), (Q("1.114"), Q(".157"))]:
                score += (
                    mass
                    * L
                    * prod(value(name, len(ids), t) for name, ids in layout)
                    / (value("p", 3, t) * (L * t) ** 2)
                )
            if score > best:
                best = score
                winner = layout
        self.assertGreater(best, 0)
        self.assertLess(best, Q(".999"), (winner, float(best)))

    def test_two_components(self):
        for i, j in combinations_with_replacement(range(2, 6), 2):
            k = (i == 3) + (j == 3)
            h, b, c = [(607, 374, 0), (547, 0, 440), (533, 171, 289)][k]
            V = P[i] * P[j]
            Z = x * x * P[i - 2] * P[j - 2]
            U = x * x * (w if i == 3 else P[i - 2]) * (w if j == 3 else P[j - 2])
            self.assertTrue(
                (
                    L * (h * w * (V - Z) + b * R**4 * Z + c * R ** (4 + k) * U)
                    - 1000 * w * V
                ).certified(),
                (i, j),
            )
            self.assertLessEqual(
                (h * D if k < 2 else h) + (b + c) * Q("1.001") ** (2 - k), 1000
            )
        for n in range(2, 16):
            self.assertLessEqual(prices[n - 2], Q("1.001") * prices[n])
        self.assertLessEqual(
            max(prices[14], prices[15], Q("1.016") * (1 + Q(".61") ** 19)),
            Q("1.001") * Q("1.016") * (1 - Q(".61") ** 18),
        )
        self.assertTrue(
            (
                L
                * (
                    52645 * R**2 * one
                    + 18895 * B * u * R
                    + 28210 * w * B * R**2
                    + 250 * x * u * u
                )
                - 100000 * w * u * u
            ).certified()
        )
