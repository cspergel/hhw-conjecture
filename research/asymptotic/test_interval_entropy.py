"""Local exact checks for INTERVAL_ENTROPY.md."""
from fractions import Fraction as Q
from itertools import product
from math import comb
import unittest
from test_rational_pairs import Poly, power


def macros():
    # y = (4x)^(1/30). Bound w down on the left and up on the right.
    x = Poly({30:Q(1,4)})
    u = Poly({0:1})+x
    lo, hi = Q('1.259921'), Q('1.259922')
    assert lo**3 < 2 < hi**3
    w, W = Poly({10:lo}), Poly({10:hi})
    T = Poly({39:1})
    D = x*power(u,3)+2*x*x+x*x*x
    S = x*u*u+x*x
    for p,n in [(Q('.45'),2),(Q('.90'),1)]:
        yield 4*x*((1-p)*Poly({0:1})+p*power(w,n))-Q('1.23')*T
    p = Q(27,80)
    yield 4*p*(D-x*u)+4*(1-p)*x*w-T*W
    yield Q('1.48')*D*u+Q('1.04')*S-Q('1.0026')*T*W*W


# p, signed price, enclosing miss fractions, upper bound on peak
rows = [
    ('.4438','.171','.311','.638','.0785'),
    ('.39306','.057','.316','.491','.0227'),
    ('.2903','.171','.196','.444','.0518'),
    ('.23','.2052','.147','.376','.0499'),
]


def log_bounds(t):
    y = (t-1)/(t+1)
    s = 2*sum(y**(2*i+1)/(2*i+1) for i in range(16))
    e = 2*abs(y)**33/(33*(1-y*y))
    return s-e, s+e


def exp_upper(x):
    # 0 <= x <= 1, bound the tail after degree 12 geometrically
    assert 0 <= x <= 1
    term = total = Q(1)
    for i in range(1,13):
        term *= x/i
        total += term
    return total + term*x/13/(1-x/14)


class EntropyChecks(unittest.TestCase):
    def test_macros(self):
        for poly in macros():
            self.assertTrue(poly.certified())

    def test_rates(self):
        _, log2hi = log_bounds(Q(2))
        for row in rows:
            p,r,l,h,cap = map(Q,row)
            self.assertTrue(l<p<h)
            for z in [l,h]:
                kl = z*log_bounds(z/p)[0]+(1-z)*log_bounds((1-z)/(1-p))[0]
                self.assertGreater(kl, r*z*log2hi)
            t = 1-p+p*exp_upper(r*log2hi)
            self.assertLess(log_bounds(t)[1],cap*log_bounds(Q(2))[0])

    def test_binary_forecast(self):
        for n in range(10):
            for seq in product((0,1),repeat=n):
                prob = Q(1)
                counts = [0,0]
                for i,j in enumerate(seq):
                    prob *= Q(counts[j]+1,i+2)
                    counts[j] += 1
                self.assertEqual(prob, Q(1,(n+1)*comb(n,counts[1])))

    def test_obstruction(self):
        # At x=.251 all three specified de exits lose.
        x = Q('.251')
        u = 1+x
        D = x*u**3+2*x*x+x**3
        # 4(Du-xu^2) < Tw^2 after raising to power 30.
        self.assertLess((4*(D*u-x*u*u))**30, (4*x)**39*2**60*x**20)
        self.assertGreater(4*x,1)

    def test_D(self):
        for a,b,c,d,e in product((0,1),repeat=5):
            D = (a or b or c) and (a or d)
            if not b:
                self.assertEqual(bool(D),bool((a or c) and (a or d)))
                if not c or not d:
                    self.assertEqual(bool(D),bool(a))
            if D and not (b or e):
                self.assertTrue((a or c) and (a or d))


if __name__ == '__main__':
    unittest.main()
