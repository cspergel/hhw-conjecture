"""Exact local inequalities for TRIPLE_SLOTS.md."""
from fractions import Fraction as Q
from math import comb, lcm
import unittest
from test_gaussian_slots import positive


class Poly(dict):
    def __add__(self, other):
        out = Poly(self)
        for i, v in other.items():
            out[i] = out.get(i, 0)+v
        return out

    def __mul__(self, other):
        if not isinstance(other, Poly):
            other = Poly({0:other})
        out = Poly()
        for i, v in self.items():
            for j, w in other.items():
                out[i+j] = out.get(i+j, 0)+v*w
        return out

    __rmul__ = __mul__

    def __sub__(self, other):
        return self + other*(-1)

    def certified(self):
        n = max(self)
        b = [Q(self.get(i, 0), comb(n, i)) for i in range(n+1)]
        scale = lcm(*(v.denominator for v in b))
        return positive([int(v*scale) for v in b])


def checks():
    m = 60
    mu = Q('1.270715')
    def upper(a):
        i = int(a)
        return Poly({i:1-(a-i), i+1:a-i})
    x = Poly({m:Q(1,4)})
    u = Poly({0:1})+x
    T = upper(m*mu)
    lo, hi = Q('1.259921'), Q('1.259922')
    assert lo**3 < 2 < hi**3
    w, W = Poly({m//3:lo}), Poly({m//3:hi})
    B = 2*x+x*x
    P = B+x*u*u
    yield 'double', 2*B*u-T
    yield 'two triples', 2*(P*P-B*B)-upper(2*m*mu)
    yield 'alone', 2*B-T
    yield 'two fresh', 2*(P*u*u-B)-T*W*W
    yield 'fresh and old', 2*(P*u*u-B)-T*W*u
    yield 'two old', Q('1.56')*P*u*u-Q('1.12')*B-T*u*u
    yield 'fresh', Q('1.408')*(P*u-B)+Q('.592')*Q('1.0047')*2*x*w-T*W
    yield 'old forced', Q('1.054')*P-T
    yield 'old', (Q('1.054')*(P*u-B)+Q('.946')*Q('1.026')*
                  (Q('.15')*B+Q('.85')*2*x*w)-T*u)
    yield 'pair forced', Q('1.05828')*u-W
    yield 'pair', (Q('1.05828')*(2*x+x*x)+Q('.14336')*x*w+
                   Poly({0:Q('.87004')*Q('1.1072')})-W*u)
    lower = 4*x*(Poly({0:2-mu})+4*(mu-1)*x)
    yield 'one fresh', (Q('1.05828')*P+Q('.1556')*lower+
                        Poly({0:Q('.78612')*Q('1.0238')})-W*u*u)
    yield 'two fresh forced', Q('1.12')*u*u-W*W
    yield 'two fresh mixed', (Q('1.12')*P+Q('.2994')*lower+
                              Poly({0:Q('.5806')*Q('1.065')})-W*W*u)


class TripleSlots(unittest.TestCase):
    def test_comparisons(self):
        for case, p in checks():
            with self.subTest(case=case):
                self.assertTrue(p.certified())

    def test_costs(self):
        for a, bits in [('1.1072',147),('1.0238',34),('1.065',91),
                        ('1.0047',7),('1.026',38)]:
            self.assertLess(Q(a)**1000, 2**bits)


if __name__ == '__main__':
    unittest.main()
