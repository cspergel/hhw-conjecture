"""Exact checks for the two-arm extension in DOUBLE_ARMS.md."""
from fractions import Fraction as Q
from math import sqrt
from unittest import TestCase


P0 = Q(190983, 10**6)


def prices(i, j):
    return (1000 * (i + j) + 1324, 400 * (i + j) + 200)


def arm_values(p, limit):
    """A[m][root], with root 0/1 and m new path vertices."""
    q = 1 - p
    out = [(Q(1), Q(1))]
    for _ in range(limit):
        zero, one = out[-1]
        out.append((p * one, q * zero + p * one))
    return out


def mass(p, i, j):
    q = 1 - p
    a = arm_values(p, max(i, j))
    total = Q(0)
    for x in (0, 1):
        for y in (0, 1):
            for z in (0, 1):
                if x or y or z:
                    prob = (p if x else q) * (p if y else q) * (p if z else q)
                    total += prob * a[i][x] * a[j][y]
    return total


class DoubleArms(TestCase):
    def test_extension_endpoint_cost(self):
        for i in range(1, 20):
            for j in range(1, 20):
                before = prices(i, j)
                after = prices(i + 1, j)
                self.assertEqual(after[0] - before[0] - 1000, 0)
                self.assertEqual(after[1] - before[1] - 1000, -600)

    def test_convex_recurrence(self):
        p = (3 - sqrt(5)) / 4
        q = 1 - p
        self.assertAlmostEqual(2 * p + 4 * p * q, 1.0, places=14)
        a = arm_values(p, 20)
        for root in (0, 1):
            f = [2**m * a[m][root] for m in range(21)]
            for m in range(19):
                self.assertAlmostEqual(
                    f[m + 2], 2 * p * f[m + 1] + 4 * p * q * f[m],
                    places=12,
                )

    def test_four_terminal_bases_exactly(self):
        # The event is increasing and the exact golden p is above P0.
        self.assertGreater((3 - 4 * P0) ** 2, 5)
        for i in (1, 2):
            for j in (1, 2):
                high, _ = prices(i, j)
                self.assertGreater(mass(P0, i, j) ** 1000 * 2**high, 1, (i, j))

    def test_grid_falsification(self):
        p = (3 - sqrt(5)) / 4
        worst = None
        for i in range(1, 61):
            for j in range(1, 61):
                slack = mass(p, i, j) * 2 ** (i + j + 1.324)
                if worst is None or slack < worst[0]:
                    worst = (slack, i, j)
        self.assertGreater(worst[0], 1)
        self.assertEqual(worst[1:], (1, 1))
