"""Exact local checks for UNBOUNDED_PAIRS.md."""
from fractions import Fraction as Q
from math import comb
import unittest
from test_rational_pairs import Poly, power

one = Poly({0:1})
x, w = Poly({3:1}), Poly({1:2})
u = one+x
a, c = Q('.899'), Q('1.756')
rows = [
    # f, e, hit probability, boost, lower factor, bits of gain
    (0,0,'.6337','1.082','1',0),
    (0,1,'.648','1','1.0095',13),
    (1,1,'.7172','1','1.0834',115),
    (2,0,'.807','1','1.0698',97),
    (3,0,'1','1','1.2716',346),
]
multi = [
    (2,0,'.768','1.0301',42), (2,1,'.881','1.1759',233),
    (2,2,'1','1.3042',383), (3,0,'1','1.0322',45)
]


def multiple(k,f,p,g,d,b):
    r, cost = Poly(), Poly()
    for i in range(k+1):
        r += comb(k,i)*power(u,k-i)
        cost += comb(k,i)*power(a*d,k-i)*power(b-a*d,i)
        yield (k,f,i), (2*(p*r*power(u,f)-(2*p-1)*one)*power(d,k)
                         -g*power(w,k+f)*cost)


def checks():
    yield 'opening', Q('1.1124')*c*x*w+Q('.8876')*Q('1.082')*one-u*w
    yield 'forced', (Q('1.1124')*a-1)*one
    for f,e,p,g,h,_ in rows:
        p,g,h = Q(p),Q(g),Q(h)
        v = 2*g*(p*power(u,1+f+e)-(2*p-1)*one)
        t = h*power(w,1+f)*power(u,e)
        yield (f,e,1), v-a*t
        yield (f,e,0), v+2*g*p*power(u,f+e)-c*t
    p, r, boost = Q('.033265'), Q('.63'), Q('1.0291')
    v = 2*(p*(u*u-one)+r*c*x*w+(1-p-r)*boost*one)
    yield 'rotation forced', v-a*w*w
    yield 'rotation', v+2*(p*u+r*a*w)-c*w*w
    t = power(x-Q('.18')*one,2)
    d = one+17*t
    for k,f,p,g,_ in multi:
        yield from multiple(k,f,Q(p),Q(g),one,c*one)
        # Mixed types use a common envelope.
        for den,num in [(one,c*one),(d,2*d-Q('9.2')*t)]:
            yield from multiple(k,f,Q('.77') if f<2 and k==2 else Q(1),
                                Q(1),den,num)
    # y=(4x)^(1/30)
    U = one+Poly({30:Q(1,4)})
    B,P = U*U-one,U*U*U-one
    wt = Q('1.102')*Poly({49:Q('1.259922')})
    yield 'triple forced', 2*(P*U-B)-a*wt
    yield 'triple', 2*(P+P*U-B)-c*wt
    # Isolated star and the three-test interval.
    p = Q('.4815')
    yield 'star', ((2*p*c-1)*x*x+(2*p*(c+a)-3)*x+
                   (2*(1-p)*Q('1.033')-1)*one)
    yield 'interval', 8*x*(u*u+x)-Q('1.08')*power(w,5)
    assert 64*x*x == power(w,6)


class UnboundedPairs(unittest.TestCase):
    def test_prices(self):
        for tag, poly in checks():
            with self.subTest(tag=tag):
                self.assertTrue(poly.certified())

    def test_bits(self):
        for g,b in [('1.082',114),('1.0291',42),('1.033',47)]:
            self.assertLess(Q(g)**1000, 2**b)
        for g,b in [(row[-2],row[-1]) for row in rows+multi]+[
                ('1.102',140),(2/c,187),(1/a,153),('1.08',111)]:
            self.assertGreaterEqual(Q(g)**1000, 2**b)
        self.assertGreater(Q('1.259922')**3,2)


if __name__ == '__main__':
    unittest.main()
