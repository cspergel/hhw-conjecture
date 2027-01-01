"""Rational checks for GAUSSIAN_SLOTS.md."""
from fractions import Fraction as Q
from math import comb, lcm
import unittest


def positive(c, depth=18):
    if min(c)>=0:
        return True
    if not depth or min(c[0],c[-1])<0:
        return False
    left,right = [],[]
    while c:
        left.append(c[0] << (len(c)-1))
        right.append(c[-1] << (len(c)-1))
        c = [x+y for x,y in zip(c,c[1:])]
    return positive(left,depth-1) and positive(right[::-1],depth-1)


def check(j,f,lam,k):
    n = 3*j
    a = [Q(0)]*(n+1)
    for i in range(4):
        a[i*j] += comb(3,i)*(1+lam)**(3-i)*(-2*lam)**i
    for i in range(f+1):
        a[2*f+i] -= k**(3*f)*8**f*comb(f,i)*(-1)**i
    b = [sum(a[i]*Q(comb(h,i),comb(n,i)) for i in range(h+1))
         for h in range(n+1)]
    scale = lcm(*(x.denominator for x in b))
    return positive([int(x*scale) for x in b])


def times(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def private(j,lam,k):
    # [(1+lam)D - 2 lam q^2 (D-q^(j-1))]^3 - k^3 U^3 D^3
    d = [1]*j
    a = [(1+lam)*x for x in d]+[0]
    for i in range(j-1):
        a[2+i] -= 2*lam
    z = times(times(a,a),a)
    for i,x in enumerate(times(times(d,d),d)):
        z[i+2] -= 8*k**3*x
        z[i+3] += 8*k**3*x
    n = len(z)-1
    b = [sum(z[i]*Q(comb(h,i),comb(n,i)) for i in range(h+1))
         for h in range(n+1)]
    scale = lcm(*(x.denominator for x in b))
    return positive([int(x*scale) for x in b])


class Gaussian(unittest.TestCase):
    def test_private(self):
        for j,lam,k,gain in [(2,Q(1),Q('1.27'),34),(3,Q('.61'),Q('1.02'),2)]:
            self.assertTrue(private(j,lam,k))
            self.assertGreater(k**100,2**gain)

    def test_tilts(self):
        for j,fs,lam,k,c in [(2,[1],69036,948580,7616),
                             (3,[1,2,3],205258,987110,1872),
                             (4,[1,2,3],273768,1035730,-5064),
                             (4,[4],250000,1033900,-4800)]:
            k = Q(k,10**6)
            self.assertGreaterEqual(k**100000,Q(2)**(-c))
            for f in fs:
                self.assertTrue(check(j,f,Q(lam*f,10**6),k),(j,f))

    def test_miss_tilt(self):
        p = Q('.465482')
        upper = Q('.88885')
        self.assertGreaterEqual(upper**100,Q(1,2**17))
        self.assertLessEqual((1-p+p*upper)**12500,Q(1,2**957))

    def test_shift(self):
        for d in range(1,5):
            for a in range(5-d):
                for b in range(d+1):
                    for k in range(5,12):
                        v = Q(k)-Q(17,3)
                        w = Q(k-a-b)-Q(17-d,3)
                        u = a+b-Q(d,3)
                        self.assertEqual(w*w,v*v-2*v*u+u*u)
                        self.assertLessEqual(u*u,16)

    def test_free_pair(self):
        for a in range(1,21):
            for b in range(1,21):
                t = Q(a,b)
                self.assertGreaterEqual(t*t+1/(4*t*t),1)
                self.assertGreaterEqual((t*t+2/t)/3,1)


if __name__ == '__main__':
    unittest.main()
