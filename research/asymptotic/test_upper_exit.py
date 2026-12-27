"""Analytic and small-state checks of UPPER_EXIT."""
from unittest import TestCase
from fractions import Fraction as Q
from itertools import product
from math import log2

def F(p,j):
    return p+(1-p)*p**j

def prices(u):
    lo,hi=0.,1.
    x=2**(-1-2*u)
    alpha=(1-u)*log2(8/7)/.3
    for _ in range(55):
        p=(lo+hi)*.5
        if F(p,2)<x*2**alpha:lo=p
        else:hi=p
    return p,alpha,max(0.,log2(F(p,3)/x))

def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):c[i+j]+=x*y
    return c

def diff(a):
    return [i*x for i,x in enumerate(a)][1:]

class UpperExit(TestCase):
    def test_rational(self):
        a=Q('.188')
        b=Q('.14')
        self.assertLess(F(Q(1,9),2),Q(1,8))
        self.assertGreater((F(a,2)*Q(7,8))**5*2**12,1)
        self.assertLess(a**5*2**12,1)
        self.assertGreater(1+a-a*a,Q(8,7))
        self.assertLess(Q(8,7)**1000,2**195)
        self.assertGreater(Q(8,7)**1000,2**192)
        self.assertLess(Q('.81225')**10*8,1)
        self.assertLess((F(Q('.18775'),2)*Q(7,8))**5*2**12,1)
        self.assertLess(F(a,4)**5*2**12,1)
        self.assertGreater((8*F(b,2))**500,2**159)
        self.assertLess(F(b,3)**25*2**69,1)
        self.assertGreater(Q('2.64')*(1+Q(8,81))/(Q('1.036')*Q('1.376')),2)
        self.assertLess(Q('2.65')*Q('1.106')*Q('1.188'),4)
        self.assertGreater(8-42*a*a-88*a**3-324*a**5,0)
        self.assertGreater(-1+8*b-14*b**3-22*b**4-54*b**6,0)
        self.assertLess(2*Q(8,9)**20,Q(1,2))
        p=Q('.18787')
        self.assertGreater((F(p,2)*Q(7,8))**5*2**12,1)
        self.assertLess(F(p,3)**1000*2**2400,2**29)
        self.assertLess(Q(8,7)**1000,2**193)

    def test_crossing(self):
        for v in range(-20,0):
            for h in (1,10,50):
                u=max(0,Q('.70')+Q(v,h))
                psi=u*v-h*(u-Q('.70'))**2/2
                self.assertLessEqual(psi-Q('.70')*v,Q(200,h))
                self.assertGreaterEqual(psi,-Q('.245')*h)
                self.assertGreaterEqual(psi,v-Q(h,2))

    def test_curvature(self):
        f,g=[0,1,1,-1],[0,1,0,1,-1]
        num,den=mul(diff(g),f),mul(diff(f),g)
        self.assertEqual([a-b for a,b in zip(mul(diff(num),den),mul(num,diff(den)))],
                         [0,0,-1,8,0,-14,-22,68,-54,14,1,0])
        points=[]
        for i in range(700,1001):
            u=i/1000
            p,a,b=prices(u)
            x=2**(-1-2*u)
            self.assertLessEqual(p,x)
            self.assertLessEqual(1-p,2**(u-1))
            self.assertLessEqual(F(p,4),x)
            self.assertAlmostEqual(F(p,2),x*2**a)
            points.append(b)
        self.assertEqual(points[-1],0)
        self.assertGreater(points[0],0)
        self.assertTrue(all(x+z>=2*y-1e-12 for x,y,z in zip(points,points[1:],points[2:])))

    def test_envelope(self):
        grid=[(i/1000,*prices(i/1000)[1:]) for i in range(700,1001)]
        for v,c,z in product((-12,0,7,21,34),(0,12,50),(0,15,50)):
            old=[u*v-a*c-b*z-50*(u-.70)**2 for u,a,b in grid]
            best=max(range(len(grid)),key=old.__getitem__)
            self.assertGreaterEqual(old[best]+1e-10,v-4.5)
            for dv,dc,dz in ((1,2,3),(-3,1,0),(0,-2,4),(2,0,-3)):
                if min(c+dc,z+dz)<0:continue
                inc=[u*dv-a*dc-b*dz for u,a,b in grid]
                new=max(x+y for x,y in zip(old,inc))
                lip=abs(dv)+.65*abs(dc)+2*abs(dz)
                # Grid maximizer within one grid step of the true maximizer.
                self.assertLessEqual(new-old[best]-inc[best],lip**2/200+.001*lip+.0001)

    def test_slot_reserve(self):
        for c,h,free in product(range(3),repeat=3):
            edges=[]
            i=0
            for j in [2]*c+[3]*h:
                edges.extend((1<<i)|(1<<(i+k)) for k in range(1,j+1))
                i+=1+j
            # All patterns of negative centers and optional negative leaves.
            for neg in range(1<<(i+free)):
                if any(e&neg==e for e in edges):continue
                cover=0
                for e in edges:
                    center=e&-e
                    cover|=center if not neg&center else e^center
                self.assertLessEqual(cover.bit_count(),c+h+2*neg.bit_count())
                self.assertFalse(cover&neg)
                self.assertTrue(all(e&cover for e in edges))
