"""Certified local obstruction for SIDE_MATCH.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_compensation import mu,p,r
from test_shadow import U,V,S
from test_padding_odds import ln
from test_pending import same,path


class Match(TestCase):
    def test_score(self):
        a,b=p.interval()
        l,h=F('.1906481'),F('.1906482')
        self.assertLess((1-a)*U(l)+a*V(l),mu.interval()[0])
        self.assertGreater((1-b)*U(h)+b*V(h),mu.interval()[1])
        low,high=(1-b)*S(h),(1-a)*S(l)
        self.assertTrue(F('.4807')<low<high<F('.4808'))
        self.assertLess(r.interval()[1],low)
        cost=(high-r.interval()[0])**2/(F('.24')*ln(F(2))[0])
        self.assertLess(cost,F('.00021'))
        self.assertGreater(F('.01717815')-cost,F('.01696'))
        Q,R=1-h,1-l
        u=Q*(1+Q*b)/(1+Q*(1+Q)*b)
        v=R*(1+R*a)/(1+R*(1+R)*a)
        x,y=(Q/(1+Q*b))**2,(R/(1+R*a))**2
        self.assertTrue(F('.5332')<u*u<v*v<F('.5333'))
        self.assertTrue(F('.4913')<x<y<F('.4915'))
        # Second derivative of binary KL to 1/2.
        bias=(F('.0333')**2+F('.5333')*F('.0087')**2)/(
            2*F('.498')*F('.498')*ln(F(2))[0])
        self.assertLess(bias,F('.0034'))
        self.assertGreater(F('.01696')-F('.52')*F('.0034')/2,F('.016'))
        self.assertGreater(2*F('.01696')/F('.52')-F('.0034'),F('.0618'))
        self.assertLess(1-u*u,F('.467'))
        self.assertLess(v*v*(1-x),F('.272'))

    def test_words(self):
        # x,b,c,e on low four bits, then the other copy.
        masks=(7,9,112,144)
        for w in range(256):
            if not all(w&k for k in masks):continue
            if w&34:continue
            self.assertTrue(all(w&k for k in (5,9,80,144)))
            if not w&68:self.assertEqual(w&17,17)
        self.assertTrue(same((5,9,80,144,68),path(5)))
