"""Research tests for JOINT_CYCLE.md, using the CYCLE_PRICE assumptions."""
from fractions import Fraction as F
from unittest import TestCase
from itertools import product

delta = F(4, 3) - F('1.270715')
slope = F('.19153')
s = F('8.8') + F('10.5')*slope
rate = F('.025164')/s


class JointCycle(TestCase):
    def test_moves(self):
        # (four-sets converted, free padding removed)
        for moves in product(((1, 0), (1, 1), (2, 0)), repeat=3):
            converted = sum(x for x, y in moves)
            single = 6-converted
            padding = sum(y for x, y in moves)
            loss = F(4, 3)-converted*delta-F(padding, 3)
            self.assertLessEqual(loss, 5*slope+F('.06262')*single)
            self.assertLessEqual(4*(2+converted)+padding+2*converted
                                 + F('10.5')*F('.06262')*single, 44)
        # A cycle with unpadded singleton misses needs the correction.
        self.assertGreater(F(4, 3)-3*delta, 5*slope)

    def test_dual(self):
        self.assertEqual(s, F('10.811065'))
        self.assertGreater(rate*F('5.271'), F('.012'))
        for cost, price in [('12.1615','.045'),('4.66325','.040'),
                            ('3.271','.01603'),('4','.088'),
                            ('2.4725','.17'),('17.655','.18'),('12.5','.10')]:
            self.assertGreater(F(price), rate*F(cost))
        a = F('232.155')*rate-F('.04074')
        b = F('28.6585')*rate
        self.assertGreater(a-F('3.2')*b, F('.28616'))
        self.assertGreater(a/(F('.558')+b), F('.79977'))

    def test_aggregate_gap(self):
        # H normalized to one. Only the relaxed two inequalities are tested.
        r, w = F('.8'), F('19.355')
        self.assertGreater(F('28.6585')*r+s*w, F('232.155'))
        self.assertLess(F('.025164')*w-F('.04074'), F('.558')*r)
