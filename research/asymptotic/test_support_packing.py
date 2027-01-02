"""Exact polynomial checks for SUPPORT_PACKING.md."""

from fractions import Fraction as Q
import unittest

from test_delayed_contacts import x, u, w, one, power, prices, z

# (number of blockers, number of leaves in one support)
# thresholds for raw M, raw J1, pending M, pending J1
rows = {
    (0, 1): (1, 1, 3, 1),
    (0, 2): (2, 1, 5, 1),
    (1, 1): (2, 1, 5, 2),
    (1, 2): (5, 2, 15, 4),
    (2, 1): (7, 2, 13, 4),
}


def ratios(col):
    yield "forced", one, 0 * one
    for (k, size), values in rows.items():
        m = values[col]
        g, h = [(one, u), (one, u + one), (x, x + u * u)][k]
        base = power(h, size)
        yield (k, size), power(base, m), power(base - power(g, size), m)


def margins(j, T, R):
    return x * T if j == 1 else x * u * T + x * R


def direct(j, T, R, p=Q(".60"), boost=one):
    V = margins(j, T, R)
    return 2 * (p * V * u + R * ((1 - p) * one + p * x)) - w * (V + R) * boost


class Support(unittest.TestCase):
    def test_opening(self):
        for j in [1, 2]:
            for tag, T, R in ratios(j - 1):
                self.assertTrue(direct(j, T, R).certified(), (j, tag))

    def test_satellite(self):
        for j in [1, 2]:
            _, _, _, A, D, _, _ = prices(j - 1)
            for tag, T, R in ratios(j + 1):
                V = margins(j, T, R)
                self.assertTrue((V * (u - A) + R * (x - D)).certified(), (j, tag))
                if j == 1:
                    self.assertTrue(
                        (
                            x * (x * T + R) * A
                            + x * T * D
                            + x * T
                            - w * (V * A + R * D)
                        ).certified(),
                        tag,
                    )


vhi = Q("1.079776") * z
# (service, p at zero, p at full), in thousandths
service = [
    [None, (1, 656, 697), (6, 693, 914), (7, 716, 953), (8, 731, 992)],
    [(0, 634, 634), (6, 667, 867), (7, 695, 930), (8, 715, 978)],
    [(1, 756, 794), (6, 780, 967), (7, 785, 970), (8, 785, 989)],
]


def pair_bounds(m):
    yield one, 0 * one
    yield power(u + one, m), power(u, m)


class Gains(unittest.TestCase):
    def test_price_barrier(self):
        # Columns p, pq, p*rotation, p*raw, pH_i, pD_i, then RHS.
        total = [Q(0)] * 28
        for kind, num, mult in [
            ("fresh forced", 946, 2875),
            ("open", 951, 4529),
            ("open", 952, 35971),
            ("fresh", 952, 18890),
            ("fresh", 953, 25657),
            ("alone", 984, 8678),
            ("alone", 985, 273),
            ("open forced", 1003, 3128),
        ]:
            t = Q(num, 1000)
            X = t**30
            W = 2 * t**10
            U = (1 + X) ** 2
            V = U - 1
            H = [t**i for i in range(8, 30)]
            D = t**31
            if kind == "open forced":
                row = [0, 0, 0, 0] + [-2 * h for h in H] + [0, -W]
            elif kind == "open":
                row = [2, 0, 0, 0] + [-2 * V * h for h in H] + [-2 * D, 2 - W * U]
            elif kind == "alone":
                row = [-2 * V, 2 * (V - X * U), 0, 0] + [V * h for h in H] + [D, 0]
            else:
                if kind == "fresh forced":
                    U = V = 1
                    D = 0
                rot = X * U * Q(".925") * W + V * Q("1.464") * t**33
                raw = X * U * (1 + X) + V * X
                row = (
                    [-2 * V, 0, 2 * (V - rot), 2 * (V - raw)]
                    + [W * V * h for h in H]
                    + [W * D, 0]
                )
            self.assertEqual(len(row), len(total))
            total = [a + mult * b for a, b in zip(total, row)]
        self.assertGreater(min(total[:-1]), 24)
        self.assertLess(total[-1], -26)

    def test_service(self):
        self.assertGreater(Q("1.079776") ** 30, 10)
        for (j, h), spec in zip([(1, 1), (2, 1), (1, 2)], service):
            for m, params in enumerate(spec, 1):
                if not params:
                    continue
                n, a, b = params
                for i, k in [(0, a), (n, b)]:
                    p = Q(k, 1000)
                    for T, R in pair_bounds(m):
                        L = 2 * p * power(u, h) - power(w, h) * power(vhi, i)
                        self.assertTrue(
                            (
                                L * power(u, j - 1) * (x * T + R) - 2 * (2 * p - 1) * R
                            ).certified(),
                            (j, h, m, i),
                        )

    def test_precommit(self):
        for j, m, i, b, c in [
            (2, 0, 0, 358, 76),
            (2, 0, 1, 328, 95),
            (1, 1, 0, 319, 77),
            (1, 2, 0, 270, 125),
            (1, 2, 4, 149, 256),
        ]:
            p, q = Q(b, 1000), Q(c, 1000)
            for T, R in pair_bounds(m):
                V = margins(j, T, R)
                self.assertTrue(
                    (
                        2 * p * R
                        + 4 * q * x * (V + R)
                        + 4 * (1 - p - q) * V
                        - w * (V + R) * power(vhi, i)
                    ).certified(),
                    (j, m, i),
                )

    def test_pruning(self):
        # Query masks on three bits; each of two levels may use any pool.
        # An explicit compression returns heights and the least deletions.
        def audit(tree, words):
            if tree is None:
                return 0, 0, 0
            mask, left, right = tree
            children = []
            for answer, sub in enumerate((left, right)):
                family = [v for v in words if bool(v & mask) == answer]
                if family:
                    children.append(audit(sub, family))
            forced = len(children) == 1
            old = 1 + max(h for h, _, _ in children)
            new = int(not forced) + max(h for _, h, _ in children)
            saved = int(forced) + min(t for _, _, t in children)
            self.assertLessEqual(new + saved, old)
            return old, new, saved

        for family in range(1, 256):
            words = [v for v in range(8) if family >> v & 1]
            for a in range(1, 8):
                for b in range(1, 8):
                    for c in range(1, 8):
                        audit((a, (b, None, None), (c, None, None)), words)
        self.assertEqual(
            audit((1, (2, None, None), (4, None, None)), [0, 2, 1]), (2, 2, 0)
        )

    def test_shared_blockers(self):
        # All increasing families on three leaves and a single shared blocker,
        # filtered to those admitting the specified releases.
        for mask in range(1, 1 << 16):
            words = [v for v in range(16) if mask >> v & 1]
            if any(not (mask >> (v | bit) & 1) for v in words for bit in (1, 2, 4, 8)):
                continue
            if any(
                not (mask >> (v & ~bit) & 1)
                for v in words
                if v & 8
                for bit in (1, 2, 4)
            ):
                continue
            for X in (Q(1, 3), Q(1), Q(3)):
                Z = sum(X ** v.bit_count() for v in words)
                full = sum(X ** v.bit_count() for v in words if v & 7 == 7)
                self.assertLessEqual(full * (2 + X) ** 3, Z * (1 + X) ** 3)


if __name__ == "__main__":
    unittest.main()
