"""Exact local checks for FRESH_PAIRS.md, independent of the asymptotic argument."""
from itertools import product
from unittest import TestCase
from test_network import Q, p, unit, cases, logbounds

d=Q('.270715')
r=Q(2,3)-d

class Fresh(TestCase):
    def test_counter(self):
        self.assertGreater(d/(3*r),Q('.2278'))
        # Integer lattice in units of 1/3,000,000 over the full period.
        from math import gcd
        a,b=int(d*3000000),int(r*3000000)
        e=h=m=0
        for _ in range((a+b)//gcd(a,b)):
            if e>=0:
                e-=a
                h+=1
            else:
                e+=b
                m+=1
            self.assertTrue(-a<=e<b)
            self.assertEqual(m*b-h*a,e)
        self.assertEqual(e,0)
        print('counter period',h+m,'hits',h,'misses',m)

    def test_network_prices(self):
        margins=[]
        for value,(i,j,a) in cases():
            for special in range(min(a,1)+1):
                adjusted=value+Q(10*a-34*special,1000*(1+j))
                self.assertGreater(adjusted,Q('.003'))
                margins.append((adjusted,(i,j,a,special)))
        v,key=min(margins)
        self.assertEqual(key,(3,0,1,1))
        print('price cases',len(margins),'minimum lower bound',float(v),key)

    def test_accounting(self):
        # Counts of surviving distinguished, surviving ordinary, three
        # removal channels, and distinguished losses within each channel.
        for star,ordinary,R,z,c in product(range(5),repeat=5):
            total=star+ordinary+R+z+2*c
            for lost in range(R+z+c+1):
                hits=star+lost
                self.assertLessEqual(226*star+260*ordinary-226*hits,
                                     260*(total-hits)-226*R-486*c-226*z)
        self.assertEqual(412-226+65,251)
        self.assertEqual(390-486+65,-31)
        for s in range(5):
            self.assertLessEqual(238*s-510,{3:204,4:442}.get(s,0))
            if s<=2:
                self.assertLessEqual(238*s-510+50,16*(s==2))
                self.assertLessEqual(238*s-230,[0,8,246][s])
        self.assertLess(238-865,0)
        self.assertLess(Q('.0001')+5*Q('.65')+14*Q('.226'),17*Q('.39'))
        self.assertLess(14*d/r,10)
        self.assertLess(48*Q('1.271')+Q('.191')*3001+6*8+20,968)
        for a,b in [(5,5),(3,8),(Q('1.8'),14)]:
            self.assertGreater(a*b,Q('23.1'))

    def test_schedule(self):
        # Lower and upper finite sums over the four real bits.
        low=high=moment=0
        upper=p+Q(1,unit)
        for x,y,z,t in product([0,1],repeat=4):
            if not ((x or y or z) and (x or t)):continue
            k=x+y+z+t
            lo=p**k*(1-upper)**(4-k)
            low+=lo
            high+=upper**k*(1-p)**(4-k)
            moment+=k*lo
        self.assertLess(2+logbounds(high)[1],Q('-.032'))
        print('old score upper',float(2+logbounds(high)[1]))
        self.assertGreater((r*(moment/high-4*upper)+d*(1+d-5*upper))/(r+d),Q('.677'))
        self.assertLess((4*r+5*d)/(r+d),Q('4.41'))
        self.assertLess(1-3*p,Q('.428'))
        self.assertLess(Q('.428')/Q('.677'),Q('.633'))
        self.assertLess(Q('.633')*Q('4.41')+Q('.003'),Q('2.80'))

    def test_cancellation(self):
        # Triple a,b,c, query a,t. Optional ordinary link b,y.
        for linked in (False,True):
            for b,c,y in product([0,1],repeat=3):
                if not (b if linked else (b or c)):continue
                a=t=0
                self.assertFalse(a or t)
                self.assertTrue(a or b or c)
                if linked:self.assertTrue(b or y)
            credit=1 if linked else 2
            removed=2 if linked else 1
            self.assertEqual(credit-2-1+removed,0)
        self.assertLess(-1+d+4+Q(2,3),5)
        self.assertGreater(Q('.499')*Q('.00039'),Q('.0001'))
        self.assertLess(48*Q('1.271')+Q('.191')*3001+6*8+20,923)

