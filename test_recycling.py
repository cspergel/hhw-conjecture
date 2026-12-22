"""Local rational checks for RECYCLING.md. No tree enumeration."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_masks import (ordinary, p, z, b, rho, eta, mu, log2, eps,
                        entropy, deficit, pair_mode, miss)
from test_sources import g, price
from test_tree_packets import conv


def histogram(law):
    return [sum(v for x,v in law.items() if x.bit_count()==i)
            for i in range(1,max(map(int.bit_count, law))+1)]


def counts(law,mask=0):
    return histogram({x:1 for x in law if not x&mask})


m=counts(p)
w=counts(p,2)


def check_ratios(case, factors):
    for x,y in zip(factors,factors[1:]):
        if x:
            case.assertGreaterEqual(z*y,rho*x)


def release(case,h,l):
    mass=[x*y for x,y in zip(h,l)]
    a=[F(x,y) if y else 0 for x,y in zip(conv(mass,m),conv(h,m))]
    check_ratios(case,a)
    den=num=0
    for i,x in enumerate(mass):
        if not x:
            continue
        for j,y in enumerate(m):
            q=x*y*z**(i+j)
            den+=q
            num+=q*log2(l[i]/a[i+j])
    return num/den


class Recycling(TestCase):
    def test_modes(self):
        self.assertEqual(m,[1,5,4,1])
        self.assertEqual(w,[1,3,1])
        for mask,beta in [(2,F(127,100)),(8,F(4,5))]:
            n=conv(m,m)
            d=conv(w,counts(p,mask))+[0,0]
            h=[x-y for x,y in zip(n,d)]
            l=[beta**i if x else 0 for i,x in enumerate(d)]
            t=[F(x-y*u,v) if v else 0 for x,y,u,v in zip(n,d,l,h)]
            check_ratios(self,l[:5])
            check_ratios(self,t)
            den=sum(x*z**i for i,x in enumerate(n))
            prob=loss=0
            for i,(x,y,u,v) in enumerate(zip(d,h,l,t)):
                self.assertEqual(x*u+y*v,n[i])
                prob+=x*u*z**i/den
                for count,ratio in [(x,u),(y,v)]:
                    if count:
                        self.assertGreater(ratio,0)
                        loss+=count*ratio*z**i*(log2(ratio)+eps)/den
            birth=deficit(prob)-loss
            if mask==2:
                self.assertGreater(birth,F(9403,10**6))
                self.assertGreater(release(self,w,l[:3]),F(7764,10**6))
                self.assertGreater(release(self,h,t),F(4796,10**6))
            else:
                self.assertGreater(birth,F(10949,10**6))
                self.assertGreater(birth-(1-prob)*g,2*g+F(42,100000))
                self.assertGreater(release(self,d[:5],l[:5]),F(8607,10**6))

    def test_ordinary_mix(self):
        D=conv(histogram(ordinary),histogram(p))
        for mask,u,bound in [(2,F(21,100),125),(8,F(29,100),171)]:
            N,L=[0]*6,[0]*6
            for x,y in product(ordinary,p):
                i=x.bit_count()+y.bit_count()-2
                if x&1 or y&mask:
                    N[i]+=1
                else:
                    L[i]+=1+(x==6)
            Z=[(1-u)*x+u*y for x,y in zip(N,L)]
            ratios=[x/y for x,y in zip(D,Z)]
            for x,y in zip(ratios,ratios[1:]):
                self.assertGreater(y,rho*x)
            gain=1+sum(x*log2(y/x) for x,y in zip(D,Z))
            gain-=entropy(ordinary.values())+entropy(p.values())
            self.assertGreater(gain,F(bound,1000))
            target=b+g+price*(7-mu-eta)
            self.assertLess(target,F(12256,100000))
            self.assertGreater(gain-target,F(24 if mask==2 else 480,10000))

    def test_large_query(self):
        cap=(1/(1+rho))**10
        self.assertLess(cap,F(1,2))
        self.assertGreater(deficit(cap)-cap,F(66,1000))

    def test_disjoint_attempts(self):
        law,_,_=pair_mode(2,2,F(628,372))
        for hit,mask in [(False,2),(True,8)]:
            q={x:v for x,v in law.items() if bool(x&34)==hit}
            rate=miss(mask)*sum(v for x,v in q.items() if not x&4)/sum(q.values())
            self.assertTrue(F(46,100)<rate<F(54,100))
        self.assertGreater(F(46,100)*F(15,100000)/g/5,F(34,10000))
