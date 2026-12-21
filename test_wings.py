"""Rational checks for WINGS.md, using certified lower log endpoints."""
from fractions import Fraction as F
from unittest import TestCase
from itertools import product
from test_tree_packets import log2, eps, entropy, deficit

z=F(235,1000)
states=[i for i in range(16) if i&7 and i&9]  # x,a,b,y
Z=sum(z**i.bit_count() for i in states)
p={i:z**i.bit_count()/Z for i in states}
eta=sum(i.bit_count()*p[i] for i in states)
mu=F(1270715,10**6)
B=F(86726,10**6)
cost=F(5,1000)
center=F(50,1000)

def miss(mask):
    return sum(p[i] for i in states if not i&mask)

def weights():
    return [sum(p[i] for i in states if i.bit_count()==k) for k in range(1,5)]

class Wings(TestCase):
    def test_accounting(self):
        self.assertLess(eta,2)
        self.assertTrue(0<(eta-mu-F(1,3))/(mu-1)<F(308,1000))
        self.assertLess(eta-1-mu,-F(55,100))
        self.assertTrue(-F(106,100)<eta-F(8,3)<-F(55,100))
        self.assertTrue(-1<F(1254,485)-eta-F(4,3)<0)
        self.assertLess(2*eta-F(2,3)-entropy(p.values())+eps,F(362,10**5))
        self.assertLess(F(362,10**5)+F(3948,10**7)*F(1308,1000),F(44,10000))
        self.assertLess(11*F(44,10000),center)
        self.assertLess(F(271,1000)+F(45,1000)+F(111,100)*F(121,1000),F(46,100))
        self.assertLess(F(1,5)+F(86,1000)*F(111,100)+F(3948,10**7)*F(3308,1000),F(1,3))

    def test_pure(self):
        self.assertLess(miss(2),F(731,1000))
        for mask in [2,8,14]:
            self.assertGreater(deficit(miss(mask)),cost)
        for mask in [6,10,12]:
            y=miss(mask)
            q=weights()
            # Entropy of the canonically oriented patterns after projection.
            h=entropy(q)+q[1]*entropy([F(1,5),F(4,5)])+q[2]
            gain=deficit(y)+2*(1-y)+h-entropy(p.values())-2*eps
            self.assertGreater(gain,cost)
        for k in range(3,7):
            y=miss(2)**k
            self.assertGreater(deficit(y)-(y if k==6 else 0),k*cost)
        self.assertGreater(deficit(miss(6)*miss(2)),2*cost)

    def test_two_fresh(self):
        for i,j,bias in [(2,2,628),(2,8,394),(8,8,289)]:
            t=F(bias,1000)
            gain=0
            for r in range(2,9):
                group=[(x,y) for x,y in product(states,repeat=2)
                       if x.bit_count()+y.bit_count()==r]
                q=F(sum(not(x&i or y&j) for x,y in group),len(group))
                gain+=len(group)*z**r/Z**2*log2(2*(t*q+(1-t)*(1-q)))
            self.assertGreater(gain,2*cost)


    def test_mixed_new(self):
        for k,h,c,r in product(range(7),repeat=4):
            # ordinary triples, new noncenter, new center, returning center
            n=k+h+c+r
            if not 1<=n<=6 or not h+c+r:
                continue
            if n<6 and not k+c+r and h<=2:
                continue
            u=F(585,1000)**k*miss(2)**h*miss(1)**c*(1/(2+z))**r
            goal=k*B+(h+r)*cost+c*center
            self.assertLess(u,F(1,2))
            if n==6:
                self.assertGreater(deficit(u)-u,goal)
            else:
                v=F(179,1000)*k
                self.assertLess(log2(u/(1-u))+eps+v,0)
                self.assertGreater(deficit(u)+v*u,goal)
                if k:
                    self.assertGreater(deficit(u*F(4105,10000)),goal)
