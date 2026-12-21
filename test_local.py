"""Check local transfer bounds in LOCAL.md, in bits."""
import math
import unittest
from itertools import combinations_with_replacement
from test_batch import p, q, t, r, m, nu, w, a, low, high, B, S, f
from test_first import ROWS

COLORS = 25
RATE = 2600
A = COLORS*RATE
b = B(low)
u = low*m*r


def logit(y):
    return math.log2(y/(1-y))


def rows():
    # label, reference surplus, bound on oscillation of the affine statistic
    def affine(k, j, label, d, slope):
        # On a miss all j second indicators are one.
        width = (k+j)*low+max(0, slope-j*low)
        return label, d+B(k*b+slope)-k*a-j*b, width

    def K(k, j):
        return k*u*(1-t**(k-1)*w**j)

    yield affine(2, 0, 'two', 0, K(2, 0)/t**2)
    yield affine(3, 0, 'cross', 0, K(3, 0)*(2+1/r)/(3*t**3))
    yield affine(3, 0, 'same', K(3, 0)*p/(p+q*(1-nu)**3), 0)
    d = u*2*r/(1+r)
    yield affine(3, 0, 'distinct', d, (K(3, 0)-d)/t**3)
    yield affine(1, 1, '11', 0, (K(1, 1)+low*w)/(t*w))
    d = low*w*2*S(1)/(1+S(1))
    yield affine(1, 2, '12 distinct', d, (2*low*w-d)/(t*w**2))
    d = 2*u*r
    yield affine(2, 1, '21 distinct', d, (K(2, 1)+low*w-d)/(t*t*w))
    for k, j, z in [(1, 2, S(2)), (2, 1, p*(2-p)/(p*(2-p)+q*(1-nu)))]:
        Y = t**k*w**j
        slope = -logit(Y*z)-k*b
        assert K(k, j) < slope*Y < K(k, j)+j*low*w
        d = (K(k,j)+j*low*w-slope*Y)*z
        yield affine(k, j, 'hinge '+str(k), d, slope)

    for k, c, target, _, cap in ROWS:
        v = target/100
        d = u*v
        slope = u*((k-c+c/r)*(1-t**(k-1))-v-cap/1000)/(t**(k-c)*nu**c)
        yield affine(k, 0, f'first {k} {c} {target}', d, min(3, slope))

    for L, J in combinations_with_replacement((low, high), 2):
        total = L+J
        d = total*S(1)/(1+S(1))
        slope = (total-d)/w
        yield f'different {L} {J}', w*d+B(slope-1)-B(L)-B(J), max(total, slope)
        for size, private in [(2, 0), (3, 1)]:
            y = w*w*S(size)
            slope = private-logit(y)
            assert 0 < slope < total/w
            surplus = f(y)+w*total*S(size)-private*y-B(L)-B(J)
            yield f'shared {L} {J} {size}', surplus, max(total, slope)

    y = t**6
    sigma = logit(y)+6*B(high)-1
    assert 0 < sigma < 6*(high-low)
    yield 'private six', .0032-.005*.569, 6*high-sigma


def wide(k, d):
    x = (A*d-.723)*k/(A+1)
    return 1-(A+1)*math.log1p(2**-x)/math.log(2)


class LocalTests(unittest.TestCase):
    def test_local(self):
        for name, surplus, width in rows():
            extra = 0
            if name == 'private six':
                extra = .00495
            elif name in ('different 2.24 2.24', 'shared 2.24 2.24 2'):
                extra = .00038
            self.assertGreater(surplus+extra, math.log(2)*width**2/(8*RATE), name)

    def test_frequency(self):
        x = (2-p)/(4-p)
        self.assertLess((1-x)/2, .263)
        loss = .263*(.00495/6+.00038/2)
        self.assertGreater(.0880436-loss, .0877766)
        self.assertGreater(.0877766, -math.log2(2*(1-q**3)))

    def test_cutoffs(self):
        self.assertLess(56*.2928, 16.53)
        self.assertLess(37*.44116, 16.53)
        self.assertGreaterEqual(min(57*.2928, 38*.44116), 16.53)
        self.assertGreater(wide(16.53/.2928, .2928), 0)
        self.assertGreater(-math.log2(t), .453)
        self.assertGreater(-math.log2(q), .305)
        for k, d in [(57, .305*24/25), (38, (.453*23+.305*2)/25)]:
            self.assertLess(wide(k-1, d), 0)
            self.assertGreater(wide(k, d), 0)

    def test_conflicts(self):
        # Each first registration has two masks, each second one mask
        # plus a possible earlier inspection of its own bits.
        for first, second in [(6,0), (5,0), (2,1), (1,2), (0,3)]:
            self.assertLess(4*first+3*second, COLORS)


if __name__ == '__main__':
    for name, gap, width in rows():
        print(name, round(gap, 7), round(math.log(2)*width**2/(8*gap), 2))
    unittest.main()
