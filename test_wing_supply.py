"""Research arithmetic tests for WING_SUPPLY.md."""
from unittest import TestCase
from test_switch_mix import F, prices, coefficients, changes, rows, lam, cost
from test_counter_floor import mu, eta, e


class Supply(TestCase):
    def test_prices(self):
        loss = max(F(2,3),1+mu-eta,mu+F(4,3)-F(1845,949)+F('.045'))
        self.assertLess(loss,F('.705'))
        self.assertLess(F('.430')+lam*(1+F('10.5')*F('.705')),F('.540'))
        self.assertGreater(F('.430')+lam*(2+F('10.5')*F('.705')),F('.540'))
        b,t,_,_ = prices[0]
        for i,((l,m,d,a,f),dr) in enumerate(zip(rows,changes)):
            value = F(l)+lam*(cost*a+m-f)-b*(d+t*F('.307')*m)-F('.05')*dr
            self.assertLess(value,F('.6291') if i>=5 else F('.540'))
        self.assertTrue(all(x>0 for x in changes[1:]))
        self.assertEqual(changes[-2:], [e,2*e])
        self.assertEqual(changes[0],eta-F(8,3))

    def test_forced_moves(self):
        a,z,s,j,r = coefficients(*prices[0])
        self.assertTrue(a==z and a>s and j==0)
        threshold = (r+F('3.2')*F('.080')-12*a)/F('.0891')
        self.assertGreater(threshold,F('2.056'))
        old = e*threshold/(F(8,3)-eta)
        self.assertGreater(old,F('.174'))
        self.assertGreater(old+threshold,F('2.23'))
        self.assertGreater(2*threshold,F('4.112'))
