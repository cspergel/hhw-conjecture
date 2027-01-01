"""Finite arithmetic and restriction checks for THREE_LEVELS.md."""
from itertools import product, combinations
import unittest


def cap(r):
    return min(2, (r+1)//2)


def listed(r, a, f, F):
    if not a:
        return False
    if r == 0:
        return f <= 3 and (f != 3 or F == 3) and (a >= 2 or f >= 2)
    if r in (1, 3):
        return f <= (5-r)//2 and (a >= 2 or f >= 1)
    return False


def step(r, a, f, F):
    # After forced, pair, and double triple contacts.
    # Return change of reserve, labels fixed, and charge.
    if r >= 2 and f >= 2:
        return -2, 0, 0
    if r == 1 and f >= 3:
        return -1, 0, 0
    if r == 0 and f >= 3 and F >= 4:
        return 0, 1, 0
    if a and (r == 2 or r >= 4):
        return -1, 1, 0
    if 1-a-f+cap(r+f)-cap(r) >= 0:
        return f, a+f, 0
    return (0, 2, 1) if not r else (-1, 1, 1)


class ThreeLevels(unittest.TestCase):
    def test_table(self):
        for r, a, F in product(range(16), range(17), range(20)):
            for f in range(F+1):
                if not a+f:
                    continue
                dr, fixed, charge = step(r, a, f, F)
                self.assertEqual(bool(charge), listed(r, a, f, F))
                self.assertGreaterEqual(r+dr, 0)
                delta = 1-fixed+cap(r+dr)-cap(r)
                if charge:
                    self.assertEqual(delta, -1)
                else:
                    self.assertGreaterEqual(delta, 0)
                self.assertLessEqual(fixed, 3)

    def test_terminal(self):
        stops = set()
        for b, h, F in product(range(7), repeat=3):
            v = 2*b+3*h+F
            for g in (2, 3):
                r = 2*v-3*g-2*b-h
                if r < 0:
                    continue
                for a, f in product(range(h+1), range(F+1)):
                    if step(r, a, f, F) != (f, a+f, 0) or a+f < g:
                        continue
                    groups = [set(range(i, i+2)) for i in range(0, 2*b, 2)]
                    groups += [set(range(i, i+3)) for i in range(2*b, 2*b+3*h, 3)]
                    count = sum(all(not group.issubset(goods) for group in groups)
                                for goods in combinations(range(v), g))
                    stops.add((v, g, r, count))
        self.assertEqual(stops, {(3, 2, 0, 3), (4, 2, 0, 5)})

    def test_restrictions(self):
        # Rows give old positive groups, new positive groups, fixed
        # defectives, fixed goods, queried positions, and answer.
        rows = [
            (['ab'], [], 'a', '', 'a', True),
            (['abc'], ['ab'], '', 'c', 'ab', True),
            ([], ['ab'], '', '', 'ab', True),
            ([], ['abc'], '', '', 'abc', True),
            ([], ['abc'], '', 'd', 'abc', True),
            (['abc'], [], 'a', '', 'a', True),
            (['abc'], [], 'a', 'b', 'a', True),
            (['abc'], ['bc'], '', 'ad', 'ad', False),
            ([], [], '', 'abc', 'abc', False),
        ]
        for old, new, ones, zeros, query, hit in rows:
            valid = 0
            for bits in product((0, 1), repeat=4):
                d = {i for i, x in zip('abcd', bits) if x}
                if not d.issuperset(ones) or d.intersection(zeros):
                    continue
                if not all(d.intersection(s) for s in new):
                    continue
                valid += 1
                self.assertTrue(all(d.intersection(s) for s in old))
                self.assertEqual(bool(d.intersection(query)), hit)
            self.assertGreater(valid, 0)


if __name__ == '__main__':
    unittest.main()
