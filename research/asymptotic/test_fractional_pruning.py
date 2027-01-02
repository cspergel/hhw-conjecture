"""Exact checks for FRACTIONAL_PRUNING.md. No floating-point comparisons."""

from fractions import Fraction as Q
import unittest
from test_support_packing import pair_bounds, margins
from test_delayed_contacts import x, u, w, one, power

# j, m, three weights in 1/100000, two caps in 1/1000
split_rows = [
    (2, 0, 34050, 7420, 52400, 550, 550),
    (2, 0, 31280, 6070, 56790, 980, 500),
    (2, 0, 33750, 7220, 53100, 600, 540),
    (1, 1, 31800, 7700, 60080, 503, 503),
    (1, 0, 45500, 35830, 22750, 465, 465),
]

# j, h, miss and hit weights, hit cap (all in 1/1000), retain free slots
binary_rows = [
    (1, 1, 544, 829, 550, True),
    (2, 1, 485, 710, 720, True),
    (1, 1, 476, 581, 900, False),
    (2, 1, 401, 613, 975, False),
    (1, 2, 295, 736, 950, False),
]


class Comparisons(unittest.TestCase):
    def test_split(self):
        for j, m, a, b, c, s, t in split_rows:
            self.assertLessEqual(1000 * a + 2 * b * s + 2 * c * t, 100000000)
            for T, R in pair_bounds(m):
                V = margins(j, T, R)
                poly = (
                    2 * a * R + 4 * b * x * (V + R) + 4 * c * V - 100000 * w * (V + R)
                )
                self.assertTrue(poly.certified(), (j, m, s, t))

    def test_binary(self):
        for j, h, a, b, C, retain in binary_rows:
            self.assertLessEqual(1000 * a + b * C, 1000000)
            U = power(u, j)
            W = power(w, h)
            H = W if retain else power(u, h)
            R = 0 * one if retain else H - one
            self.assertTrue((2 * b * H - 1000 * W).certified())
            self.assertTrue(
                (2 * a * one + 2 * b * (H * (U - one) + R) - 1000 * W * U).certified()
            )

    def test_contact(self):
        for p, g, k in [
            (".61322", "1.08525", 2),
            (".63870", "1.01196", 4),
            (".33966", "1.01780", 4),
            (".64459", "1.00911", 5),
        ]:
            r = min(Q(p), 1 - Q(p))
            self.assertLessEqual(Q(g) * (1 - r / 2**k), 1)
        self.assertLessEqual(Q(".693") + Q(".307") * Q("1.0177") * (1 - Q(1, 32)), 1)


# Subtree triples (query mask, positive, negative); integer leaves give
# the last five bits. Bit 2 is the satellite. The other four high bits
# have already been tested and exactly two of them are defective.
exceptional = (9, (1, (6, (2, 3, 5), (8, 9, 17)), (2, 10, 12)), (2, (4, 6, 18), 20))


def restricted(words, node):
    """Return height after contracting all forced answers, checking every leaf."""
    if not words:
        return -1
    if isinstance(node, int):
        assert len(words) == 1 and (words[0] & 31) == node
        return 0
    q, yes, no = node
    a = restricted([v for v in words if v & q], yes)
    b = restricted([v for v in words if not v & q], no)
    return int(min(a, b) >= 0) + max(a, b)


def ordinary(words, pools):
    if len(words) <= 1:
        return 0 if words else -1
    assert pools
    q, *rest = pools
    a = ordinary([v for v in words if v & q], rest)
    b = ordinary([v for v in words if not v & q], rest)
    return int(min(a, b) >= 0) + max(a, b)


def controls(words, i=5):
    if not words:
        return -1, Q(0)
    if i == 9:
        if words[0] >> 5 in (3, 5):
            return restricted(words, exceptional), Q(1)
        return ordinary(words, [4, 1, 2, 8]), Q(1, 2)
    a, p = controls([v for v in words if v & (1 << i)], i + 1)
    b, q = controls([v for v in words if not v & (1 << i)], i + 1)
    return int(min(a, b) >= 0) + max(a, b), (p + q) / 2


class Example(unittest.TestCase):
    def test_exception(self):
        words = [v for v in range(512) if v.bit_count() == 4]
        self.assertEqual(len(words), 126)
        hit = [v for v in words if v & 7]
        self.assertEqual(len(hit), 111)
        self.assertLessEqual(
            ordinary([v for v in words if not v & 7], [8, 16, 32, 64, 128]), 5
        )
        self.assertEqual(controls(hit)[0], 8)
        for bit in [0, 4]:
            height, mass = controls([v for v in hit if v & 4 == bit])
            self.assertLessEqual(mass, Q(17, 32))
            if not bit:
                self.assertEqual(height, 8)
                self.assertEqual(mass, Q(17, 32))


if __name__ == "__main__":
    unittest.main()
