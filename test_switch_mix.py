"""Exact research tests for SWITCH_MIX.md."""
from unittest import TestCase
from test_endpoint_price import F, c, rows, changes, lam, cost, theta

prices = [(F(b), F(t), F(h), F(k)) for b,t,h,k in [
    ('.057',theta,'.139','.620'), ('.040',theta,'.123','.623'),
    ('.057',1,'.139','.60752'), ('.057',0,'.139','.624')]]


def coefficients(b,t,h,k):
    plain = F('234.1545')*lam-F('.03671')-b-F('3.2')*k
    corrected = min(240*lam+F('.00029')+(F('.135')-12*lam-b)*g
                    -F('3.2')*(k+3*lam) for g in (0,1))
    return (3*lam+b*(1-t),3*lam+b*t/c,F('1.5')*lam,
            max(0,F('5.271')*lam-F('.012')-b),min(plain,corrected))


class Mix(TestCase):
    def test_prices(self):
        for b,t,h,k in prices:
            for s,g,y in [('8.841','.075',1),('4.003','.040',1),
                          ('1','-.00403',1),('4','.088',0),('2.4725','.17',0),
                          ('13.655','.18',0),('4.1','.10',0),
                          ('3.532','.082',-F(5,8)),('7.453','.214',-F(5,3))]:
                self.assertLess(lam*F(s),F(g)+b*y)
            for (l,m,d,a,f),dr in zip(rows,changes):
                self.assertLess(F(l)+lam*(cost*a+m-f)-b*(d+t*F('.307')*m)-h*dr,k)
            self.assertLess(lam*F('13.655')+F('.430'),k)
            for s,g in [(cost,'.270'),('8.0035','.156')]:
                self.assertLess(lam*F(s)+F(g),F('.314'))
        self.assertGreater(lam*F('8.841'),F('.075')+F('.039'))

    def test_regime(self):
        first,second,third,last = map(lambda p: coefficients(*p),prices)
        self.assertEqual([p[-1] for p in (first,second,third,last)],
                         list(map(F,['.93349','.94089','.973426','.92069'])))
        a,z,s,v,r = first
        self.assertEqual(a,z)
        slack = 12*a-r
        self.assertLess(slack/(a-s),F('1.132'))
        self.assertLess(slack/F('.620'),F('.118'))
        self.assertLess(slack/F('.306'),F('.2381'))
        a,z,s,v,r = second
        self.assertEqual(a,z)
        self.assertGreater((r-12*a)/v,F('5.75'))
        self.assertGreater(r/a,F('13.35'))
        a,z,s,v,r = third
        self.assertGreater((r-12*a)/(z-a),F('2.40'))
        self.assertGreater(r/a,F('24.95'))
        a,z,s,v,r = last
        self.assertLess((12*a-r)/(a-z),F('4.059'))
        # The four relaxed inequalities alone do not rule out B/H = 12.
        for a,z,s,v,r in (first,second,third,last):
            self.assertGreater(a*F('9.45')+z*F('2.55')+10*v,r+F('.001'))
