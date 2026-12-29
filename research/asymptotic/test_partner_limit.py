"""Endpoint bracket for PARTNER_LIMIT.md."""
from unittest import TestCase
from test_marked_return import I,F
from test_two_partners import power
from test_partner_next import witness


def rows(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    V=M*M
    U=V+M+1
    return [(A,0,2*U,4*V),(B+z*A,2*M,2*z*(U+M),4*z*(V+M))]


class Limit(TestCase):
    def test_lower(self):
        assert __debug__
        goal=F('.99147')
        old=rows(F(-24))
        for n in range(-24,4):
            count=256 if n==-3 else 64
            for j in range(1,count+1):
                new=rows(n+F(j,count))
                assert witness(old+new,goal if count==256 else F('.992')),(n,j)
                old=new
        self.assertGreater(goal*power(F('.0124')),F('1.00001'))
        self.assertGreater(F('.992')*power(F('.0124')),F('1.00014'))

    def test_upper(self):
        z=F('.18046')
        M=1+z
        V=M*M
        U=V+M+1
        d=I(z).log().a
        A=power(F('2.828')+F('.35')*d)
        B=power(F('1.444')+F('.42')*d)
        p=F(1)
        for k in [0,2,2,2,2,3,3]:
            p*=z/(z+(z/M)**k)
        w=z+p
        top=max(2*M,2*(w*U+z*M),4*(w*V+z*M))
        self.assertLess(I(top/(B+w*A)).log().b,F('-.0121'))
