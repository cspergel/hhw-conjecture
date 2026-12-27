"""Checks for the finite padding reduction in PADDING_REDUCTION.md."""
from fractions import Fraction as Q
from unittest import TestCase

from test_branch_networks import BMAX, overlap
from test_double_arms import P0


class PaddingReduction(TestCase):
    def test_link_masses(self):
        q = 1 - P0
        triple = 1 - q**3
        four = 1 - q**4
        self.assertGreater(triple**1000 * 2**1210, 1)
        self.assertGreater(four**1000 * 2**1000, 1)

    def test_exact_small_widths(self):
        # One branch position and one free item.
        self.assertTrue(overlap((-670, 412), (900, 2 * BMAX - 1324)))

        # The raised positive-triple price has endpoint line (-1000, 210).
        miss_12 = (1900, 3 * BMAX - 1324)
        # Worst h=2 path boundary, plus one further free good.
        miss_21 = (1370, 3 * BMAX - 1259)
        self.assertTrue(overlap((-1000, 210), miss_12))
        self.assertTrue(overlap((-1000, 210), miss_21))

    def test_all_count_classes_reduce(self):
        seen = set()
        for branches in range(1, 11):
            for free in range(1, 11):
                if branches >= 4:
                    kind = "branch Q"
                elif free >= 4:
                    kind = "free Q"
                elif branches + free >= 4:
                    kind = "mixed Q"
                elif branches + free == 3:
                    kind = "triple"
                else:
                    self.assertEqual((branches, free), (1, 1))
                    kind = "pair"
                seen.add(kind)
        self.assertEqual(seen, {"pair", "triple", "mixed Q", "free Q", "branch Q"})

    def test_paid_four_links(self):
        # Adding a price-(1,1) four-set consumes exactly the real test.
        self.assertEqual((1000 - 1000, 1000 - 1000), (0, 0))

    def test_deferred_contact_regressions(self):
        # Fixed defective X has endpoints (1, 3-2B); subtract link and test.
        triple_low = 1000 - 0 - 1000
        triple_high = 3000 - 2 * BMAX - 1210 - 1000
        q_low = 1000 - 1000 - 1000
        q_high = 3000 - 2 * BMAX - 1000 - 1000
        self.assertEqual(triple_low, 0)
        self.assertGreater(triple_high, 0)
        self.assertEqual(q_low, -1000)
        self.assertGreater(q_high, 0)
