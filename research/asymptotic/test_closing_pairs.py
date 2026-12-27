"""Rational and finite checks for CLOSING_PAIRS."""
from unittest import TestCase
from fractions import Fraction as Q

class Closing(TestCase):
    def test_prices(self):
        z=Q('.50954')
        s=1-z
        R=z/s
        r=Q('1.0322')
        for base,rate,full in [(s,r,R),(Q('.485'),Q('.515')/Q('.485'),Q('.515')/Q('.485'))]:
            self.assertGreater(rate**2,(full/rate))
            self.assertGreater(rate**5,full*(1+Q('.185')**2))
            self.assertLess((Q('1.185')*full**2/rate**6*(full/rate)**2)**10*base,1)
            self.assertGreater(base**10,Q(1,2)**11)
        p=Q('.185')
        self.assertGreater(1/(1+p*(1-p)**2),Q('.89'))
        self.assertGreater((Q(10,11)-Q('.625'))*Q('2.8')*(Q('.89')-Q('.515'))**2,Q('.1'))
        A=Q('2.465')
        self.assertLess(2-A*z+A*A/5600,Q('.746'))
        self.assertLess(3-A*z-24*(z-Q('.4571'))+(A+24)**2/5600,Q('.746'))
        for k in range(4,8):
            h=1-Q('.816')**k
            price=k if k<7 else 4+24*Q('.816')
            self.assertLess(price-A*h-1400*(h-z)**2,Q('.746'))
        self.assertGreater(Q('.00125')*Q('.054'),Q('.000064'))
        self.assertLess(Q('.00125')*10,Q('.03'))
        self.assertLess(Q('.00125')*Q('4.5'),Q('.009'))

    def test_hit(self):
        # Missing pair (0,2). Allow all subsets of singleton endpoint requirements
        # and requirements between an endpoint and either of two exterior labels.
        edges=[(x,y) for x in range(2) for y in range(2,5) if (x,y)!=(0,2)]
        extras=[(x,y) for x in (0,2) for y in (5,6)]+[(0,),(2,),(0,2),(5,6)]
        for p in [Q('.116'),Q('.1842')]:
            mass=[p**g.bit_count()*(1-p)**(7-g.bit_count()) for g in range(128)]
            def holds(g,e):return any(g>>i&1 for i in e)
            possible=[g for g in range(128) if all(holds(g,e) for e in edges)]
            for mask in range(1<<len(extras)):
                states=[g for g in possible if all(holds(g,e) for j,e in enumerate(extras) if mask>>j&1)]
                hit=sum(mass[g] for g in states if holds(g,(0,2)))
                self.assertGreaterEqual(hit,Q('.89')*sum(mass[g] for g in states))

    def test_overlaps(self):
        # Two different independent pairs joined to the same triple.
        triple={3,4,5}
        for a,b in [({0,1},{1,2}),({0,1},{2,6})]:
            earlier=set((x,y) for x in a for y in triple)
            later=set((x,y) for x in b for y in triple)
            for last in later:
                self.assertTrue(any(x not in b and y!=last[1] for x,y in earlier))
                # A simultaneous final edge would have to lie in the intersection.
                if last in earlier:
                    self.assertTrue(any(x not in b and y!=last[1] for x,y in earlier-{last}))

