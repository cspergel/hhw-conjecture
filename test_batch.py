"""Checks for BATCH.md, including a rational entropy certificate."""
import math
import unittest
from fractions import Fraction as F
from itertools import combinations_with_replacement

p = (3-math.sqrt(5))/4
q = 1-p
nu = (q+q*q)/(1+q+q*q)
m = q*q/(1+q+q*q)
r = p/(p+q*(1-nu))
t = q-(q-nu)*r
w = q/(2-p)
a, low, high = .22146, 1.215, 2.24


def B(x):
    return 1-math.log2(1+2**-x)


def f(x):
    return 1+x*math.log2(x)+(1-x)*math.log2(1-x) if 0 < x < 1 else 1


def S(d):
    return p*(2-p)**d/(q+p*(2-p)**d)


def log_lower(x):
    # For 0<x<=1, certify the rounded binary logarithm by powering.
    n = math.floor(2000*math.log2(x))
    if (x.numerator**2000 << (-n)) < x.denominator**2000:
        raise ArithmeticError("Log rounding failed")
    return F(n, 2000)


class BatchTests(unittest.TestCase):
    def test_scalar_intervals(self):
        # B(2.24) > .72298
        self.assertGreater(211687**25 * 2**56, 10**150)
        self.assertLess(1211687**50000, 10**300000 * 2**13851)
        for k, start, end in [(4, 0, 600), (6, 600, 730)]:
            C = k*F(72298, 100000)-1-k*F(1338, 10000)*F(224, 100)
            self.assertGreater(C, 0)
            for i in range(start, end):
                x, right = F(i, 1000), F(i+1, 1000)
                y = right**k
                self.assertLess(C, 2)
                self.assertLess(y, F(1, 5))
                lower = (1+y*log_lower(y)+(1-y)*log_lower(1-y)
                         +C*y+k*F(1338, 10000)*F(1215, 1000)*x
                         -k*F(22146, 100000))
                self.assertGreater(lower, F(15, 10000), (k, i, float(lower)))

    def test_second_pairs(self):
        for L, J in combinations_with_replacement((low, high), 2):
            d = (L+J)*S(1)/(1+S(1))
            self.assertLess(d, min(L, J))
            self.assertGreater(w*d+B((L+J-d)/w-1)-B(L)-B(J), .0017)
            for count, cost in [(2, 0), (3, 1)]:
                y = w*w*S(count)
                self.assertGreater(math.log2(y/(1-y))+(L+J)/w-cost, 0)
                self.assertGreater(f(y)+(L+J)*w*S(count)-cost*y-B(L)-B(J),
                                   .00029)

    def test_shared_masks_six(self):
        y = t**6
        slope = math.log2(y/(1-y))+6*B(high)-1
        phi = [m*i*(low-high*nu**(i-1)*q**(6-i))+slope*nu**i*q**(6-i)
               for i in range(7)]
        diff = [b-a0 for a0, b in zip(phi, phi[1:])]
        self.assertGreater(min(diff), .05)
        self.assertTrue(all(b>a0 for a0, b in zip(diff, diff[1:])))
        mean = sum(math.comb(6,i)*r**i*(1-r)**(6-i)*v
                   for i, v in enumerate(phi))
        self.assertGreater(1+math.log2(1-y)+mean-6*a, .0032)
        self.assertLess(mean, 5*low*m*r)
        self.assertLess(mean, .569)

    def test_small_miss_and_balanced_prefix(self):
        self.assertGreater(f(.12)+(2*B(low)-1)*.12-2*a, .023)
        x = (2-p)/(4-p)
        e = 1-x/nu
        o = 1-(1-x)/(2*(e*nu+(1-e)*q*(1-nu)))
        s = 2*e*(o*nu+(1-o)*q*(1-nu))/(1-x)
        self.assertLess(s*s, .10)
        self.assertGreater(m*r/t, .1338)
        self.assertLess(t, .73)
        self.assertLess(1-f(1e-5)+18*1e-5, .0005)


if __name__ == '__main__':
    unittest.main()
