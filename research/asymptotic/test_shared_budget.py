"""Rational payment checks and a small legal-tree check for SHARED_BUDGET."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_padding_odds import log,h
from test_old_pool import P,U
from test_later_reuse import tilted

q=1-U
# Proxy for the three weight probabilities. Each error is below 10^-17.
w=F(15,1000)
v=4*P-F(1,2)-2*w
u=1-v-w
base=1+u*log(3*P*q*q/u)+v*log(3*P*P*q/v)+w*log(P**3/w)
err=F(1,10**7)


class Budget(TestCase):
    def test_rows(self):
        for x,left,right,floor in [(4722,0,100,-192),(3040,0,72,0),
                                   (6400,87,100,0),(2610,0,70,120),
                                   (6900,89,100,120),(6900,100,100,900)]:
            x=F(x,10000)
            for t in [left,right]:
                a=base+1+log(1-x)+F(t,100)*(
                    u*log((1+x)/(3*(1-x)))+v*log(2/(3*(1-x))))
                self.assertGreater(a-err,F(floor,10000))
        A,C=F(54,100),F(29,100)
        s=u*A+v*C
        off=base+u*(h(A)+A-log(3))+v*(h(C)+1-C-log(3))
        for k in [2,3,4]:
            y=s**k
            self.assertLess(log(y/(1-y))+k*v*C/s,-err)
            bonus=-y if k==4 else k*v*C*y/s
            self.assertGreater(off+(1-h(y)+bonus)/k-err,F(12,1000))
        for k in [1,2,3]:
            y=u/3*((2*u+v)/3)**(k-1)
            self.assertLess(y,F(1,2)-err)
            self.assertGreater(base+(1-h(y))/k-err,F(9,100))

    def test_free(self):
        a,b,g=tilted(1,8,1,F(1),True)
        g-=1  # no return observation
        self.assertTrue(1+U<F(1,2)+5*P<F(1,2)+5*U<a)
        self.assertGreater((4*U-F(1,2))/(a-1-U)*g,-F(175,10000))
        self.assertLess(g,0)

    def test_paths(self):
        t=P+q*P*P
        a,b=2*P*(1+q),4*t
        self.assertGreater(log(b/(4*U)),F(207,1000))
        a,b=b,2*P*b+4*P*q*a
        for floor in [131,51]:
            a,b=b,2*P*b+4*P*q*a
            self.assertGreater(log(b/(4*U)),F(floor,1000))
        self.assertGreater(q*P*P/(U+(1-P)*U*U),F(13,100))

    def test_activation(self):
        a,b,_=tilted(2,16,1,F(9,10),False)
        c,d,_=tilted(2,16,1,F(9,10),True)
        self.assertGreater((F(1,2)+6*P-b)/(d-a),F(1,5))
        # Bits u,w,v,x,b,c,y,e. The reservoir permits any local count.
        all_rows=[r for r in product([0,1],repeat=8)
                  if (r[0] or r[1]) and (r[1] or r[2]) and any(r[3:6])]
        for mask in [(3,6),(6,7),(7,0),(1,)]:
            self.assertEqual({int(any(r[i] for i in mask)) for r in all_rows},{0,1})
            all_rows=[r for r in all_rows if any(r[i] for i in mask)==(mask!=(1,))]
        self.assertTrue(all_rows)
        self.assertTrue(all(r[0] for r in all_rows))
