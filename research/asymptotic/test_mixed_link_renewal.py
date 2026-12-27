"""Exact checks for MIXED_LINK_RENEWAL.md."""
from unittest import TestCase


class MixedLinkRenewal(TestCase):
    def test_renewal_histories_at_n_equals_3d(self):
        for rounds in range(1, 51):
            base = {"x", "y", "z", "l", "r", "b", "c"}
            fresh = {f"a{i}" for i in range(rounds)}
            padding = {f"g{i}" for i in range(2 * rounds - 1)}
            labels = base | fresh | padding
            defectives = {"y", "r"} | fresh

            constraints = [{"x", "y", "z"}, {"y", "l"}, {"z", "r"}]
            active = constraints.copy()
            tests = 3
            for i in range(rounds):
                ai = f"a{i}"
                mixed_q = {"x", ai, "b", "c"}
                constraints.append(mixed_q)
                active.append(mixed_q)
                tests += 1
                self.assertTrue(mixed_q & defectives)

                singleton = {ai}
                constraints.append(singleton)
                tests += 1
                self.assertTrue(singleton & defectives)
                active.remove(mixed_q)
                self.assertEqual(active, [{"x", "y", "z"}, {"y", "l"}, {"z", "r"}])

            self.assertTrue(all(clause & defectives for clause in constraints))
            self.assertEqual(len(labels), 3 * len(defectives))
            self.assertEqual(tests, 2 * len(defectives) - 1)
            self.assertTrue(padding.isdisjoint(defectives))
