"""Run with python -m unittest -v. No external dependencies."""
from fractions import Fraction as F
from functools import lru_cache
import unittest

from counts import blocks, moments, multiply, polynomial


def depth(n, family):
    """Independent minimax oracle for tiny families. Try every possible pool."""
    tests = {sum(1 << i for i, mask in enumerate(family) if mask & q)
             for q in range(1, 1 << n)}

    @lru_cache(None)
    def solve(state):
        if state.bit_count() <= 1:
            return 0
        lower = (state.bit_count()-1).bit_length()
        best = n
        cuts = {min(state & q, state & ~q) for q in tests} - {0}
        for a in sorted(cuts, key=lambda a: abs(2*a.bit_count()-state.bit_count())):
            b = state ^ a
            if max(a.bit_count()-1, b.bit_count()-1).bit_length()+1 >= best:
                continue
            best = min(best, 1+max(solve(a), solve(b)))
            if best == lower:
                break
        return best

    return solve((1 << len(family))-1)


class Research(unittest.TestCase):
    def test_polynomials(self):
        self.assertEqual(polynomial(3, [7]), [0, 3, 3, 1])
        self.assertEqual(polynomial(5, [7, 25]), [0, 1, 8, 10, 5, 1])
        self.assertEqual(polynomial(8, [7, 25, 224]),
                         multiply(polynomial(5, [7, 25]), polynomial(3, [7])))
        with self.assertRaises(ValueError):
            polynomial(3, [8])

    def test_selected_blocks(self):
        seen = assignments = 0
        for n, edges in blocks():
            seen += 1
            assignments += 1 << n
            p, mean = moments(polynomial(n, edges))
            self.assertGreaterEqual(p * 2**len(edges),
                                    F(403, 256) * F(37, 32)**(len(edges)-2))
            self.assertLessEqual(mean-F(n, 4), F(3, 4)*len(edges))
        self.assertEqual((seen, assignments), (57, 31064))

    def test_log_bounds_without_floats(self):
        # Compare a rational factor with 2**(a/b) by raising to b.
        for factor, a, b in [(F(403, 256), 65, 100), (F(37, 32), 209, 1000)]:
            self.assertGreater(factor**b, 2**a)
        self.assertLess(F(4, 3)**1000, 2**416)
        self.assertGreater(F(4, 3)**1000, 2**415)
        self.assertGreater(2 + F(415, 1000)*F(7, 4) + F(9, 100)*F(5, 16), F(11, 4))

    def test_pair_contraction(self):
        # Every upward-closed family on three outside items, including no constraints.
        cases = 0
        for bits in range(256):
            good = {x for x in range(8) if bits >> x & 1}
            if any(x | (1 << i) not in good for x in good for i in range(3)):
                continue
            for d in range(1, 5):
                full = [x for x in range(32) if x & 3 and x >> 2 in good and x.bit_count() == d]
                reduced = [x for x in range(16) if x >> 1 in good and x.bit_count() == d-1]
                if reduced:
                    cases += 1
                    self.assertGreaterEqual(depth(5, full), 1+depth(4, reduced), (bits, d))
        self.assertGreater(cases, 30)

    def test_charge_steps(self):
        # (tests, removed defectives, removed goods, singles, edge delta, degree-two hits)
        steps = [(1, 0, 0, 0, 1, 0), (1, 1, 0, 0, -2, 1),
                 (1, 1, 0, 0, -1, 0), (2, 1, 0, 0, 0, 0)]
        for goods in (1, 2):
            for pairs in range(goods+1):
                for shared in range(pairs+1):
                    steps.append((1+pairs-shared, pairs, goods, goods % 2, -pairs-shared, 0))
        # A negative within one triple would break the invariant. Use
        # positive + isolated pair contraction, earning a bonus instead.
        self.assertLess(2*1, 4*1 + 2 - 2*1)
        steps.extend([(2, 1, 0, 0, -1, 1), (1, 1, 2, 0, -2, 0)])
        for t, r, g, singles, e, z in steps:
            self.assertGreaterEqual(2*t, 4*r + g + singles + 2*e + 2*z)


if __name__ == "__main__":
    unittest.main()
