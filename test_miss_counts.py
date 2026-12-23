"""Independent counts and query labels for EDGE_MISSES.md."""
from math import comb
from unittest import TestCase

root = (7, 28, 224, 1792, 14336, 114688)


def count(n, d, rows):
    # Inclusion-exclusion over failed positive clauses.
    terms = [(0, 1)]
    for row in rows:
        terms += [(used | row, -sign) for used, sign in terms]
    return sum(sign * comb(n - used.bit_count(), d) for used, sign in terms)


class Seventh(TestCase):
    def test_counts(self):
        reduced = tuple(x & ~393217 for x in root)
        path = reduced + (1572872,)
        end = tuple(x & ~6815744 for x in path)
        self.assertEqual(count(23, 8, reduced), 40905)
        self.assertEqual(count(23, 8, path), 23436)
        self.assertEqual(count(20, 8, end), 10368)
        self.assertEqual(count(22, 8, root), 39555)
        self.assertEqual(count(26, 8, root + (1966080,)), 47250)
        self.assertEqual(count(19, 7, root[:2] + root[3:]), 10260)

    def test_four_hit_types(self):
        rows = root + (1966080,)
        masks = [65011712, 14811136, 6291488, 14680096, 131104, 2228256,
                 288, 14680065, 131073, 2228225, 33, 2097161, 6291465,
                 131081, 3, 2097155, 11]
        types = '5 G3 C2 C3 CG0 CG1 CD0 A3 AG0 AG1 AC0 AB1 AB2 ABG0 Aa0 Aa1 AaB0'
        for q, label in zip(masks, types.split(), strict=True):
            self.assertFalse(q & 4)
            word = ''.join(name[:(q & x).bit_count()] for x, name in
                           zip(rows, ('Aa','Bb','C','D','E','F','G')))
            self.assertEqual(word + str((q >> 21).bit_count()), label)
            miss = count(26-q.bit_count(), 8, [x & ~q for x in rows])
            self.assertTrue(47250-32768 <= miss <= 32768)

    def test_seven_exclusions(self):
        rows = root + (1966080,)
        for q, expected in [(-65011712, 22140), (-3, 23922), (-2097161, 23274),
                            (11, 27054), (131081, 28377), (288, 28830),
                            (2228256, 29214), (2097155, 27054)]:
            miss = count(26-abs(q).bit_count(), 8, [x & ~abs(q) for x in rows])
            self.assertEqual(miss if q < 0 else 47250-miss, expected)
