"""Numerical and finite sanity checks for OMIT.md."""
import math
import unittest
from itertools import product

A = 2**27
C = 81
q = (1+math.sqrt(5))/4


def h(y):
    return -sum(x*math.log2(x) for x in (y, 1-y) if x)


def kl(p, r):
    return sum(x*math.log2(x/y) for x, y in zip(p, r) if x)


class OmitTests(unittest.TestCase):
    def test_cutoff(self):
        self.assertGreater(-math.log2(q), .305)
        self.assertLess(1-math.log2(1+2**-2.24), .723)
        s = (A*.305*(C-1)/C-.723)/(A+1)
        margin = lambda k: 1-(A+1)*math.log1p(2**(-s*k))/math.log(2)
        self.assertGreater(margin(92), .12)
        self.assertLess(margin(91), 0)  # cutoff for this relaxed estimate
        self.assertLess(16+6*2.24+6*.723, 34)
        loss = 2*math.log2(1+2**-16)+math.log(2)*C*34**2/(4*A)
        self.assertLess(loss, .000165)
        self.assertGreater(.0880436-loss, .0878786)
        self.assertGreater(.0878786, -math.log2(2*(1-q**3)))

    def test_omitted_hit_chain(self):
        # Tilt, then update on a miss only. A hit leaves r unchanged.
        r = [.1, .4, .3, .2]
        for y in (0, .001, .2, .9, 1):
            p = [.7*y, .3*y, .2*(1-y), .8*(1-y)]
            after = y*kl([.7, .3], [.2, .8])+(1-y)*kl([0, 0, .2, .8], r)
            self.assertAlmostEqual(kl(p, r)-after, -h(y)-y*math.log2(.5))

    def test_color_average(self):
        # Concentration of earlier observations in one color is allowed.
        for marked in ([92]+[0]*80, [2]*11+[1]*70, [0]*81):
            self.assertLessEqual(sum(marked), 92)
            self.assertGreaterEqual(sum(92-i for i in marked), 80*92)

    def test_conditional_atoms_and_queries(self):
        # A positive triple or a surviving pair with the third member never individually forced.
        for size in (2, 3):
            bits = list(product((0, 1), repeat=size))
            for forced in bits:
                valid = [x for x in bits if any(x) and all(a>=b for a,b in zip(x,forced))]
                weights = [(1-q)**sum(x)*q**(size-sum(x)) for x in valid]
                total = sum(weights)
                if not forced[-1]:
                    self.assertLessEqual(max(weights), (q+1e-12)*total)
                if all(forced):
                    self.assertEqual(max(weights), total)  # atom bound would fail
                for i in range(size):
                    miss = sum(w for w,x in zip(weights, valid) if not x[i])
                    self.assertLessEqual(miss, (q+1e-12)*total)

    def test_clipped_tangent(self):
        lo = 1/(1+2**16)
        for y in (0, lo/2, lo, .5, 1-lo, 1-lo/2, 1):
            z = min(1-lo, max(lo, y))
            clipped = 1-h(z)+math.log2(z/(1-z))*(y-z)
            self.assertTrue(-1e-12 <= 1-h(y)-clipped <= math.log2(1+2**-16)+1e-12)


if __name__ == '__main__':
    unittest.main()
