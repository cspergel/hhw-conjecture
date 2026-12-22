"""Exact comparisons for ENDPOINT_PRICE.md."""
from unittest import TestCase
from test_counter_floor import F,c,rows,changes
from test_switch_price import theta

lam, beta = F('.013'), F('.057')
bank = F('.268705')
cost = 1+F('10.5')*F('.223')
cap = F('.620')
unit = 3*lam+beta/(1+c)


class EndpointPrice(TestCase):
    def test_joint_cleanup(self):
        self.assertEqual(cost,F('3.3415'))
        cleanup_stock = 1+F('10.5')*F('.667')
        cleanup_loss = F(1,3)+F('.135')*F('.667')
        self.assertGreater(cleanup_stock,2*cost)
        self.assertLess(cleanup_loss+lam*cleanup_stock,2*(bank+lam*cost))
        # Prior to correction exit the additional cost is paid separately.
        self.assertLess(3*lam,F(1,3))
        self.assertLess(F('1.5')*lam,F(1,2))
        self.assertGreater(F(2,3)-F('.135')*F('.396')-2*bank-F('.0003'),F('.075'))

    def test_nonfallback(self):
        q = F('10.5')*F('.396')+2*cost-2
        j = F('10.5')*F('.063')+cost
        favorable = 2+F('10.5')*F('1.11')
        self.assertEqual(q,F('8.841'))
        self.assertEqual(j,F('4.003'))
        self.assertEqual(favorable,F('13.655'))
        for s,t,y in [(q,'.075',1),(j,'.040',1),('5.271','.012',1),
                      ('1','-.00403',1),('4','.088',0),('2.4725','.17',0),
                      (favorable,'.18',0),('4.1','.10',0),
                      ('3.532','.082',-F(5,8)),('7.453','.214',-F(5,3))]:
            self.assertLess(lam*F(s),F(t)+beta*y)
        # The q release and the four-set release matter at this price.
        self.assertGreater(lam*(q+2),F('.075')+beta)
        self.assertGreater(lam*(favorable+2),F('.18'))

    def test_fallback(self):
        for (price,m,d,a,f),drift in zip(rows,changes):
            net = F(price)+lam*(cost*a+m-f)-beta*(d+theta*F('.307')*m)
            self.assertLess(net-F('.139')*drift,cap)
        for s,l in [(cost,'.270'),('8.0035','.156'),('13.655','.430')]:
            self.assertLess(lam*F(s)+F(l),cap)

    def test_thresholds(self):
        plain = F('234.1545')*lam-F('.03671')-beta-F('3.2')*cap
        corrected = min(240*lam+F('.00029')+(F('.135')-12*lam-beta)*g
                        -F('3.2')*(cap+3*lam) for g in (0,1))
        self.assertGreater(plain/unit,F('11.52'))
        self.assertGreater(corrected/unit,F('11.13'))
        self.assertGreater(min(plain,corrected)/(F('1.5')*lam),F('47.87'))
