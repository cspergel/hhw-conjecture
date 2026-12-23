"""Rational checks for the conditional estimates in REUSE_CLEAR."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

from test_reuse_match import rows
from test_reuse_witness import law, lo, m, s

price = {2: F(11421, 200000), 8: F(6605, 100000)}


class Clearance(TestCase):
    def test_all_rows(self):
        paid = {(i, j, zeros): F(p, 100000) for i, j, zeros, _, p in rows()}
        for i, j in product((2, 8), repeat=2):
            for zeros in ((0, 1, 4, 5) if i == 2 else (0, 1)):
                extra = zeros.bit_count() * price[i]
                self.assertGreaterEqual(paid.get((i, j, zeros), 0) + extra,
                                        paid[i, j, 0])

    def test_flip_bound(self):
        # All possible local OR restrictions, including exterior winners
        # (omit their clauses). Count only uncleared peers.
        for neg in range(16):
            cases = {frozenset(x for x in law if not x & neg)}
            for mask in range(1, 16):
                cases |= {frozenset(x for x in live if x & mask) for live in cases}
            for live in cases:
                total = sum(law[x] for x in live)
                for peers in (1, 4, 5):
                    miss = sum(law[x] for x in live if not x & peers)
                    self.assertLessEqual(miss, total * s**((peers & ~neg).bit_count()))

    def test_extrema(self):
        c = max(price.values())
        for offset, peak, upper in [(0, 5, F(11495, 100000)),
                                    (1, 20, F(4712, 1000000))]:
            # After division by s**n the forward difference is affine.
            def diff(n):
                return (c*(n+1)-offset)*s - (c*n-offset)
            self.assertLess(diff(1), diff(0))
            self.assertGreater(diff(peak-1), 0)
            self.assertLess(diff(peak), 0)
            self.assertLess((c*peak-offset)*s**peak, upper)
        for j, k in ((2, 2), (8, 1)):
            self.assertLess(m[j]*s**(k+1), lo[j])
            self.assertGreaterEqual(m[j]*s**k, lo[j])
