"""Local certificates for RESTART.md."""
from unittest import TestCase
from fractions import Fraction as F
from itertools import combinations_with_replacement
from math import prod
from test_lineage import (W,zero,law,residual,subs,rows,price,z,deficit,lower,cap,g)
from test_tree_packets import log2,eps

triangle=('xb','xy','byv')
spare=F(17,1000)
bound=F(928,1000)
free=1/(1+z)
leaf=zero(W,'b')
both=zero(W,'by')
mean=sum((3-len(s))*p for s,p in law(W).items())


class Restart(TestCase):
    def test_triangle(self):
        for pool in subs('xbyv'):
            if not pool:
                continue
            u=zero(triangle,pool)
            if u<=F(248,1000):
                continue
            self.assertLess(u,F(648,1000))
            left=residual(triangle,pool)
            if pool=={'v'}:
                self.assertEqual(left,{frozenset(c) for c in ('xb','xy','by')})
            else:
                self.assertEqual(len(left),1)
                self.assertEqual(len(next(iter(left))),2)
        self.assertGreater(2-log2(F(3))-eps,spare+F(433,10000))
        self.assertLess(3/(3+z),bound)
        self.assertLess(2/(2+z),bound)

    def test_no_outside(self):
        for u,k in [(free,1),(free**2,2),(leaf,2),(both,2)]:
            self.assertGreater(deficit(u),price*k*(1-u))
        self.assertGreater(lower(zero(W,'x'),4*price),4*price)
        self.assertGreater(lower(leaf*both,4*price),4*price)
        for i,j,L,credit in [(2,0,leaf,21480),(1,2,leaf,17400),
                              (0,4,leaf,0),(0,3,leaf,43300),
                              (1,1,leaf,0),(1,1,both,17400)]:
            u=L**i*free**j
            E=i*mean+j*free
            C=i*(1+free if L==leaf else 2)+j
            self.assertGreater(deficit(u)+(1-u)*F(credit,10**6),price*(E-u*C))
            self.assertGreater(lower(u*bound,spare+price*C),price*E)
            if 2*i+j==4 or L==both:
                self.assertGreater(lower(u*cap,price*C),price*E)
            else:
                self.assertGreater(lower(u*cap,price),price*u)
        self.assertGreater(lower(both*free**2,4*price),4*price)

    def test_mixed(self):
        for k,c in [(3,F(569,1000)),(4,F(493,1000))]:
            for n in range(1,4):
                for keys in combinations_with_replacement(rows,n):
                    u=c*prod(rows[x][0] for x in keys)
                    v=sum(rows[x][1] for x in keys)
                    need=sum(rows[x][2]+(4*g+3*price if x=='X' else 0) for x in keys)
                    if keys==('K',) and k==3:
                        for prob,E,C in [(leaf*free,mean+free,2+free),
                                         (both*free,mean+free,3),
                                         (free**3,3*free,3)]:
                            self.assertGreater(lower(prob*rows['K'][0],v+C*price),need+price*E)
                        self.assertGreater(lower(zero(W,'x'),3*price),need+3*price)
                        continue
                    self.assertGreater(lower(u,v+k*price),need+k*price,(k,keys))
            for n in range(4,7):
                for i in range(n+1):
                    u=c*F(585,1000)**i*F(776,1000)**(n-i)
                    self.assertGreater(lower(u,k*price),F(111,1000)*i+F(51,1000)*(n-i)+k*price)
