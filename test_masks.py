"""Certificates for MASKS. Rational intervals inherited from test_tree_packets."""
from fractions import Fraction as F
from itertools import product
from math import comb
from unittest import TestCase

from test_tree_packets import deficit, entropy, eps, log2
from test_wings import states, weights, p, z, miss, eta, mu, Z

cap=F(853,1000)
rho=1/cap-1
s=F(585,1000)
w=F(177,1000)
g=F(42,10000)
b=F(85788,10**6)  # upper target for ordinary packet
c=s*w*rho
d=(mu-1-s*w-2*c)/2
ordinary={1:1-s-2*d-c,2:s*(1-w)/2,4:s*(1-w)/2,
          3:d,5:d,6:s*w,7:c}

def check_flips(t,law,bits):
    for x,prob in law.items():
        for j in range(bits):
            if not (x>>j)&1:
                t.assertGreaterEqual(law[x|(1<<j)],rho*prob)

def pair_mode(i,j,odds):
    out={}
    gain=zero=0
    for r in range(2,9):
        group=[(x,y) for x,y in product(states,repeat=2)
               if x.bit_count()+y.bit_count()==r]
        q=F(sum(not(x&i or y&j) for x,y in group),len(group))
        a=odds*q+1-q
        m=len(group)*z**r/Z**2
        gain+=m*log2(2*a/(1+odds))
        zero+=m*odds*q/a
        for x,y in group:
            out[x+16*y]=p[x]*p[y]*(1 if x&i or y&j else odds)/a
    return out,gain,zero

class Masks(TestCase):
    def test_ordinary(self):
        self.assertEqual(sum(ordinary.values()),1)
        self.assertEqual(sum(x.bit_count()*v for x,v in ordinary.items()),mu)
        check_flips(self,ordinary,3)
        self.assertGreater(w/(1-w),rho)
        # b brackets B(w) from above, b - 2e-6 from below.
        # B(w) = min f(y)+wy. Tangent at a nearby rational y.
        y=F(46936665,10**8)
        upper=deficit(y)+eps+w*y
        slope=w+log2(y/(1-y))
        lower=upper-2*eps-abs(slope)
        self.assertLess(upper,b)
        self.assertGreater(lower,b-F(2,10**6))
        self.assertGreater(entropy(ordinary.values())-eps+lower-2*mu,F(3,10000))
        for i in [2,3]:
            u=s**i
            self.assertLess(log2(u/(1-u))+eps+i*w,0)
            self.assertGreater(deficit(u)+i*w*u,b*i)
        self.assertGreater(deficit(s**4)-s**4,4*b)

    def test_mixed(self):
        for i,j,k,r in product(range(7),repeat=4):
            n=i+j+k+r
            if n==0 or n>6 or n<6 and not i+k+r and j<=2:
                continue
            u=s**i*miss(2)**j*miss(1)**k*(1/(2+z))**r
            need=b*i+F(1,20)*k+g*(j+r)
            if n==6:
                self.assertGreater(deficit(u)-u,need)
            else:
                if i:
                    self.assertGreater(deficit(u*(1-w)/2),need)
                if i==n:
                    continue
                self.assertLess(log2(u/(1-u))+eps+i*w,0)
                self.assertGreater(deficit(u)+i*w*u,need)

    def test_two(self):
        for i,j,t in [(2,2,628),(2,8,394),(8,8,430)]:
            law,gain,_=pair_mode(i,j,F(t,1000-t))
            self.assertEqual(sum(law.values()),1)
            self.assertGreater(gain,2*g)
            if i==j==2:
                for x,prob in law.items():
                    if x&34:
                        for k in range(8):
                            if not (x>>k)&1:
                                self.assertGreaterEqual(law[x|(1<<k)],rho*prob)
            else:
                check_flips(self,law,8)
        law,_,u=pair_mode(2,2,F(3,4))
        check_flips(self,law,8)
        debt=sum(v*(log2(v/(p[x%16]*p[x//16]))+eps) for x,v in law.items())
        self.assertLess(cap*u,F(1,2))
        self.assertGreater(deficit(cap*u)-debt,2*g)

    def test_projection(self):
        h=F(3,10)
        q=weights()
        y=q[0]+h*q[1]
        # On a hit the projected free bit plus a positive pair have weights 1,2,3.
        law={x:[0,q[1]*(1-h)/2,q[2]/3,q[3]][x.bit_count()]
             for x in range(8) if x&3}
        self.assertEqual(sum(law.values()),1-y)
        check_flips(self,law,3)
        self.assertGreater(h*q[1]/q[0],rho)
        H=entropy(list(law.values())+[q[0],h*q[1]])-eps
        self.assertGreater(deficit(y)+(1-y)+H-entropy(p.values()),g)

    def test_sparse(self):
        for mask,width in [(2,3),(8,2),(6,1),(10,1),(14,0)]:
            u=cap**width*miss(mask)
            self.assertLess(u,F(1,2))
            self.assertGreater(deficit(u),g)
        for mask in [2,8]:
            self.assertGreater(deficit(miss(mask)),g)
        self.assertGreater(deficit(miss(2)*miss(6)),2*g)

    def test_ledger(self):
        self.assertLess(2*eta-F(2,3)-entropy(p.values())+eps+F(3,10000)*F(1308,1000),g)
        self.assertGreater(F(1,20)-g,10*g)
        # Four-set law, rational with exact mean, close to Gibbs at .234.
        z4=F(234,1000)
        t=[comb(4,i)*z4**i/((1+z4)**4-1) for i in range(1,5)]
        diff=F(4,3)-sum((i+1)*x for i,x in enumerate(t))
        t[0]-=diff
        t[1]+=diff
        law={x:t[x.bit_count()-1]/comb(4,x.bit_count()) for x in range(1,16)}
        check_flips(self,law,4)
        self.assertGreater(entropy(law.values())-eps-3,F(11,100))
