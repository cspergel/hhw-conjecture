"""Interval arithmetic for PARTNER_EXACT.md."""
from unittest import TestCase
from test_marked_return import I,F
from test_two_partners import power


class Exact(TestCase):
    def test_root(self):
        assert __debug__
        l,r=F('.18046042171636'),F('.18046042171638')
        self.assertLess(3*l*l+5*l,1)
        self.assertGreater(3*r*r+5*r,1)
        z=I(l,r)
        m=1+z
        u=m*m+1+m
        def price(x):
            lo=power(x.a)
            hi=power(x.b)*F('1.000000000001')
            return I(lo,hi)
        a=price(I('2.828')+I('.35')*z.log())
        b=price(I('1.444')+I('.42')*z.log())
        g=(2*m*u/(b*u+a*m*(1-z))).log()
        self.assertTrue(F('-.012286352')<g.a<=g.b<F('-.012286351'))
        self.assertGreater(power(F('-1.594')),F('.32'))
        self.assertLess(power(F('-1.524')),F('.36'))
        self.assertGreater(I(F('.992')/F('1.00014')).log().a,g.b)
