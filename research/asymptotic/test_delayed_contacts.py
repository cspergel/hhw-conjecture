"""Exact checks for DELAYED_CONTACTS.md."""

from fractions import Fraction as Q
from itertools import combinations_with_replacement
from functools import lru_cache
import unittest
from test_private_service import fam
from test_rational_pairs import Poly, power

one = Poly({0: 1})
z = Poly({1: 1})
x = Poly({30: 1})
w = Poly({10: 2})
u = one + x

# old, fresh, p, a, b, k, low, fallback
table = [
    (1, 1, ".541", ".925", "1.464", 33, 3, "1.14"),
    (2, 1, ".587", ".852", "1.554", 31, 1, "1.037"),
    (1, 2, ".676", ".897", "2.7746", 32, 2, "1.048"),
    (0, 3, "1", "1", "1", 39, 0, "1"),
    (1, 1, "1", ".899", "1.786", 40, 0, "1"),
]


def prices(i):
    j, f, p, a, b, k, d, c = table[i]
    if i == 3:
        return 0, 3, Q(1), one, Q("6.062867") * power(z, 39), 0, Q(1)
    return j, f, Q(p), Q(a) * power(w, f), Q(b) * power(z, k), d, Q(c)


def simple():
    for i in range(3):
        j, f, p, H, B, d, c = prices(i)
        V = (power(u, j) - one) * H + B
        yield (i, "opening"), 2 * (p * V + (1 - p) * one) - power(u, j) * power(w, f)
        yield (i, "forced"), 2 * p * H - power(w, f)
        for g in [c * one, Q("1.079775") ** d * power(z, d)]:
            yield (i, "release"), g * (power(u, j + f) - one) - V
            yield (i, "forced release"), g * power(u, f) - H


# A status records which blocks contain an old defective.
@lru_cache(None)
def terms(groups, h, e):
    rows = []
    for mask in range(1 << len(groups)):
        R, T, M = power(w, h) * power(u, e), power(u, h + e), one
        for pos, (i, r) in enumerate(groups):
            j, f, _, H, B, _, _ = prices(i)
            if mask >> pos & 1:
                X = power(u, j) - one
                R = R * X * H
                T = T * X * power(u, f)
                M = M * X * power(u, max(0, f - r))
            else:
                R = R * B
                T = T * (power(u, f) - one)
                M = M * (power(u, max(0, f - r)) - one)
        rows.append((R, T, M))
    return rows


def pieces(groups, h, e):
    # clear possible denominator when r>f
    L = power(u, sum(max(0, r - table[i][1]) for i, r in groups))
    for R, T, M in terms(groups, h, e):
        yield R * L, T * L, M


def cases():
    for n in range(1, 5):
        for types in combinations_with_replacement(range(5), n):
            plain = tuple((i, 1) for i in types)
            yield plain, 4 - n, 0, True
            for h in range(4 - n):
                yield plain, h, 3 - n - h, False
            if n <= 2:
                for a, i in enumerate(types):
                    if i in (0, 4):
                        continue
                    double = tuple(
                        (k, 1 + int(pos == a)) for pos, k in enumerate(types)
                    )
                    for h in range(3 - n):
                        yield double, h, 2 - n - h, False


def verify(groups, h, e, q):
    pol = [2 * (q * T - (2 * q - 1) * M) - R for R, T, M in pieces(groups, h, e)]
    for F in fam(len(groups)):
        yield sum((pol[i] for i in F), Poly())


def pairs():
    for i in range(3):
        for j in range(i, 5):
            g = ((i, 1), (j, 1))
            q = Q(".75" if j == 4 else ".72")
            for poly in verify(g, 0, 0, q):
                yield (i, j), poly
    for i in (1, 2):
        j, f, p, H, B, d, c = prices(i)
        yield (
            (i, "unrestricted"),
            2 * (Q(".566") * (power(u, 3) - one) - Q(".132") * x)
            - B
            - (power(u, j) - one) * H,
        )
        R, T, M = list(pieces(((i, 2),), 0, 0))[1]
        yield (i, "double"), 2 * (Q(".566") * T - Q(".132") * M) - R


def rotated():
    for i in range(3):
        j, f, p, H, B, d, c = prices(i)
        S = x * H
        T = S + B
        R = Q(".899") * T + Q(".893") * S
        for p, g in [
            (Q(".56"), Q("1.259921") * power(z, 5)),
            (Q(".627"), Q("1.079775") ** 2 * power(z, 2)),
            (Q(".673"), Q("1.0821") * one),
        ]:
            yield (i, p), 2 * g * (p * (x * T + S) + (1 - p) * T) - R * w
        q = Q(".742")
        yield (
            (i, "fresh"),
            2 * ((q * (u * u - one) + (1 - q) * one) * T + q * S * u) - R * w * w,
        )


def narrow():
    # singleton, one old, one fresh
    for i, spec in enumerate(
        [
            [(3, ".58"), (1, ".61"), (2, ".64")],
            [(1, ".5"), (1, ".63"), (1, ".74")],
            [(2, ".5"), (1, ".58"), (2, ".62")],
        ]
    ):
        for (h, e), (n, p) in zip(((0, 0), (0, 1), (1, 0)), spec):
            for g in [power(Q("1.079775") * z, n), Q("1.04") ** n * one]:
                for s in (0, 1):
                    R, T, M = list(pieces(((i, 1),), h, e))[1]
                    if not s:
                        A, B, C = list(pieces(((i, 1),), h, e))[0]
                        R, T, M = R + A, T + B, M + C
                    q = Q(p)
                    yield (i, h, e, s, n), 2 * g * (q * T - (2 * q - 1) * M) - R


def d5tests():
    B = u * u - one
    P = u * u * u - one
    Z = x * x * (3 * one + x) * u
    H = x * P * u + x * x * u * u
    for V, G, t in [(Z, x * B, 73), (H, Z, 75)]:
        scale = Q("12.699232")
        if t == 73:
            scale = Q("7.966")
        assert scale**30 >= Q(".273" if t == 73 else ".396851") ** 30 * 4**t
        for i in range(3):
            vals = [
                2 * (V * T - G * M) - scale * power(z, t) * R
                for R, T, M in pieces(((i, 1),), 0, 0)
            ]
            yield (t, i, 1), vals[1]
            yield (t, i, 0), vals[0] + vals[1]


def wide():
    for g, h, e, d in cases():
        if min(g)[0] >= 3:
            continue
        q = (
            Q(1)
            if d
            else Q(
                (".65", ".72", ".8")[h]
                if len(g) == 1
                else (".8" if len(g) == 2 else ".85")
            )
        )
        for index, poly in enumerate(verify(g, h, e, q)):
            yield (g, h, e, index), poly


def on_old(i, h, e, p):
    j, f, _, H, B, _, _ = prices(i)
    _, _, _, A, D, _, _ = prices(0)
    for F in fam(j + e):
        R, T, M = Poly(), Poly(), Poly()
        for bits in F:
            X = power(x, bits.bit_count())
            positive = bits % (1 << j)
            R += X * (H if positive else B) * power(w, h)
            allowed = power(u, f) - (Poly() if positive else one)
            T += X * allowed * power(u, h)
            if not (bits & 1 or bits >> j):
                T = T - X * allowed
                if i == 1:
                    M += X * (A if positive else D)
                if i == 2:
                    M += X * (2 * x * w if h else D + x * A)
        yield F, 2 * (p * T + (1 - p) * M) - R


def j2leaf(e, p):
    _, _, _, H, B, _, _ = prices(2)
    _, _, _, A, D, _, _ = prices(0)
    for F in fam(1 + e):
        R, T, M = Poly(), Poly(), Poly()
        for bits in F:
            X = power(x, bits.bit_count())
            positive = bits & 1
            R += X * (H if positive else B)
            T += X * (u * u)
            if not positive:
                T = T - X
            if not bits >> 1:
                T = T - X * (u if positive else x)
                M += X * (A if positive else D)
        yield F, 2 * (p * T + (1 - p) * M) - R


def turn():
    _, _, _, A, D, _, _ = prices(0)
    for i in range(3):
        j, f, _, H, B, _, _ = prices(i)
        for status in (0, 1):
            U = power(u, f - 1 + (j if status == 0 else 0))
            V = U if status else U - one
            R = H if status else B + (power(u, j) - one) * H
            T = x * U * A + V * D
            if i == 2:
                M = A if status else D + x * A
                yield (i, status), 2 * (Q(".60") * T + Q(".40") * M) - R * w
            else:
                for c in [Q("1.079775") * z, Q("1.04") * one]:
                    yield (i, status), 2 * (Q(".69") * T + Q(".31") * c * V) - R * w
    _, _, _, H, B, _, _ = prices(0)
    yield "M force old", 2 * x * u - B - x * H
    yield "M force old nonzero", 2 * u - H


def other():
    for h, e, p in [(0, 0, ".50"), (0, 1, ".53"), (1, 0, ".65")]:
        yield from on_old(1, h, e, Q(p))
    for h, e, p in [(0, 0, ".51"), (0, 1, ".55"), (1, 0, ".75")]:
        yield from on_old(2, h, e, Q(p))
    yield from j2leaf(0, Q(".30"))


class DelayedTests(unittest.TestCase):
    def test_raw_obstruction(self):
        t = Q(".96")
        v = t**30
        H = Q(".925") * 2 * t**10
        self.assertLess((2 - H) / (2 - 2 * v), Q(".546"))
        self.assertGreater((H + Q("1.464") * t**3 - 2) / (2 * v), Q(".893"))

    def test_terminal_preimages(self):
        # Map zero to one designated old defect and preserve nonzero words.
        for j, f, p, a, b, k, d, c in table[:3]:
            mass = {}
            for mask in range(1 << j):
                lifted = mask or 1
                self.assertEqual(mask & lifted, mask)
                center = 30 * mask.bit_count() + (10 * f if mask else k)
                residual = center - 30 * lifted.bit_count()
                self.assertGreaterEqual(residual, f)
                self.assertLessEqual(residual, 21 * f)
                mass[lifted] = mass.get(lifted, 0) + (Q(a) * 2**f if mask else Q(b))
            self.assertEqual(max(mass.values()), Q(b) + Q(a) * 2**f)

    def test_constants(self):
        self.assertLess(Q("1.079775") ** 30, 10)
        self.assertLess(Q("1.259921") ** 6, 4)
        self.assertGreater(Q("6.062867") ** 10, 4**13)
        self.assertLess(Q("1.04") ** 1000, 2**57)
        self.assertEqual([len(fam(i)) for i in range(1, 5)], [2, 5, 19, 167])
        for i in range(3):
            j, f, p, a, b, k, d, c = table[i]
            self.assertLess((Q(b) + Q(a) * 2**f) ** 5, 2 ** (13 * f))
            self.assertTrue(f <= k - 30 <= 21 * f)

    def test_local(self):
        for fn in [simple, pairs, rotated, narrow, d5tests, turn, other]:
            for tag, poly in fn():
                self.assertTrue(poly.certified(), (fn.__name__, tag))

    def test_wide(self):
        count = 0
        for tag, poly in wide():
            count += 1
            self.assertTrue(poly.certified(), tag)
        self.assertEqual(count, 12320)


if __name__ == "__main__":
    unittest.main()
