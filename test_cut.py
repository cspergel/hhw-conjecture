"""Scalar and assignment checks for CUT.md."""
from decimal import Decimal, localcontext
from fractions import Fraction as R
from itertools import product
from unittest import TestCase


def root_upper(x):
    from math import isqrt
    unit = 10**12
    return R(isqrt(x.numerator*unit**2//x.denominator)+1, unit)


class Cut(TestCase):
    def test_square_root_bounds(self):
        n, m, r = R(595, 1000), R(266, 1000), R(948, 1000)
        for k in range(1, 8):
            for s in (0, k):
                b = r**s
                cap = n**k if s else m*n**(k-1)
                y = min(cap, b/(1+b))
                value = root_upper((1-y)/2) + root_upper(y*b/2)
                self.assertLess(value**1000 * 2**(19*k), 1)
        value = root_upper(R(1, 2)) + root_upper(n**7)
        self.assertLess(value**1000 * 2**(19*7), 1)

    def test_probe_cells(self):
        for p in [R(19, 100), R(1, 5)]:
            q = 1-p
            n, m = (q+q*q)/(1+q+q*q), q*q/(1+q+q*q)
            h, v = q*(1-n), p/(2-p)
            for e, a, c in product(range(2), repeat=3):
                counts = [R(0)]*5
                for word in range(1, 8):
                    i, j, k = (bool(word & b) for b in (1, 2, 4))
                    w = p**word.bit_count()*q**(3-word.bit_count())/(1-q**3)
                    u = not (i or e)
                    b = not u and not (j or a)
                    g = b and not (k or c)
                    for t, bit in enumerate((u, b, g, u and j and k, b and e and c and i and k)):
                        counts[t] += w*bit
                self.assertEqual(counts, [n*(1-e), (1-a)*(n*e+h*(1-e)),
                    (1-a)*(1-c)*(m*e+q*h*(1-e)), v*n*(1-e), v*n*e*(1-a)*c])

    def test_reward(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-Decimal(5).sqrt())/4
            q = 1-p
            n, m = (q+q*q)/(1+q+q*q), q*q/(1+q+q*q)
            h, v = q*(1-n), p/(2-p)
            self.assertLess(n, Decimal('.595'))
            self.assertLess(m, Decimal('.266'))
            self.assertLess((4-3*p)/(4-2*p), Decimal('.948'))
            x = (2-p)/(4-p)
            e, b = 1-x/n, (1-x)/2
            j = p*(n*e+h*(1-e)-b)/(h+(n-h)*p)
            z = ((q-Decimal('.5'))*b-(q*n-m)*(e-j))/(m+q*q*h/p)
            base = 1+(x*x.ln()+(1-x)*(1-x).ln())/Decimal(2).ln()+v*x
            self.assertGreater(n*z, Decimal('.0217454'))
            for gain in (Decimal('.038')*e, Decimal('.038')*j+v*n*z):
                self.assertGreater(base+gain, Decimal('.0565303'))
