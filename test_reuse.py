"""Small independent checks for REUSE.md. Bit one means defective."""
from decimal import Decimal, localcontext
from fractions import Fraction as R
from itertools import product
from unittest import TestCase


def totals(p, constraints, first, second):
    # Three low bits form the mark. Other bits are the exterior.
    n = (1-p + (1-p)**2)/(1 + (1-p) + (1-p)**2)
    h = (1-p)*(1-n)
    c = p/(h + (n-h)*p)
    sums = [R(0)]*6
    for word in range(64):
        if not word & 7 or any(not word & (mask << 3) for mask in constraints):
            continue
        e, a = bool((word >> 3) & first), bool((word >> 3) & second)
        u = not (word & 1 or e)
        v = not u and not (word & 2 or a)
        weight = p**word.bit_count() * (1-p)**(6-word.bit_count())
        for i, flag in enumerate((True, e, a, e and a, u, v)):
            if flag:
                sums[i] += weight
    mass, e, a, j, u, v = sums
    return (u - n*(mass-e), v - n*(e-j) - h*(mass-e-a+j),
            j - c*(n*mass + (h-n)*u/n - v))


class Reuse(TestCase):
    def test_overlap(self):
        for p, clauses, e, a in product(
                (R(19, 100), R(1, 5)), ((), (3,), (3, 5), (7,), (1, 6)),
                range(1, 8), range(8)):
            first, second, slack = totals(p, clauses, e, a)
            self.assertEqual((first, second), (0, 0))
            self.assertGreaterEqual(slack, 0)

    def test_equality_and_dead_representative(self):
        self.assertEqual(totals(R(1, 5), (), 1, 2)[2], 0)
        self.assertLess(totals(R(1, 5), (), 0, 2)[2], 0)

    def test_golden_coefficient(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-Decimal(5).sqrt())/4
            q = 1-p
            n = q*(1-q*q)/(1-q**3)
            h = p*q/(1-q**3)
            x = (2-p)/(4-p)
            self.assertGreater(n, Decimal('0.54'))
            self.assertLess(q**4, Decimal('0.46'))
            e = 1-x/n
            # Solve for a and j using j = p*a and the second miss equation.
            a = (n*e+h*(1-e)-(1-x)/2)/(n*p+h*(1-p))
            self.assertLess(abs(p*a-Decimal('0.060018072217431')), Decimal('1e-15'))
            for x, y in product(map(Decimal, ('0.46', '0.54')), repeat=2):
                e = 1-x/n
                j = p*(n*e+h*(1-e)-(1-x)*y)/(n*p+h*(1-p))
                self.assertGreater(j, Decimal('0.04874'))
