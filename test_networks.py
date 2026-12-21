"""Numerical and rational cross-checks for NETWORKS.md."""
from fractions import Fraction as Q
from math import log2 as lg
from unittest import TestCase

def fail(d,j=0):
    return Q(4,5)**(3-d)*Q(4,9)**d*Q(36, 100)**j/Q(488, 1000)**j

def score(d,j,u,bank):
    base = 3*lg(1.25)+d/2*lg(.72)+j*(2*lg(1.25)+1/3+lg(.488))
    base += u*(.5*lg(.72)+lg(1.25)-1/3+bank)
    def term(c,r):
        return lg(1-float(fail(d,j))/c**r)
    if d==3:
        extra = sum(term(.885,r) for r in range(4-u))/(4-u)
    elif d==2:
        extra = term(.8,2-u)
    elif u:
        extra = term(1,0)
    else:
        extra = min(term(.778,1), (term(.715,0)+term(.715,1))/2)
    return (base+extra)/(1+j)

class Networks(TestCase):
    def test_insertion(self):
        for a,c in enumerate([Q(715,1000),Q(4,5),Q(885,1000)],1):
            for d in range(a,4):
                self.assertLessEqual(fail(d)/c**(d-1),1-c)
        for d in [2,3]:
            self.assertLess(fail(d)/Q(715,1000)**(d-1),Q(222,1000))
    def test_star(self):
        for j in range(1,4):
            p=.488**j-.512*.36**j
            self.assertGreater(3*lg(1.25)+(j*(1/3-lg(1.25))+lg(p))/(j+1),.11)
    def test_table(self):
        for d in range(1,4):
            for j in range(4-d):
                for u in range(d+1):
                    self.assertGreater(score(d,j,u,.25),.0719)
                    if d==3 and u>=2:
                        self.assertLess(score(d,j,u,1/6),0)
                    else:
                        self.assertGreater(score(d,j,u,1/6),.0215)
    def test_negative_examples(self):
        for n,masks,upper in [(4,[7,9],-.002416),(6,[7,9,18,36],-.12278)]:
            z=sum(Q(1,4)**x.bit_count() for x in range(1<<n)
                  if all(x & mask for mask in masks))
            bank=0 if n==4 else .5
            self.assertLess(len(masks)-n/3+lg(z)+bank,upper)
    def test_startup(self):
        self.assertLess(2-3*.270715+1/2200,1.19)
        self.assertGreater(12-3*2.19-4,1)
        self.assertLess(.271+.111*.268+1.23*.241,.60)
        self.assertLess(10.5*.60+3+4*.241+2*.269,12)

    def test_center_comparisons(self):
        def f(x):
            return 1+x*lg(x)+(1-x)*lg(1-x)
        for k in range(1,5):
            for c in range(k+1):
                y=.585**(k-c)*(36/61)**c
                w=.179*(k-c)+c/9
                goal=(1-lg(1+2**(-.179)))*(k-c)+.054*c
                if k==1:
                    self.assertGreaterEqual(1-lg(1+2**(-w)),goal)
                elif k<=3:
                    self.assertLess(lg(y/(1-y))+w,0)
                    self.assertGreater(f(y)+w*y,goal)
                else:
                    self.assertGreater(f(y)-y,goal)
                if k<4 and k>c:
                    self.assertGreater(f(y*.4105),goal)
    def test_new_stop(self):
        self.assertLess(.271+.111+1.23*.121,.531)
        self.assertLess(10.5*.531+3+4*.241+2*1.121,12)
        self.assertLess(.20+.086*1.23+3*.0003948,1/3)
        self.assertLess(.8*4/60,.054)
        self.assertLess(.002417+.086*.111+.0003948,.8/60)

    def test_component_bound(self):
        for d in range(1,4):
            for j in range(4-d):
                for u in range(d):
                    r=d-u
                    self.assertGreater((1+j)*score(d,j,u,1/6),.0208+.0715*(r-2))
        self.assertGreater(7*.0208-2*.0715,0)
    def test_path(self):
        a,b=1,1-64/729
        for i in range(1,7):
            value=i*(3*lg(1.25)+1.5*lg(.72))+(i+2)*(.5*lg(.72)+lg(1.25)-1/6)+lg(b)
            self.assertEqual(value>0,i>=6)
            a,b=b,b-a*64/729

    def test_triangle_moves(self):
        for mean,f,bank in [(Q(1845,949),3,Q(1,3)),(Q(12,7),2,Q(2,3))]:
            self.assertEqual(3-4+Q(f,3)+bank,Q(1,3))
            self.assertTrue(-1.06<mean-2-Q(f,3)<-.55)
        self.assertLess(1.06+.111,1.23)

    def test_reduced_exceptions(self):
        for d in [1,2]:
            for j in range(4-d):
                for u in range(d):
                    base=(1+j)*score(d,j,u,1/6)
                    self.assertGreater(base,.072 if d-u==1 else .0827)
                    if d-u==2:
                        p=float(fail(d,j))
                        self.assertGreater(base+lg((1-p/.885**2)/(1-p/.8**2)),.16)
        self.assertGreater(2*.0208-.143+.072+.0507,0)
        self.assertGreater(4*.0208-.143+.0827-.0208,0)

    def test_six_center_trees(self):
        # Path, arms of lengths 1+1+3 and 1+2+2, two branching vertices.
        for parent in [(0,1,2,3,4),(0,0,0,3,4),(0,0,0,2,3),(0,0,0,1,1)]:
            edges=[(1<<i)|(1<<p) for i,p in enumerate(parent,1)]
            prob=sum((-Q(64,729))**s.bit_count() for s in range(64)
                     if not any(s&e==e for e in edges))
            surplus=6*(3*lg(1.25)+1.5*lg(.72))+8*(.5*lg(.72)+lg(1.25)-1/6)+lg(prob)
            self.assertGreater(surplus,.00352)
