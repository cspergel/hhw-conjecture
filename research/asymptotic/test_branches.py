"""Exact comparisons for BRANCHES.md."""

from fractions import Fraction as Q
import unittest
from test_path_chains import rows as paths
from test_path_chains import R, L, x, y, u, one

rows = [
    (4871000, 5688400, 11713560),
    (4118175, 6141851, 12028971),
    (4118175, 6141851, 12880149),
    (3743754, 6376045, 13117055),
    (3743754, 6376045, 13509477),
    (3533005, 6516752, 13625164),
    (3533005, 6516752, 13796599),
    (3422747, 6596719, 13846919),
    (3422747, 6596719, 13921117),
    (3371696, 6635685, 13944643),
    (3371696, 6635685, 13978787),
    (3350104, 6652659, 13992540),
    (3350104, 6652659, 14010848),
    (3337240, 6663796, 14021173),
    (3337240, 6663796, 14033332),
    (3334301, 6666094, 14042410),
    (3334301, 6666094, 14052200),
    (3333082, 6667076, 14060804),
    (3333082, 6667076, 14069666),
    (3332583, 6667487, 14078064),
    (3332583, 6667487, 14086542),
    (3332381, 6667657, 14094828),
    (3332381, 6667657, 14103125),
    (3332300, 6667726, 14111332),
    (3332300, 6667726, 14119524),
    (3332268, 6667754, 14127664),
    (3332268, 6667754, 14135779),
    (3332255, 6667765, 14143855),
    (3332255, 6667765, 14151903),
    (3332250, 6667770, 14159918),
    (3332250, 6667770, 14167902),
    (3332248, 6667772, 14175854),
    (3332248, 6667772, 14183775),
]


def tail(n):
    return Q("1.42") * (1 - Q(".82") ** n / 2)


class Branches(unittest.TestCase):
    def test_pendant(self):
        P = [one, u]
        for j in range(2, 36):
            P.append(x * (P[-1] + P[-2]))
        scale = 10**7
        T = [Q(1)] + [Q(t, scale) for b, c, t in rows] + [tail(34)]
        for n, (b, c, _) in enumerate(rows, 1):
            with self.subTest(n=n):
                self.assertLessEqual(b * T[max(n - 2, 0)] + c * T[n + 1], scale * T[n])
                self.assertTrue(Q("1.017") <= T[n] <= Q("1.42"))
                for k in [n, n + 1]:
                    miss = x * P[k - 2] if k >= 2 else one
                    self.assertTrue(
                        (
                            b * R ** (1 if n == 1 else 2) * miss
                            + Q(c, R) * P[k + 1]
                            - scale * y * P[k]
                        ).certified(),
                        k,
                    )
        for n in [32, 33]:
            self.assertLessEqual(T[n], tail(n))
        r = Q(".82")
        self.assertLess(4 * 34 * (Q(".61") / r) ** 34, (1 / r**2 + 2 * r - 3) / 6)
        self.assertLess(35 * Q(".61"), 34 * r)

    def test_envelope(self):
        E = Q("1.011994")
        D = Q("1.017")
        v = [Q(1)] * 16
        for n, _, _, d in paths:
            v[n] = Q(d, 10**6)
        for n in range(1, 16):
            for i in range(n):
                self.assertLessEqual(v[i] * v[n - 1 - i], R * v[n])
                if i:
                    self.assertLessEqual(v[n], E * v[i] * v[n - i])
        self.assertEqual(v[7], E * v[1] * v[6])
        low = Q("1.016") * (1 - Q(".61") ** 18)
        high = Q("1.016") * (1 + Q(".61") ** 19)
        self.assertTrue(D**2 < R * low and high < D < R)
        self.assertLess(high, E * min(min(v[8:]), low))
        self.assertLess(1 + E, L)

    def test_interior(self):
        E = Q("1.011994")
        h, b = Q(".63856"), Q(".33550")
        A = h * u - y
        self.assertTrue(A.certified())
        self.assertTrue(
            (A * (x * (u + one) * (u + one) + u * u) + (b - h) * u * u).certified()
        )
        self.assertLess(b + h * R * E, Q(".997"))
