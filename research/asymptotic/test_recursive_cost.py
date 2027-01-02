"""Rational checks for RECURSIVE_COST.md."""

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
T = Q("7.25") * power(y, 4)


def P(k):
    return power(u, k) - one


def split(a, b, c, V, Z):
    return a * Z + L * (b * x * (V + Z) + c * V) - y * (V + Z)


def base_checks():
    yield "singleton", L * (2 * one + x) - 3 * w
    yield (
        "book identity",
        L * (one + L * x * w) - 2 * w * w - L * power(one - L * y * y, 2),
    )
    yield "T anchor", L * L * x * (one + w * w) - 2 * T
    yield "triple", L * (one + 3 * T) - 4 * w * w * w
    yield "four", L * P(4) - power(w, 4)
    yield "U", L * L * x * w - T
    yield "convert triple", Q("1.5") * P(3) - R**3 * T
    yield "convert fresh", Q("1.14") * u - R * w
    for k in [2, 3, 4]:
        V = x * power(u, k - 1)
        yield ("packet split", k), split(0, Q(".064"), Q(".855"), V, P(k) - V)
        yield ("packet anchor", k), L * L * V - R ** (k - 1) * P(k)
        yield ("one quarter", k), 4 * V - P(k)
    a = Q(".46105")
    for j in (1, 2):
        for V, Z in [(one, 0 * one), (P(j), one)]:
            if j == 1:
                yield "generic singleton", split(a, Q(1, 3), a / L, V, Z)
            else:
                yield "two old singleton", split(Q(".358"), Q(".076"), Q(".566"), V, Z)
            yield "anchor", Q(".544") * Z + Q(".829") * w * V - y * (V + Z)
    for f in [2, 3]:
        a, b = (Q(".25"), Q(".75")) if f == 2 else (Q(".15"), Q(".85"))
        W = power(w, f)
        yield "sat forced", L * L * b * power(u, f - 1) - R ** (f - 1) * W
        yield "sat", L * a * R**f * one + L * L * b * P(f) - R ** (f - 1) * W * u


# cutoff number of old labels, fresh count, miss and hit coefficients in thousandths
raw = [
    (1, 1, 488, 570),
    (2, 1, 393, 618),
    (3, 1, 340, 630),
    (1, 2, 325, 778),
    (2, 2, 223, 777),
    (1, 3, 101, 945),
    (2, 3, 40, 900),
]


def raw_checks():
    for j, f, a, b in raw:
        U = power(u, j)
        W = power(w, f)
        yield (j, f, "forced"), L * b * power(u, f) - 1000 * R**f * W
        yield (
            (j, f, "ordinary"),
            L * (a * R ** (j + f) * one + b * P(j + f)) - 1000 * R**f * U * W,
        )


def second_checks():
    for e, h, a, b, c in [
        (1, 0, 440, 375, 185),
        (0, 2, 370, 580, 50),
        (1, 1, 400, 480, 120),
        (0, 1, 402, 467, 145),
        (0, 3, 430, 570, 0),
    ]:
        for F in fam(e + 1):
            U = sum((power(x, i.bit_count()) for i in F), 0 * one)
            G = sum((power(x, i.bit_count()) for i in F if not i & 1), 0 * one)
            V = x if 1 in F else 0 * one
            hit = (u * U - G) * power(u, h) - V
            W = power(w, h)
            yield (
                (e, h, F),
                a * R ** (2 + h) * G * W
                + L * b * hit
                + L * c * R ** (e + h + 2) * V
                - 1000 * R ** (1 + h) * U * y * W,
            )


def graph_checks():
    for V, Z in [(one, 0 * one), (x * u, x)]:
        yield "leaf", split(0, Q(".32") / L, Q("1.062") / L, V, Z)
    for V, Z in [(one, 0 * one), (x * (u + one), u)]:
        yield "degree two", split(Q(".318"), Q(".154") / L, Q("1.2016") / L, V, Z)


def inventory(vertices, edges):
    d = {v: sum(v in e for e in edges) for v in vertices}
    return sum(
        int(d[v] == 0 or any(v in e and len(e) > 2 for e in edges))
        + 4 * max(0, d[v] - 2)
        for v in vertices
    )


def check_changes(vertices, edges, a):
    d = {v: sum(v in e for e in edges) for v in vertices}
    adj = {v for v in vertices - {a} if {a, v} in edges}
    old = inventory(vertices, edges)
    hit = inventory(vertices - {a}, [e for e in edges if a not in e]) - old
    miss = (
        inventory(vertices - {a} - adj, [e - {a} for e in edges if e.isdisjoint(adj)])
        - old
    )
    if any(d[v] == 1 for v in adj):
        return hit <= 2
    if d[a] >= 3 or any(d[v] >= 3 for v in adj):
        return hit <= -4 and miss <= 0
    if adj:
        return hit <= 0 and miss <= 2
    return max(hit, miss) <= -1


class Cost(unittest.TestCase):
    def test_polynomials(self):
        for fn in [base_checks, raw_checks, second_checks, graph_checks]:
            for tag, poly in fn():
                self.assertTrue(poly.certified(), tag)

    def test_costs(self):
        a = Q(".46105")
        self.assertLessEqual(a * (1 + 1 / L) / R + Q(1, 3), 1)
        self.assertLessEqual(a + Q(1, 3) + a / L / R**4, 1)
        self.assertLessEqual((Q(".32") + Q("1.062") * R**2) / L, 1)
        self.assertLessEqual(Q(".318") * R**2 + Q("1.3556") / L, 1)
        self.assertLessEqual(Q(".064") + Q(".855") * R**3, 1)
        self.assertLessEqual(Q(".544") + Q(".829") / L, 1)
        self.assertLessEqual(Q(".402") + Q(".467") * 2 / L + Q(".145"), 1)
        self.assertLessEqual(1 + R**3, L)
        self.assertLessEqual(R**20, L * (1 - Q(3, 4) ** 5))
        self.assertLessEqual(R**4, Q("1.5"))
        self.assertLessEqual(2 * Q("1.5") ** 4 * Q("1.14") ** 3 / L, 8)
        self.assertLessEqual(Q("1.5") ** 5 / (L * (1 - Q(3, 4) ** 5)), 8)
        self.assertLessEqual(2, L)

    def test_hypergraphs(self):
        from itertools import combinations

        for n, sizes in [(4, (2, 3, 4)), (5, (2,))]:
            vertices = set(range(n))
            possible = [set(e) for k in sizes for e in combinations(vertices, k)]
            for mask in range(1 << len(possible)):
                edges = [e for i, e in enumerate(possible) if mask >> i & 1]
                for a in vertices:
                    self.assertTrue(check_changes(vertices, edges, a), (a, edges))


if __name__ == "__main__":
    unittest.main()
