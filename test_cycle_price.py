"""Exact coefficient checks for CYCLE_PRICE.md, conditional on the rolling ledger."""
from fractions import Fraction as F
from unittest import TestCase


class Price(TestCase):
    def test_cycle(self):
        for w in range(101):
            misses = sum(j%5 < 3 for j in range(w))
            hits = w-misses
            self.assertLessEqual(2*misses,F('1.2')*w+3)
            self.assertLessEqual(2*misses+hits,F('1.6')*w+2)
            self.assertLessEqual(misses,F('.6')*w+2)
        # A hit also removes a four-set. Counting only the misses fails.
        self.assertGreater(2*3+2,F('1.2')*5)

    def test_dual(self):
        t=F('10.5')
        c=1+t*F('.667')
        self.assertGreater(c,2*(1+t*F('.223')))
        base=3+t*F('.271')+2
        r=9+t*F('1.11')+c
        costs=[t*F('.396')+c,t*F('.063')+c/2,t*F('.502'),
               4,2+t*F('.045'),6+t*F('1.11'),2+t,
               t*F('.27')+4*F('1.6')+F('.6')+2*F('1.2')]
        self.assertEqual(costs,list(map(F,['12.1615','4.66325','5.271','4',
                                         '2.4725','17.655','12.5','12.235'])))
        g=F('.00403')
        prices=list(map(F,['.045','.040','.012','.088','.17','.18','.10','.03']))
        prices[-1]-=F('1.2')*g
        ratios=[p/x for p,x in zip(prices,costs)]
        rate=min(ratios)
        self.assertEqual(ratios.index(rate),7)
        a=(240-base)*rate+F('.00029')-F('.037')-g
        b=r*rate
        self.assertGreater(a-F('3.2')*b,F('.24812'))
        self.assertGreater(a/(F('.558')+b),F('.70790'))
        # Fallback to the looser 2w, w bounds with no cycle refinement.
        rate0=(F('.03')-2*g)/F('15.835')
        self.assertLess(rate0,rate)
        self.assertGreater(((240-base)*rate0-F('.04074'))/
                           (F('.558')+r*rate0),F('.46999'))
