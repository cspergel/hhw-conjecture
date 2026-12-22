"""Exact research tests for COUNTER_SPLIT.md."""
from unittest import TestCase
from test_counter_floor import F,c,e,rows,changes
from test_endpoint_price import cost,bank

lam,b,h,cap = map(F,('.0131','.05706','.1393','.60643'))
corrected_cap = F('.61048')
unit = 3*lam+b/(1+c)


class Split(TestCase):
    def test_potential(self):
        def low(t):
            return min(0,t+e)
        self.assertTrue(0<e<c and e/c>F('.307'))
        # H >= 4. Include the thresholds and both sides of each kink.
        for shift,lo,hi,lower in [(-e,0,1,0),(c,-2,0,0),(c+e,-2,0,0),
                                 (-c,-2+c,1,-c),(e-c,-2+c,1,e-c),
                                 (1,-2,-2+c,1)]:
            for t in (lo,hi,-e,-e-shift):
                if lo<=t<=hi:
                    self.assertGreaterEqual(low(t+shift)-low(t),lower)
        # A miss near zero, if allowed, would invalidate its unit credit.
        self.assertEqual(low(1)-low(0),0)

    def test_prices(self):
        self.assertLess(F(1,3)+F('.135')*F('.667')+lam*F('8.0035'),
                        2*(bank+lam*cost))
        self.assertLess(3*lam,F(1,3))
        self.assertLess(F('1.5')*lam,F(1,2))
        for s,g,y in [('8.841','.075',1),('4.003','.040',1),
                      ('5.271','.012',1),('1','-.00403',1),('4','.088',0),
                      ('2.4725','.17',0),('13.655','.18',0),('4.1','.10',0),
                      ('3.532','.082',-F(5,8)),('7.453','.214',-F(5,3))]:
            self.assertLess(lam*F(s),F(g)+b*y)
        for (l,m,d,a,f),dr in zip(rows,changes):
            self.assertLess(F(l)+lam*(cost*a+m-f)-b*(d+F('.307')*m)-h*dr,cap)
        for s,g in [(cost,'.270'),('8.0035','.156'),
                    (1+F('10.5')*F('.705'),'.430')]:
            self.assertLess(lam*F(s)+F(g),cap)
        self.assertGreater(lam*F('13.655')+F('.430'),cap)

    def test_bounds(self):
        plain = F('234.1545')*lam-F('.03671')-b-F('3.2')*cap
        self.assertGreater(plain/unit,F('12.26'))

        corrected = 228*lam+F('.13529')-b-F('3.2')*corrected_cap
        self.assertGreater(corrected/unit,F('13.19'))
        self.assertLess(F('.135')-12*lam-b,0)

    def test_startup(self):
        # Defectives removed (including contraction), change in live triples,
        # change in M. No A is touched. Last three rows are link moves.
        deltas = [(2,0,-1),(1,0,-1),(1,0,-1),(2,0,-2),
                  (0,1,-1),(0,1,-1),(0,2,-2)]
        self.assertEqual(len(rows),len(deltas))
        for i,((l,m,d,a,f),dr,(fixed,dt,dm)) in enumerate(zip(rows,changes,deltas)):
            self.assertEqual(dm,-m)
            self.assertEqual(dt,m-d)
            self.assertLessEqual(fixed+dt+dm,int(i<4))
            value = F(l)+lam*(cost*a+m-f)-b*(d+F('.307')*m)-F('.104')*dr
            self.assertLess(value+3*lam*int(i<4),corrected_cap)
            if i==5:
                self.assertGreater(value+3*lam,corrected_cap)
        for s,g in [(cost,'.270'),('8.0035','.156'),
                    (1+F('10.5')*F('.705'),'.430')]:
            self.assertLess(lam*(3+F(s))+F(g),corrected_cap)
