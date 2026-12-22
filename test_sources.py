"""Exact rational safety margins for SOURCES.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_masks import (s,w,miss,eta,mu,b,z,cap,eps,log2,deficit,
                        weights,entropy,p,pair_mode,check_flips)
from test_tree_packets import bonus

price=F(81,10000)
g=F(403,100000)
stock=F(3,10000)
lc=F(135,1000)

def lower(q,v):
    # Lower bound min f(x)+vx, x <= q. Check the slope at q.
    if log2(q/(1-q))+eps+v<=0:
        return deficit(q)+v*q
    return v/2-F(694,1000)*v*v/8

def network(i):
    y=F(4,5)**(3-i)*F(4,9)**i
    base=3*log2(F(5,4))+F(i,2)*log2(F(72,100))
    def term(c,r):
        return log2(1-y/c**r)
    if i==1:
        gain=min(term(F(778,1000),1),(term(F(715,1000),1)+term(1,0))/2)
    elif i==2:
        gain=term(F(4,5),2)
    else:
        gain=sum(term(F(885,1000),r) for r in range(4))/4
    m0=F(5*i,9)+F(3-i,5)
    t=y/F(715,1000)**i
    dm=m0-mu+(F(i,9)+F(3-i,5))*t/(1-t)
    return base+gain-lc*dm-price*(3-m0)

class Sources(TestCase):
    def test_network(self):
        self.assertLess(F(15,2)*(F(1,3)-log2(F(5,4))+price*F(4,5)),lc)
        for i in range(1,4):
            self.assertGreater(network(i),F(13,1000)+stock)
        outside=F(1,4)+lc*F(223,1000)+price*F(4,9)
        self.assertGreater(2*outside,F(1,3)+lc*F(667,1000))
        self.assertGreater(F(2,3)-2*outside-lc*F(396,1000)-stock,F(45,1000))
        self.assertGreater(F(1,3)-outside-lc*F(63,1000)-stock,F(40,1000))
        self.assertLess(F(2,3)+2*outside+lc*F(111,100)+stock*F(2308,1000),F(14,10))

    def test_mixed(self):
        tested=0
        for i,j,k,r in product(range(7),repeat=4):
            n=i+j+k+r
            if not 1<=n<=6 or not i+j+k:
                continue
            if not k+r and ((i==0 and j<=3) or (i==1 and j<=1)):
                continue
            u=s**i * miss(2)**j * miss(1)**k / (2+z)**r
            v=price*(i+j+k)
            target=b*i+g*(j+r+5*k)+price*((3-mu)*i+(4-eta)*(j+k))
            if n==6:
                self.assertGreater(lower(u,v-1),target)
            else:
                self.assertGreater(lower(u,v+w*i),target)
                if i:
                    self.assertGreater(lower(u*(1-w)/2,v),target)
            tested+=1
        self.assertGreater(tested,180)

    def test_ordinary(self):
        self.assertGreater(bonus(price),g)
        self.assertGreater(F(1,20),5*g+3*price)
        # Singleton ordinary at its true miss, or at least three old bits.
        self.assertGreater(deficit(s)+s*(w+price),b+price*(3-mu))
        self.assertGreater(lower(s*cap**3,w+price),b+price*(3-mu))
        self.assertGreater(lower(s*(1-w)/2,price),b+price*(3-mu))
        # Exempted groupings become protected with enough padding.
        for i,j,n in [(0,3,1),(1,1,1)]:
            u=s**i*miss(2)**j*cap**n
            cost=b*i+g*j+price*((3-mu)*i+(4-eta)*j)
            self.assertGreater(lower(u,w*i+price*(i+j)),cost)

    def test_pure(self):
        for m in [2,8,14]:
            self.assertGreater(deficit(miss(m))+price*miss(m),g+price*(4-eta))
        q=weights()
        y=q[0]+F(3,10)*q[1]
        law={x:[0,q[1]*F(7,20),q[2]/3,q[3]][x.bit_count()]
             for x in range(8) if x&3}
        gain=deficit(y)+(1-y)+entropy(list(law.values())+[q[0],F(3,10)*q[1]])-eps-entropy(p.values())
        self.assertGreater(gain,g+price*(4-eta))
        law,pay,_=pair_mode(8,8,F(39,61))
        check_flips(self,law,8)
        self.assertGreater(pay,2*(g+price*(4-eta)))

    def test_sparse_filter(self):
        self.assertGreater(deficit(F(46,100)),g)
        residual=F(29,100000)-F(14,10)*F(1,10000)
        self.assertGreater(residual*F(46,100)/g/10,F(16,10000))
        self.assertGreater(lower(s*(1-w)/2*miss(2),2*price),b+g+price*(7-mu-eta))

    def test_totals(self):
        self.assertGreater(.11-price*F(8,3),.088)
        self.assertGreater(.223-price*5-.045*lc,.17)
        self.assertGreater(1/3-1.11*lc-2.308*stock,.18)
        self.assertGreater(2/15-.2*lc-1.308*stock,.10)
        self.assertGreater(1/15-.27*lc,.03)
        self.assertLess(.271*lc,.037)
        self.assertLess(.271+.045*3.5+1.11*.31+.396*3.5+.667*3.6+
                        .502*3.5+.223*10.5+.2*.38+.27*1.24,10)
        self.assertLess(10.5*10+10.5+3+4*(.43+.31+2.48)+
                        2*(3.5+.31+.38)+3.6+.1+1.24,240)
