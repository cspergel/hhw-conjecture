"""Checks for MIXED_LINK_BARRIER.md."""
from fractions import Fraction as Q
from unittest import TestCase

from test_branch_networks import BMAX, overlap
from test_double_arms import P0


class MixedLinkBarrier(TestCase):
    def test_conservation_identity(self):
        for high, low in ((Q(1210), Q(0)), (Q(1000), Q(1000)), (Q(1100), Q(300))):
            create = (low - 1000, high - 1000)
            discharge = (-low, 2000 - 2 * BMAX - high)
            self.assertEqual(create[0] + discharge[0], -1000)
            self.assertEqual(create[1] + discharge[1], 1000 - 2 * BMAX)

    def test_optimized_triple(self):
        miss_12 = (1900, 3 * BMAX - 1324)
        miss_21 = (1370, 3 * BMAX - 1259)
        self.assertTrue(overlap((-1000, 210), miss_12))
        self.assertTrue(overlap((-1000, 210), miss_21))
        self.assertGreater(Q(1000, 1210), Q(1900, 2306))
        q = 1 - P0
        self.assertGreater((1 - q**3) ** 1000 * 2**1210, 1)
        self.assertGreater(2000 - 2 * BMAX - 1210, 0)

    def test_four_link_boundary(self):
        # Two-triple path boundary (-.647 high), plus three free goods.
        miss_high = -647 + 3 * BMAX
        self.assertGreater(miss_high, 0)
        # If H>1, the creation hit is positive too.
        for high in (1001, 1100, 1388):
            self.assertGreater(high - 1000, 0)
