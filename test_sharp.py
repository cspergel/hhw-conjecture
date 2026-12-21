"""Exact lower bounds used by SHARP.md. No floating point logarithms."""
from fractions import Fraction as F
import unittest

from counts import blocks, polynomial


def below_root(p):
    # p < 1/2. The smaller root solves 32 p^2 (1-p)^2 = 1.
    return 0 < p < F(1, 2) and 32*p*p*(1-p)**2 < 1


def block_check():
    p = F(2294, 10000)
    minima = {}
    for n, edges in blocks():
        j = len(edges)-2
        prob = sum(c*p**i*(1-p)**(n-i)
                   for i, c in enumerate(polynomial(n, edges)))
        factor = 2**len(edges)*prob
        minima[j] = min(factor, minima.get(j, factor))
    return minima


class Sharp(unittest.TestCase):
    def test_tilt(self):
        p = F(2294, 10000)
        self.assertTrue(below_root(p))
        self.assertGreater((1-p)**3, 0)
        # alpha > 3759/10000, enough even for the ratio 2.801.
        self.assertLess((1-p)**10000 * 2**3759, 1)
        self.assertGreater(F(3, 2) - F(1801, 1000) + F(801, 1000)*F(3759, 10000), 0)
        self.assertGreater(2*(1-(1-p)**3), 1)

    def test_component_payment(self):
        minima = block_check()
        self.assertEqual(set(minima), set(range(5)))
        for j, factor in minima.items():
            # Need log2(factor) >= (4+2*j)/8.
            self.assertGreater(factor**8, 2**(4+2*j), j)


if __name__ == "__main__":
    from math import log2
    for j, factor in sorted(block_check().items()):
        print(j, "log2 factor (display only)", round(log2(factor), 7),
              "required", (4+2*j)/8)
