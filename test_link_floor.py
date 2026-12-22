"""Research tests for LINK_FLOOR.md. Arithmetic under the rolling hypotheses."""
from unittest import TestCase
from test_counter_floor import F, b, rate, floor, mu, rows, changes, price


class LinkFloor(TestCase):
    def test_terminal_mean(self):
        s = F('.715')
        for i in (1,2,3):
            y = F(4,9)**i * F(4,5)**(3-i)
            self.assertLess(y/s**(i-1),1-s)
            for dangling in range(1,min(i,2)+1):
                p = y/s**(i-dangling)
                mean = (F(5*i,9)+F(3-i,5)
                        +(F(i,9)+F(3-i,5))*p/(1-p))
                self.assertLess(mean-mu,F('.466' if dangling==1 else '.443'))
        # Three genuine neighbors would invalidate the same numerical estimate.
        p = F(4,9)**3/s**3
        self.assertGreater(F(5,3)+p/(3*(1-p))-mu,F('.466'))

    def test_first_loss(self):
        u = (F('8.0035')/2-F('3.3415'))*rate
        v = F('.012')+b-F('5.271')*rate
        self.assertGreater(min(u,v),0)
        free = 2*u+v+F('7.5')*rate*F('.059')
        pair = 2*u+2*v+15*rate*F('.036')
        q = F('.045')+b-F('12.1615')*rate
        j = F('.040')+b-F('4.66325')*rate
        self.assertGreater(min(q,j),max(free,pair))
        ps = list(map(price,rows))
        ps[5] -= free
        ps[6] -= pair
        t = (ps[6]-ps[0])/(changes[6]-changes[0])
        adjusted = [p-t*d for p,d in zip(ps,changes)]
        top = max(adjusted)
        self.assertEqual(top,adjusted[0])
        self.assertEqual(top,adjusted[6])
        for cost,loss in [('4.00175','.270'),('8.0035','.156'),('15.655','.430')]:
            self.assertLess(F(loss)+rate*F(cost)+max(free,pair),top)
        self.assertGreater(floor/top,F('1.25590'))
        self.assertLess(floor/top,F('1.256'))
