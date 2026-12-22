"""Exact research tests for FREE_BALANCE.md."""
from unittest import TestCase
from test_counter_floor import F, c, rows, changes
from test_endpoint_price import bank

s = F('7.5')
lam,b = F('.0153'),F('.04565')
end = 1+s*F('.223')
plain = F('.60529')
corrected = F('.60889')
unit = 3*lam+b/(1+c)


class Balance(TestCase):
    def test_free_account(self):
        self.assertEqual(F(2,15)*s,1)
        for f in range(11):
            for m in range(11):
                x = F(2,15)*f + F(m,3)
                self.assertEqual(s*x, f + F(5,2)*m)
                self.assertGreaterEqual(s*x,f+m)
        # A contracted pair hit changes D in the opposite direction.
        self.assertLess(s*F(-2,3),1)

    def test_nonfallback(self):
        self.assertEqual(end,F('2.6725'))
        self.assertLess(F(1,3)+F('.135')*F('.667')+lam*(1+s*F('.667')),
                        2*(bank+lam*end))
        self.assertLess(3*lam,F(1,3))
        self.assertLess(F('1.5')*lam,F(1,2))
        self.assertGreater(F(1,12)-F('.135')*F('.003'),F('.0829'))
        self.assertGreater(F(2,9)-F('.135')*F('.059'),F('.214'))
        for stock,g,y in [(s*F('.396')+2*end-2,'.075',1),
                          (s*F('.063')+end,'.040',1),
                          (s*F('.502'),'.012',1),(1,'-.00403',1),
                          (4,'.088',0),(2+s*F('.045'),'.17',0),
                          (2+s*F('1.11'),'.18',0),(2+s*F('.2'),'.10',0),
                          (F(28,8)+s*F('.003'),'.0829',-F(5,8)),
                          (F(41,6)+s*F('.059'),'.214',-F(5,3))]:
            self.assertLess(lam*stock,F(g)+b*y)
        # The old rounded P margin would fail here.
        self.assertGreater(lam*(F(28,8)+s*F('.003'))+b*F(5,8),F('.082'))

    def test_fallback(self):
        for corr,h,k in [(0,F('.1258'),plain),(1,F('.0826'),corrected)]:
            for i,((l,m,d,a,f),dr) in enumerate(zip(rows,changes)):
                w = F(l)+lam*(end*a+m-f)-b*(d+F('.307')*m)-h*dr
                self.assertLess(w+3*lam*corr*int(i<4),k)
            for r,g in [(end,'.270'),(1+s*F('.667'),'.156'),
                        (1+s*F('.705'),'.430')]:
                self.assertLess(lam*(r+3*corr)+F(g),k)

    def test_bounds(self):
        start = 240-3-s*F('.271')
        self.assertEqual(start,F('234.9675'))
        self.assertLess(F('.135')-12*lam-b,0)
        for base,threshold in [(start*lam-F('.03671')-b-F('3.2')*plain,'19.25'),
                               (228*lam+F('.13529')-b-F('3.2')*corrected,'19.91')]:
            self.assertGreater(base/unit,F(threshold))
            self.assertGreater(base/(F('1.5')*lam),65)
