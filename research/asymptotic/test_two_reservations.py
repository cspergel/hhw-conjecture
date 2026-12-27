from unittest import TestCase
from test_lower_carry import minimax
from fractions import Fraction as Q
from itertools import product

class Permanent(TestCase):
    def test_adaptive(self):
        t=Q(96323,150000)
        lam=(2*t-1)/(4+t)
        w=(1+t)/(4+t)
        self.assertGreater(1-lam/3,Q('.97958'))
        self.assertEqual(t*(1-w)-w,lam)
        self.assertEqual(t*(1-w)-1+2*w,2*lam)
        grid=[(u,0) for u in (0,80,100,104,105,106,w*300,107,108,117,150,190,210)]
        for n,c in [(3,1),(4,1),(5,1),(6,2)]:
            out,num=minimax(n,c,grid,(t,lam))
            self.assertEqual(min(out),0)
            self.assertEqual(max(out),0)

    def test_pending_surplus(self):
        for s,m,j,p in product(range(5),repeat=4):
            if s<m:continue
            for u in (Q(0),Q(1,3),Q('.354')):
                a=1+2*u
                delta=1-2*u
                self.assertGreaterEqual(a*s-delta*m+2*u*(j+p),2*u*(s+m+j+p))
