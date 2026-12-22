"""Exact arithmetic for WINDOWS.md. Does not certify the rolling induction."""
from fractions import Fraction as F
from unittest import TestCase
from test_recovery import states, positive, z


class Windows(TestCase):
    def test_two_source(self):
        u = positive(1)
        factor = (1 + u/z) / (1 + z)
        self.assertLess(F('.361')*factor, F('.62725'))
        self.assertLess(F('.261')*factor, F('.45350'))
        self.assertLess(F('.62725')/F('.639'), F('.982'))
        self.assertLess(F('.45350')/F('.639'), F('.710'))
        # With two independent free labels immediately after the hit,
        # the ratio bound is attained, but neither bit is eligible.
        m = (u+z)/(u+2*z+z*z)
        self.assertEqual(m, factor*(1-m))
        self.assertLess(m, F('.639'))

    def test_both_can_return(self):
        u = positive(1)
        s = 1 / (1+z)
        self.assertTrue(F('.467') < (1-u)*s*s < F('.532'))
        # After the old hit and the extra OR of g with a fair bit:
        p = (u/2+z) / (u/2+z+z/2+z*z)
        self.assertTrue(F('.467') < (1-u)*p < F('.532'))
        self.assertTrue(F('.468') < (1-positive(3))*s < F('.530'))

    def test_reverse_counter(self):
        eta = sum(sum(v)*w for v,w in states.items()) / sum(states.values())
        h = F(8,3)-eta
        e = eta-F('1.270715')-F(1,3)
        rows = [(-F(2,3),-h,0), (F(1,3),eta-F(5,3),0),
                (0,eta-F(4,3),0), (-F(1,3),2*eta-F(10,3),0),
                (0,e,1), (0,e,2), (0,2*e,2)]
        for i,(du,dd,a) in enumerate(rows):
            value = -du+F('.268705')*a+F('.00030')*F('2.616')+F('.44')*dd
            self.assertGreater(value, F('-.324') if i==1 else F('.156'))
        self.assertGreater(F('.156')*F('3.2')-F('.480'), F('.019'))

    def test_headroom(self):
        R = F('3.2')
        self.assertLess(10+4*R, 23)
        self.assertLess(1+23+3+R+3+1+R, 38)
        self.assertGreater(80-38-6, 0)
        self.assertGreater(80-15-6-3*80//5, 0)  # no correction
        self.assertGreater(F(2,15)*(240-3*38-6)-F('.502')-3*F('.223'), 2)
        X = (F('.271')+F('.045')*F('3.5')+F('1.11')*(F('.21')+R)
             +F('.396')*F('3.5')+F('.667')*(F('3.5')+R)+F('.502')*F('3.5')
             +F('.223')*F('10.5')+F('.38')+F('.27')*F('1.24'))
        self.assertLess(X, 15)
        stock = (F('10.5')*15+F('10.5')+3+4*(F('.43')+F('.21')+R+2*F('1.24'))
                 +2*(F('3.5')+F('.21')+2*R+F('.38'))+F('3.5')+2*R+F('1.24'))
        self.assertLess(stock, 229)
