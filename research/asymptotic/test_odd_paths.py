"""Local exhaustive checks for ODD_PATHS, independent of the asymptotic proof."""
from itertools import product
from unittest import TestCase
from test_network import Q,p,unit,logbounds

def mass(edges,forced,b):
    # Enumerate all labels including interior ones, with endpoints fixed if forced.
    return sum(b**sum(bits)*(1-b)**(edges+1-sum(bits))
               for bits in product(range(2),repeat=edges+1)
               if all(bits[i] for i in forced)
               and all(x or y for x,y in zip(bits,bits[1:])))

class Paths(TestCase):
    def test_ratio(self):
        for forced in ([],[0],[-1],[0,-1]):
            a=mass(1,forced,p)
            for m in range(1,6):
                e=2*m+1
                b=mass(e,forced,p)
                # Coupling bounds numerator and denominator perturbations.
                ratio=4**m*(b-Q(e+1,unit))/(a+Q(2,unit))
                self.assertGreater(logbounds(ratio)[0],-Q('.182')*m)
                if m==1:print('forced',forced,'log ratio lower',float(logbounds(ratio)[0]))
        q=1-p
        bad=4*p*p*(1+2*q-q*q)/(1-q*q)
        self.assertLess(logbounds(bad)[1],-Q('.26'))

    def test_restrictions(self):
        # x b c y, with * unassigned. Every lift must satisfy all edges.
        for pattern in ('1*1*','*1*1','01*1','1*10','*1**','**1*'):
            for bits in product(range(2),repeat=4):
                if any(a!='*' and int(a)!=b for a,b in zip(pattern,bits)):continue
                x,b,c,y=bits
                if pattern=='*1**' and not(c or y):continue
                if pattern=='**1*' and not(x or b):continue
                self.assertTrue((x or b) and (b or c) and (c or y))
        # A center miss is exactly the two additional middle pairs.
        for bits in product(range(2),repeat=8):
            x,b,c,y,u,e,f,v=bits
            original=(x or b) and (c or y) and (u or e) and (f or v) and (b or c) and (e or f)
            self.assertEqual(original,all(i or j for row in (bits[:4],bits[4:]) for i,j in zip(row,row[1:])))

    def test_flow(self):
        for j in range(1,25):
            for x in range(2*j+1):
                for q in range(2*j-x+1):
                    v=2*j-x-q
                    self.assertEqual(390*x+182*v-650*j-540*q,208*x-286*j-722*q)
        for outside_x,outside_y in [(0,0),(0,1),(1,0)]:
            cleanup=outside_y
            after=1-outside_y
            self.assertEqual(after+2*cleanup+outside_x,outside_x+outside_y+1)

    def test_rates(self):
        lam=Q('.083')
        self.assertGreater(Q(2,3)-2*lam/3-Q('.0225'),Q('.58'))
        self.assertGreater(-Q(1,3)-2*lam/3,-Q('.39'))
        self.assertLess(Q(1,3)+Q('.270715'),1)
        self.assertLess(Q('.402')/6000-Q('.286')*(Q('.02')-Q(1,6000)),0)
        self.assertLess(Q('.0001')+5*Q('.65'),9*Q('.39'))
        self.assertLess(30*Q('1.271')+Q('.191')*3001+6*5+20,976)

    def test_event_bound(self):
        for s in range(3):
            self.assertGreater(Q(2,3)*(1-Q('.083'))-Q('.0225')*(3-s),Q('.535')+Q('.022')*s)
            self.assertLess(228*s-510+65-15,0)
        for s in range(5):
            self.assertLessEqual(228*s-510,{3:174,4:402}.get(s,0))
        for s in range(3):
            self.assertLessEqual(228*s-230,226*(s==2))
        self.assertLess(228-865,0)
        self.assertLess(65-110,0)
        self.assertEqual(162+65,227)
        for x,v,q in product(range(6),repeat=3):
            if (x+v+q)%2==0:
                j=(x+v+q)//2
                self.assertEqual(390*x+182*v-650*j-540*q,65*x-143*v-865*q)

