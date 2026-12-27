"""Checks for the unreviewed branching-network prices."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase

from test_double_arms import P0, arm_values


BMAX = 306  # thousandths, a rigorous upper endpoint for B


def arm_mass(p, lengths):
    """Mass of one positive triple with the listed independent arms."""
    q = 1 - p
    arms = arm_values(p, max(lengths, default=0))
    total = Q(0)
    for bits in product((0, 1), repeat=3):
        if not any(bits):
            continue
        term = Q(1)
        for bit in bits:
            term *= p if bit else q
        for length, bit in zip(lengths, bits):
            term *= arms[length][bit]
        total += term
    return total


def overlap(hit, miss):
    """Two affine endpoint lines cover z in [0,1]."""
    hit_low, hit_high = map(Q, hit)
    miss_low, miss_high = map(Q, miss)
    assert hit_low <= 0 <= hit_high
    assert miss_high <= 0 <= miss_low
    hit_root = -hit_low / (hit_high - hit_low)
    miss_root = miss_low / (miss_low - miss_high)
    return hit_root >= miss_root


def labelled_mass(triples, edges):
    n = max((x for edge in edges for x in edge), default=-1) + 1
    n = max(n, max((max(t) for t in triples), default=-1) + 1)
    clauses = [sum(1 << x for x in t) for t in triples]
    clauses += [(1 << x) | (1 << y) for x, y in edges]
    weights = [P0**k * (1 - P0) ** (n - k) for k in range(n + 1)]
    return sum(
        weights[state.bit_count()]
        for state in range(1 << n)
        if all(state & clause for clause in clauses)
    )


class BranchNetworks(TestCase):
    def test_local_arm_masses(self):
        # Convex recurrence reduces each positive arm length to 1 or 2.
        for count in range(4):
            constant = 1736 if count == 3 else 1324
            choices = product((1, 2), repeat=count)
            for lengths in choices:
                high = 1000 * sum(lengths) + constant
                self.assertGreater(
                    arm_mass(P0, lengths) ** 1000 * 2**high,
                    1,
                    lengths,
                )

    def test_recurrence_grid(self):
        # Falsification grid beyond the finite proof bases.
        p = (3 - 5**Q(1, 2)) / 4
        for count in (1, 2, 3):
            constant = Q(1736 if count == 3 else 1324, 1000)
            for lengths in product(range(1, 9), repeat=count):
                slack = arm_mass(p, lengths) * 2 ** (sum(lengths) + constant)
                self.assertGreater(slack, 1, lengths)

    def test_exact_branch_intervals(self):
        self.assertTrue(overlap((-670, 412), (900, 2 * BMAX - 1324)))
        self.assertTrue(overlap((-740, 824), (800, 2 * BMAX - 1648)))
        # Both triples disappear: ordinary path or cycle boundary cases.
        self.assertTrue(overlap((-740, 824), (370, 2 * BMAX - 1259)))
        self.assertTrue(overlap((-740, 824), (800, 2 * BMAX - 1508)))
        # The smaller .025b correction fails in the cycle boundary case.
        self.assertFalse(overlap((-650, 824), (800, 2 * BMAX - 1508)))
        # With no correction even the generic second line fails.
        self.assertFalse(overlap((-600, 824), (800, 2 * BMAX - 1648)))

    def test_fallback_ceilings(self):
        self.assertLessEqual(1388 + 2 * 389 - 1324, 844)
        self.assertLessEqual(1388 - 1000, 844)  # ordinary pendant leaf
        self.assertLessEqual(1388 - 1000 - 412, 0)  # branch disappears
        self.assertLessEqual(-400 + 70, 0)  # same move at low endpoint

    def test_three_arm_price_transitions(self):
        # W_m extension and an ordinary leaf hit.
        for m in range(3, 20):
            high = 1000 * m + 1736
            low = 400 * m - 200
            self.assertEqual((1000 * (m + 1) + 1736) - high - 1000, 0)
            self.assertEqual((400 * (m + 1) - 200) - low - 1000, -600)
            self.assertLessEqual(
                2388 + (1000 * (m - 1) + 1736) - high - 1000,
                388,
            )
            self.assertLessEqual(
                1000 + (400 * (m - 1) - 200) - low - 1000,
                -400,
            )
        # If a unit arm disappears, the residual two-arm price is cheaper.
        m = 3
        self.assertLessEqual(
            2388 + (1000 * (m - 1) + 1324) - (1000 * m + 1736) - 1000,
            0,
        )
        self.assertEqual(
            1000 + (400 * (m - 1) + 200) - (400 * m - 200) - 1000,
            0,
        )

    def test_labelled_examples(self):
        examples = []

        # W: one triple with three pendant pair edges.
        examples.append(([(0, 1, 2)], [(0, 3), (1, 4), (2, 5)], 3, 1, 1))

        # Dumbbell: two triples, two pendants at each, one joining edge.
        examples.append(
            (
                [(0, 1, 2), (3, 4, 5)],
                [(2, 5), (0, 6), (1, 7), (3, 8), (4, 9)],
                5,
                2,
                2,
            )
        )

        # Three-triple saturated path with an extra central pendant.
        examples.append(
            (
                [(0, 1, 2), (3, 4, 5), (6, 7, 8)],
                [
                    (0, 3),
                    (1, 6),
                    (4, 9),
                    (5, 10),
                    (7, 11),
                    (8, 12),
                    (2, 13),
                ],
                7,
                3,
                3,
            )
        )

        # K4 skeleton, using all three positions of each triple.
        triples = [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(4)]
        ports = [[0, 1, 2], [3, 4, 5], [6, 7, 8], [9, 10, 11]]
        used = [0] * 4
        edges = []
        for i in range(4):
            for j in range(i + 1, 4):
                edges.append((ports[i][used[i]], ports[j][used[j]]))
                used[i] += 1
                used[j] += 1
        examples.append((triples, edges, 6, 4, 4))

        # A two-edge loop at one triple plus a pendant at its third port.
        examples.append(
            (
                [(0, 1, 2)],
                [(0, 3), (3, 1), (2, 4)],
                3,
                1,
                1,
            )
        )

        # The same loop inside a two-triple branching component.
        examples.append(
            (
                [(0, 1, 2), (3, 4, 5)],
                [(0, 6), (6, 1), (2, 3), (4, 7), (5, 8)],
                5,
                2,
                2,
            )
        )

        for triples, edges, m, h, branches in examples:
            high = 1000 * m + 1324 * h + 412 * branches
            self.assertGreater(
                labelled_mass(triples, edges) ** 1000 * 2**high,
                1,
                (m, h, branches),
            )

        # The dumbbell genuinely defeats the branch-free high price.
        triples, edges, m, h, _ = examples[1]
        self.assertLess(
            labelled_mass(triples, edges) ** 1000 * 2 ** (1000 * m + 1324 * h),
            1,
        )
