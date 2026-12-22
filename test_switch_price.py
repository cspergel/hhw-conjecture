"""Exact local tests for SWITCH_PRICE.md."""
from unittest import TestCase
from test_counter_floor import F,c,e,rows,changes

lam = F('.0114')
beta = F('.064')
theta = c/(1+c)
cap = F('.623')
unit = 3*lam+beta/(1+c)


class SwitchPrice(TestCase):
    def test_costs(self):
        self.assertGreater(F(2,3)-F('.135')*F('.396')-2*F('.268705')
                           -F('.00030'),F('.075'))
        self.assertEqual(F('10.5')*F('1.11')+4,F('15.655'))
        for stock,margin,credit in [('12.1615','.075',1),('4.66325','.040',1),
                                    ('5.271','.012',1),('1','-.00403',1),
                                    ('4','.088',0),('2.4725','.17',0),
                                    ('15.655','.18',0),('4.1','.10',0),
                                    ('3.532','.082',-F(5,8)),
                                    ('7.453','.214',-F(5,3))]:
            self.assertLess(lam*F(stock),F(margin)+beta*credit)
        self.assertGreater(lam*F('12.1615'),F('.045')+beta)
        self.assertGreater(lam*F('17.655'),F('.18'))

    def test_counter(self):
        self.assertGreater(e/c,F('.307'))
        self.assertEqual(theta/c,1-theta)
        self.assertTrue(0<theta<1)
        for (price,m,d,a,f),change in zip(rows,changes):
            net = F(price)+lam*(F('4.00175')*a+m-f)
            net -= beta*(d+theta*F('.307')*m)
            self.assertLess(net-F('.1485')*change,cap)
        for stock,loss in [('4.00175','.270'),('8.0035','.156'),('15.655','.430')]:
            self.assertLess(lam*F(stock)+F(loss),cap)
        # The two-M link alone costs too much without the counter adjustment.
        self.assertGreater(F('.558')+lam*F('8.0035')-beta*theta*F('.614'),cap)

    def test_thresholds(self):
        plain = F('234.1545')*lam-F('.03671')-beta-F('3.2')*cap
        corrected = min(240*lam+F('.00029')+(F('.135')-12*lam-beta)*g
                        -F('3.2')*(cap+3*lam) for g in (0,1))
        self.assertGreater(plain/unit,F('6.79'))
        self.assertGreater(corrected/unit,F('6.70'))
        self.assertGreater(min(plain,corrected)/(F('1.5')*lam),33)
        self.assertGreater(F(1,3),3*lam)
        self.assertGreater(F(1,2),F('1.5')*lam)
