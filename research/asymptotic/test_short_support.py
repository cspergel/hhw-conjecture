"""Exact finite checks for SHORT_SUPPORT.md."""
from fractions import Fraction as Q
from math import comb
import unittest


def logbounds(x):
    # Arguments in [1/5, 3]. Return rigorous bounds on the natural log.
    assert Q(1,5) <= x <= 3
    y = (x-1)/(x+1)
    n = 22
    v = 2*sum(y**i/i for i in range(1,2*n,2))
    err = 2*abs(y)**(2*n+1)/((2*n+1)*(1-y*y))
    return v-err,v+err


def check(b,p,a,margin):
    # Lower bound the rate at the unique minimum.
    def derivative(x):
        m = (1+x)**b
        return (1-b*a)*x/(1+x)+a*b*x*m/((1+x)*(m-1))-p
    l,h = Q(1,5), Q(1)
    assert derivative(l)<0<derivative(h)
    for _ in range(29):
        mid = (l+h)/2
        if derivative(mid)>0:
            h = mid
        else:
            l = mid
    return (logbounds(1+l)[0] - p*logbounds(h)[1] +
            a*logbounds(2-2/(1+l)**b)[0] -
            (1+margin)*logbounds(Q(2))[1])


class Support(unittest.TestCase):
    def test_rates(self):
        for b,p,a,m in [(4,Q(1,3),'.131075','.000008'),
                        (4,Q(1,3),'.19','.02896'),
                        (3,Q('.343'),'.22','.00007'),
                        (3,Q('.35'),'.152','.00001')]:
            self.assertGreater(check(b,p,Q(a),Q(m)),0)
        self.assertGreater(1-4*Q('.19')+4*Q('.02896')/Q('.41504'),Q('.519'))
        self.assertLess(logbounds(Q(4,3))[1], Q('.41504')*logbounds(Q(2))[0])
        self.assertLess(4*(1/Q('.41504')-1),Q('5.64'))

    def test_ratios(self):
        for b in range(2,20):
            for j in range(1,b):
                for i in range(1,b+1):
                    self.assertGreaterEqual(b*(comb(b,i)-comb(b-j,i)),j*comb(b,i))

    def test_split(self):
        # All exterior restrictions on four old labels representable by
        # one positive clause, one fixed-good set and one initial-segment pool.
        for old in range(1,16):
            for good in range(16):
                for r in range(1,5):
                    query = (1<<r)-1
                    if query & good:
                        continue
                    for d in range(1,9):
                        before = after = 0
                        for word in range(16):
                            if not word & old or word & good:
                                continue
                            k = d-word.bit_count()
                            if 1 <= k <= 4:
                                before += comb(4,k)
                            if 0 <= k <= 4 and word & query:
                                after += comb(4,k)
                        self.assertGreaterEqual(4*after,r*before)


if __name__ == '__main__':
    unittest.main()
