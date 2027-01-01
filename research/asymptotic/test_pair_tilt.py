"""Finite checks only for PAIR_TILT.md. No floating point arithmetic."""
from fractions import Fraction as Q
import unittest

p, y, c, premium = map(Q, ('.2794', '.6017', '.033', '.02336'))
q = 1-p
a = 1+y/2
R = Q(1,2)+a*p
lo, hi = map(Q, ('.69314718055994', '.69314718055995'))
margin = Q('.000017')


def deficit(x, upper=False):
    """Bound 1-h(x) by integrating the atanh expansion."""
    z = (1-2*x)**2
    assert 0 <= z < 1
    s = sum(z**i/(2*i*(2*i-1)) for i in range(1,16))
    return (s+z**16/(32*31*(1-z)))/lo if upper else s/hi


def mu(u):
    return 3/(3-3*u+u*u)


class PairTilt(unittest.TestCase):
    def test_constants(self):
        b = Q(1,9)
        partial = 2*sum(b**i/(2*i+1) for i in range(16))/3
        self.assertTrue(lo < partial < partial+2*b**16/(3*33*(1-b)) < hi)
        self.assertEqual(R, Q('.86345749'))
        self.assertTrue(Q('.42278') < (R-2*p)/q < Q('.42279'))
        self.assertEqual(1+y*R, a*(1+y*p))
        self.assertEqual(1-a+y/2, 0)
        self.assertGreater(1-R, margin)

    def test_clock_and_means(self):
        for u in (p-Q('.001'), p, p+Q('.001')):
            for mean, low, high, weight in ((u,0,1,2),(1+y*u,1,2,3),(mu(u),1,3,5)):
                self.assertGreater(min(mean-low,high-mean),Q('.02')*weight)
            self.assertGreater(2*y*u/(1+y*u), u)
            self.assertTrue(0 < 2*u/(1+y*u) < 1)
            self.assertEqual(y*(1+u)+(1-y), 1+y*u)
            hit = mu(u)/3
            self.assertEqual((1-(1-u)**3)*mu(u),3*u)
            self.assertEqual(hit*(1+2*u)+(1-hit)*2/(2-u),mu(u))
            self.assertLess((1-u)/(2-u),1-u)

    def test_alternative_and_obstruction(self):
        self.assertEqual(1+y*R, a*(1+y*p))
        self.assertEqual(1-a+y/2,0)
        self.assertLess(deficit(Q(16,81),True)-4*deficit(Q(1,3)),Q('-.04'))
        self.assertLess(Q(64,81)-Q(8,3),0)

    def test_slacks(self):
        F = R-1+deficit(p,True)+c*q
        self.assertGreater(R-1+deficit(p)+c*q,0)
        B = y*R+deficit(y*p,True)-(1-c)*(1-y*p)
        v = 1-mu(p)/3
        self.assertGreater(deficit(q**3)+3*c*q**3-3*F+(1-q**3)*premium,margin)
        self.assertGreater(deficit(v)+c*v-premium+2*(1-v)*(R-1+deficit(p)+c*q),margin)
        # log2(2/3)+11c < 0 since (3/2)^2 > 2 and 11c < 1/2
        self.assertLess(11*c,Q(1,2))
        for w in range(1,12):
            z = c*w-int(w>=6)
            for l in range(w+1):
                for j in range(w-l+1):
                    if w==1 and l+j:
                        continue
                    k = w-l-j-int(l+j==0 and w<=3)
                    if w<=2 and l+j==0:
                        price = z/2-hi*z*z/8
                    else:
                        bound = q**(w-l-j)*((1-y*p)/2)**l*v**j
                        self.assertLess(bound,Q('.4'))
                        price = deficit(bound)+z*bound
                    self.assertGreater(price-k*F-l*B-j*premium,margin,(w,l,j))


if __name__ == '__main__':
    unittest.main()
