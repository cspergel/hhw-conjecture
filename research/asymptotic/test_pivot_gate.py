"""Exact checks for PIVOT_GATE.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import P,Q,arm,check,weights

C=F(951,10000)


class Gates(TestCase):
    def test_laws(self):
        # Field Q[p], p^2 = (3/2)p - 1/4.
        def mul(x,y):
            a,b=x
            c,d=y
            return a*c-b*d*F(1,4),a*d+b*c+F(3,2)*b*d
        def add(x,y):
            return tuple(map(sum,zip(x,y)))
        p,q=(0,1),(1,-1)
        c=mul((4,0),mul(p,q))
        d=mul((2,0),p)
        self.assertEqual(add(c,d),(1,0))
        self.assertEqual(mul((8,0),mul(p,mul(q,q))),(1,0))
        self.assertEqual(add(mul(c,(1,1)),mul(d,(1,2))),(F(1,2),4))
        self.assertEqual(mul((2,0),mul(c,q)),(1,0))
        self.assertTrue(check(arm(0),0,[(0,0,0,weights(arm(0),3),())],C-1))

    def test_contraction(self):
        # ln 2 < .694 by the positive exponential series.
        s=F(694,1000)
        u=v=1
        for j in range(1,8):
            v*=s/j
            u+=v
        self.assertGreater(u,2)
        scale=F(213,1000)
        rho=P+F(1,10**19)
        c=4*P*(Q-F(1,10**19))
        self.assertLess(rho+C*s/(8*c*c),scale)
        z=C
        for cap in [2022,396,77,15,3]:
            z=z*(rho+z*s/(8*c*c))
            self.assertLess(z,F(cap,100000))

    def test_histories(self):
        # Three possibly overlapping pools on four assigned labels.
        masks=(3,6,12)
        for assigned in range(16):
            active=True
            for j,pool in enumerate(masks):
                touched=masks[:j]
                family=[i for i in range(1,8)
                        if all((i&1) or (assigned&t) for t in touched)]
                self.assertEqual(family,list(range(1,8)) if active else [1,3,5,7])
                possible={bool((i&1) or (assigned&pool)) for i in family}
                active=active and bool(assigned&pool)
                self.assertEqual(False in possible,not (assigned&pool)
                                 and any(not (i&1) for i in family))
                if False in possible:
                    self.assertEqual([i for i in family if not i&1],[2,4,6])
                after=[i for i in family if (i&1) or (assigned&pool)]
                self.assertEqual(after,list(range(1,8)) if active else [1,3,5,7])
