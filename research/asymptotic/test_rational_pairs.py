"""Exact comparisons for RATIONAL_PAIRS.md."""
from math import comb
from fractions import Fraction as Q
import unittest
from test_triple_slots import Poly


def power(x, n):
    out = Poly({0:1})
    for _ in range(n):
        out = out*x
    return out


def checks():
    # x=z^3 except for the deferred triple check below.
    one = Poly({0:1})
    x, w = Poly({3:1}), Poly({1:2})
    u = one+x
    a = Q('.87')
    def prices(x):
        t = power(x-Q('.18')*one, 2)
        d = one+17*t
        return d, 2*d-Q('9.2')*t
    d, c = prices(x)
    v = power(one+4*x, 3)
    assert min((v*d).values()) >= 0 and min((v*(c-a*d)).values()) >= 0
    yield 'open', Q('1.15')*c*x*w+Q('.85')*Q('1.03')*d-u*w*d
    yield 'forced open', (Q('1.15')*a-1)*one
    assert 2*d-c == Q('9.2')*power(x-Q('.18')*one,2)
    for f,e,p,g in [(0,0,'.6463','1.065'),(0,1,'.68','1'),
                    (1,0,'.705','1'),(2,0,'.97','1'),(3,0,'1','1')]:
        p,g = Q(p),Q(g)
        hit = 2*g*(p*power(u,1+f+e)-(2*p-1)*one)
        target = power(w,1+f)*power(u,e)
        yield (f,e,'forced'), hit-a*target
        yield (f,e,'both'), (hit+2*g*p*power(u,f+e))*d-c*target
    for k,f,p in [(2,0,Q('.77')),(2,1,Q('.77')),(2,2,Q(1)),(3,0,Q(1))]:
        r = Poly()
        price = Poly()
        for i in range(k+1):
            r += comb(k,i)*power(u,k-i)
            price += comb(k,i)*power(a*d,k-i)*power(c-a*d,i)
            yield (k,f,i), (2*(p*r*power(u,f)-(2*p-1)*one)*power(d,k)
                            -power(w,k+f)*price)
    # Direct two-test exits before allocating a pending pair.
    yield 'touch a', (Q('1.784')*x*w+Q('1.108')*one-u*w)
    for f,e,p,q,m in [(0,0,'.33','.237','1.096'),
                      (0,1,'.3774','.18506','1.006'),
                      (1,0,'.463','.13845','1.0025'),
                      (0,2,'.39','.16','1'),
                      (1,1,'.39','.16','1'),
                      (2,0,'.39','.16','1')]:
        p,q,m = Q(p),Q(q),Q(m)
        v = 4*(p*power(u,f+e+1)-(p-q)*one)
        y = 4*p*x*power(u,f+e)+2*(1-p-q)*m*power(w,f)*power(u,e)
        rhs = power(w,f+1)*power(u,e)
        yield ('direct forced',f,e), v-rhs
        yield ('direct',f,e), y+x*v-u*rhs
    # y=(4x)^(1/30)
    x = Poly({30:Q(1,4)})
    u = one+x
    d,c = prices(x)
    B = u*u-one
    P = u*u*u-one
    wt = Poly({49:Q('1.259922')})
    assert Q('1.259922')**3 > 2
    yield 'triple forced', 2*(P*u-B)-a*wt
    yield 'triple both', 2*(P+P*u-B)*d-c*wt


class DelayedPairs(unittest.TestCase):
    def test_prices(self):
        for tag, poly in checks():
            with self.subTest(tag=tag):
                self.assertTrue(poly.certified())

    def test_boosts(self):
        for m,b in [('1.03',43),('1.065',91),('1.096',133),
                    ('1.006',9),('1.0025',4)]:
            self.assertLess(Q(m)**1000, 2**b)


if __name__ == '__main__':
    unittest.main()
