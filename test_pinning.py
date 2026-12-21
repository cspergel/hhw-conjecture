"""Regression checks for PINNING.md. No search over decision trees."""
import math
import unittest
from itertools import combinations, product
from collections import Counter
from test_batch import m, r, t, a, high, B


def entropy(items):
    counts = Counter(items)
    total = sum(counts.values())
    return sum(n/total*math.log2(total/n) for n in counts.values())


def joint(rows, indices):
    return entropy(tuple(row[j] for j in indices) for row in rows)


def mutual(rows, indices, j):
    return joint(rows, indices)+joint(rows, (j,))-joint(rows, indices+(j,))


class PinTests(unittest.TestCase):
    def test_continuity_and_cutoff(self):
        delta = .00004
        h = -delta*math.log2(delta)-(1-delta)*math.log2(1-delta)
        self.assertLess(h+18*delta, .0015)
        self.assertLess(6*high + abs(6*B(high)-1), 18)
        self.assertLess(t, .73)
        self.assertGreater(m*r/t, .1338)
        rho = 2*delta**2/math.log(2)
        self.assertLess(10*(5*math.log2(3)+5*a)/rho, 1.96e10)
        self.assertLess(1.96e10/(10**14-5), .0880436-.0877595)

    def test_pairwise_independence_is_insufficient(self):
        rows = [bits+(sum(bits)%2,) for bits in product(range(2), repeat=5)]
        for i, j in combinations(range(6), 2):
            self.assertAlmostEqual(mutual(rows, (i,), j), 0)
        self.assertEqual(sum(joint(rows, (i,)) for i in range(6))
                         -joint(rows, tuple(range(6))), 1)
        self.assertAlmostEqual(mutual(rows, tuple(range(5)), 5), 1)

    def test_overlap_and_averaging(self):
        # A shared bit plus local structure, eight heterogeneous ternary variables.
        rows = [tuple((x[i%4]+x[4]+(i//4)*x[(i+1)%4])%3
                      for i in range(8)) for x in product(range(2), repeat=5)]
        six = list(combinations(range(8), 6))
        tc = [sum(joint(rows, (j,)) for j in g)-joint(rows, g) for g in six]
        five = list(combinations(range(8), 5))
        gain = [sum(mutual(rows, group, j) for j in range(8) if j not in group)
                for group in five]
        self.assertGreater(min(tc), 0)
        self.assertGreaterEqual(sum(gain)/len(gain), 3*sum(tc)/len(tc)/5-1e-12)

    def test_residual_bound(self):
        for K in range(6, 120):
            # At most six removed on each miss until fewer than K remain.
            steps = [0]*K
            for n in range(K, 2*K+1):
                steps.append(1+min(steps[n-i] for i in range(1, 7)))
            self.assertGreaterEqual(steps[-1], K//6)


if __name__ == '__main__':
    unittest.main()
