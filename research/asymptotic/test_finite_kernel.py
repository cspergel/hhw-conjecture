"""Exact local checks for FINITE_KERNEL.md. No floating point bounds."""
from fractions import Fraction as Q
import unittest
from test_triple_slots import Poly


def checks():
    # For numeric comparisons only use y=(4x)^(1/30).
    x = Poly({30:Q(1,4)})
    u = Poly({0:1})+x
    T = Poly({39:1})
    lo, hi = Q('1.259921'), Q('1.259922')
    assert lo**3 < 2 < hi**3
    w, W = Poly({10:lo}), Poly({10:hi})
    B = 2*x+x*x
    P = B+x*u*u
    yield 'double', 2*B*u-T
    yield 'two triples', 2*(P*P-B*B)-T*T
    yield 'alone', Q('.5')*B+3*x*w-Q('1.16')*T
    yield 'two fresh', 2*(P*u*u-B)-T*W*W
    yield 'fresh and old', 2*(P*u*u-B)-T*W*u
    yield 'two old', Q('1.56')*P*u*u-Q('1.12')*B-T*u*u
    yield 'fresh', Q('1.54')*(P*u-B)+Q('.46')*Q('1.006')*2*x*w-T*W
    yield 'old forced', Q('1.062')*P-T
    yield 'old', (Q('1.062')*(P*u-B)+Q('.938')*
                  (2*x*w)-T*u)
    yield 'pair forced', Q('1.05828')*u-W
    yield 'pair', (Q('1.05828')*(2*x+x*x)+Q('.14336')*x*w+
                   Poly({0:Q('.87004')*Q('1.1072')})-W*u)
    yield 'one fresh', (Q('1.05828')*P+Q('.1556')*T+
                        Poly({0:Q('.78612')*Q('1.0238')})-W*u*u)
    yield 'two fresh forced', Q('1.12')*u*u-W*W
    yield 'two fresh mixed', (Q('1.12')*P+Q('.2994')*T+
                              Poly({0:Q('.5806')*Q('1.065')})-W*W*u)


class FiniteKernel(unittest.TestCase):
    def test_three_tight_moves(self):
        # x=z^30. Check exponents centered at weighted AM-GM equality.
        for p, hit, miss in [(Q(1,3),20,-10), (Q(1,2),20,-20),
                             (Q(10,13),9,-30)]:
            self.assertEqual(p*hit+(1-p)*miss, 0)

    def test_comparisons(self):
        for case, p in checks():
            with self.subTest(case=case):
                self.assertTrue(p.certified())

    def test_balanced_runs(self):
        from itertools import product
        mu = Q(13,10)
        # (change in s, change in h, change in b)
        for length in range(1, 10):
            for word in product([(-3, 1, 0), (0, -1, 1)], repeat=length):
                s, h, b = map(sum, zip(*word))
                # Count every booking as one reservation.
                shift = -30*b-10*s-39*h
                gain = length+b+s+2*mu*h
                self.assertEqual(shift, -9*h)
                self.assertEqual(gain, Q(3,5)*h)

    def test_costs(self):
        self.assertGreater(Q('1.16')**100, 2**21)
        for a, bits in [('1.1072',147),('1.0238',34),('1.065',91),
                        ('1.006',9)]:
            self.assertLess(Q(a)**1000, 2**bits)


if __name__ == '__main__':
    unittest.main()
