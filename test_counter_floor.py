"""Research arithmetic tests for COUNTER_FLOOR.md."""
from fractions import Fraction as F
from unittest import TestCase

z = F('.235')
eta = (1+10*z+12*z**2+4*z**3)/(1+5*z+4*z**2+z**3)
mu = F('1.270715')
e = eta-mu-F(1,3)
c = mu-1
g = F('.00403')
r = F('.307')
rate = (F('.03')-g*F('1.2')/(1+r))/(F('7.211065')+F('1.2')/(1+r))
b = (rate+g)/(1+r)
floor = F('234.155')*rate-F('.03671')-b
changes = [eta-F(8,3), eta-F(5,3), eta-F(4,3), 2*(eta-F(5,3)), e,e,2*e]
# First loss column, M inputs, permanent removals, outside ends, net P_* gain
rows = [('.557',1,1,0,2), ('-.330',1,1,0,2), ('.041',1,1,0,1),
        ('.339',2,2,0,4), ('.279',1,0,1,1), ('.548',1,0,2,1),
        ('.558',2,0,2,2)]
def price(row):
    loss,m,d,a,f = row
    return F(loss)+rate*(F('4.00175')*a+m-f)-b*(r*m+d)


class CounterFloor(TestCase):
    def test_ledger(self):
        self.assertTrue(r < e/c < F('.308'))
        self.assertEqual(F('7.211065')*rate+F('1.2')*b,F('.03'))
        for cost,gain,spent in [('12.1615','.045',1),('4.66325','.040',1),
                                ('5.271','.012',1),('4','.088',0),
                                ('2.4725','.17',0),('17.655','.18',0),
                                ('12.5','.10',0)]:
            self.assertGreater(F(gain)+b*spent,rate*F(cost))
        self.assertGreater(floor-F('3.2')*rate*F('15.655'),F('.55320'))

    def test_counter(self):
        prices = list(map(price,rows))
        t = (prices[-1]-prices[0])/(changes[-1]-changes[0])
        adjusted = [p-t*d for p,d in zip(prices,changes)]
        self.assertGreater(t,0)
        self.assertEqual(max(adjusted),adjusted[0])
        self.assertEqual(adjusted[0],adjusted[-1])
        for cost,loss in [('4.00175','.270'),('8.0035','.156'),('15.655','.430')]:
            self.assertLess(rate*F(cost)+F(loss),max(adjusted))
        self.assertGreater(floor/max(adjusted),F('1.24279'))
        self.assertLess(floor/max(adjusted),F('1.243'))

    def test_repeated_links(self):
        # Only old and two-M links. Check every prefix and actual proportions.
        balance = 0
        old = 0
        for i in range(1,10001):
            use_old = balance >= -changes[0]
            old += use_old
            balance += changes[0 if use_old else -1]
            self.assertTrue(0 <= balance < F(4,3))
        self.assertGreater(old,1400)
        self.assertLess(old,1500)
        self.assertEqual(balance,old*changes[0]+(10000-old)*changes[-1])
