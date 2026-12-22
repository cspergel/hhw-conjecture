"""Research tests for NET_STOCK.md. Exact prices, no entropy simulation."""
from fractions import Fraction as F
from unittest import TestCase

w = F('10.811065') - F('1.2') - 3*F('.4')
rate = F('.025164')/w
base = F('233.155')*rate-F('.04074')
endpoint = 1+F('10.5')*F('.667')
# Separate estimates for stock and for entropy loss
rows = [(endpoint/2, F('.270')), (1+F('10.5')*F('.667'), F('.156')),
        (endpoint+2, F('.558')), (4+F('10.5')*F('1.11'), F('.430'))]


class NetStock(TestCase):
    def test_price(self):
        self.assertEqual(w,F('8.411065'))
        for stock, gain in [('12.1615','.045'),('4.66325','.040'),
                            ('4.271','.01603'),('4','.088'),('2.4725','.17'),
                            ('17.655','.18'),('12.5','.10')]:
            self.assertGreater(F(gain),rate*F(stock))
        self.assertGreater(base-F('3.2')*rate*max(s for s,l in rows), F('.50693'))
        prices = [l+rate*s for s,l in rows]
        self.assertEqual(max(prices),prices[2])
        self.assertGreater(base/max(prices),F('1.11715'))

    def test_old_relaxation_fails(self):
        r, cycles = F('.8'), F('19.355')
        self.assertGreater(F('28.6585')*r+F('10.811065')*cycles,F('232.155'))
        self.assertLess(max(s for s,l in rows)*r+w*cycles,F('233.155'))

    def test_new_relaxation_still_open(self):
        # W only, all other N entries zero except the four-set cycle.
        r = F('1.12')
        lower = (F('233.155')-rows[2][0]*r)/w
        upper = (F('.558')*r+F('.04074'))/F('.025164')
        self.assertLess(lower,upper)
