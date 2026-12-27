"""Rational enclosures of the entropy margins used in DEFERRED."""
from fractions import Fraction as F
from unittest import TestCase
from test_packets import law,mu,s,w

def ln_unit(a):
    assert 1<=a<=2
    t=(a-1)/(a+1)
    lo=2*sum(t**j/j for j in range(1,40,2))
    return lo,lo+2*t**41/(41*(1-t*t))

l2,h2=ln_unit(F(2))
def logbounds(x):
    x=F(x)
    assert x>0
    k=0
    while x<1:x*=2;k-=1
    while x>2:x/=2;k+=1
    lo,hi=ln_unit(x)
    return k+lo/h2,k+hi/l2

def Hlo(probs):
    return -sum(p*logbounds(p)[1] for p in probs)
def deficit(x):
    return 1+x*logbounds(x)[0]+(1-x)*logbounds(1-x)[0]

class Margins(TestCase):
    def test_packets_exact(self):
        # Bisect the unique root y^1000=2^(-179).
        a,b=F(0),F(1)
        for _ in range(32):
            t=(a+b)/2
            if t**1000*2**179<1:a=t
            else:b=t
        low=1-logbounds(1+b)[1]
        high=1-logbounds(1+a)[0]
        self.assertGreater(Hlo(law.values())+low-2*mu,F('0.0003948'))
        for k in (2,3):
            u=s**k
            self.assertGreater(deficit(u)+k*w*u,k*high)
            self.assertLess(logbounds(u/(1-u))[1]+k*w,0)
        for k in (1,2,3):
            u=s**k*(1-w)/2
            self.assertGreater(deficit(u),k*high)
            self.assertGreater(logbounds(u/(1-u))[0],-4)
        self.assertGreater(deficit(s**4)-s**4,4*high)
        self.assertGreater(logbounds(s**4/(1-s**4))[0]-1,-4)
    def test_exterior(self):
        self.assertGreater(Hlo([F(1,3),F(2,3)])+F(4,3)+logbounds(6)[0]/3-F(8,3),F('.4435'))
        for x in (F(1,11),F(1,3)):
            self.assertGreater(Hlo([x,1-x])-2*x-F(1,3),-F('.082'))

