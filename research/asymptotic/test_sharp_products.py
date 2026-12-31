"""Finite checks for SHARP_PRODUCTS and NEXT_ROWS."""
from itertools import product
from fractions import Fraction as F
from math import comb, prod
from unittest import TestCase

class Checks(TestCase):
    def test_cuts(self):
        factors=[F(1,3),F(2,3),F(1,4),F(1,2),F(3,4)]
        cuts={a for k in range(1,5) for a in product(factors,repeat=k)
              if F(11,27)<prod(a)<F(16,27)}
        self.assertEqual({tuple(sorted(a)) for a in cuts},
                         {(F(1,2),),(F(2,3),F(3,4)),(F(2,3),)*2,
                          (F(3,4),)*2,(F(3,4),)*3})
        Z={a*b*c-(a-i)*(b-j)*(c-k)
           for (a,i),(b,j),(c,k) in product(
               [(a,i) for a in range(1,5) for i in range(2) if a-i<=3],repeat=3)}
        self.assertEqual(Z,set(range(11))|{12,13,14,15,16,18,19,21,23,24,30,37})
        for b,W,gap in [(37,Z,F(1,74)),(5,range(6),F(1,30))]:
            self.assertEqual(min(abs(F(z,b)*prod(a)-F(1,2))
                             for z in W if z<b for l in range(3)
                             for a in product(factors,repeat=l)),gap)

    def test_upper(self):
        def check(words,h):
            if len(words)<=1:return True
            if h==0:return False
            for q in product(range(8),repeat=3):
                yes={w for w in words if any(a>>x&1 for a,x in zip(q,w))}
                if max(len(yes),len(words)-len(yes))>1<<(h-1) or not 0<len(yes)<len(words):continue
                if check(yes,h-1) and check(words-yes,h-1):return True
            return False
        self.assertTrue(check(set(product(range(3),repeat=3)),5))
        for t in [*range(1,8),10,15]:
            h=5*(t//3)+2*(t%3)
            self.assertGreater(32*3**t,27*(1<<(h-1)))

    def test_offsets(self):
        for d,n in [(69,207),(142,425),(146,437),(150,449),(421,1264),(19,55)]:
            z=comb(n,d)
            v=n-int(n==3*d)
            x=F(v-d,v)
            delta=min(x-F(1,2),F(1,2)-x*x,abs(3*x/4-F(1,2)),F(1,18),F(1,2)-2*x/3)
            self.assertGreater(z*(1+2*delta),1<<(z-1).bit_length())

    def test_rows(self):
        # Affine comparisons, scaled by 10000. Check both limiting endpoints.
        for B in (2995,3005):
            eta=10000-3*B
            self.assertLessEqual(5960+5*B-20000,eta)
            self.assertLessEqual(5960+4*B-10000,7980)
            self.assertLess(5960+5*B-10000,11970)
            self.assertLessEqual(9950+B-10000,3*eta)
            self.assertLessEqual(9950+23990-30000,4*eta)
        for a,b in product(range(3,6),repeat=2):
            self.assertEqual((a-1)+(b-1)-2,(a-2)+(b-2))
