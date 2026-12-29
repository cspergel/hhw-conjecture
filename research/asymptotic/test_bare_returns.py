"""Checks for BARE_RETURNS.md."""
from unittest import TestCase
from fractions import Fraction as F
from test_two_partners import power,guard,checked,half


def bounds(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    L=2+z
    V=M*M
    G=V+z*(V+L)
    D=B+z*A
    H=M+z*L

    def interval(rows,lo):
        hi=F(1)
        for i,j,k in rows:
            x=2*(j-k)
            b=guard*i-2*k
            if x>0:
                lo=max(lo,b/x)
            elif x<0:
                hi=min(hi,b/x)
            elif b>0:
                lo=2
        return lo,hi

    return {'x':interval([(D,V*M,0)],F(1)),
            'b':interval([(D,G-H,H)],F(0)),
            'c':interval([(D*V,G*V-H,2*M),(D,G,0)],half)}


class Bare(TestCase):
    def test_grid(self):
        assert __debug__
        old=bounds(F(-24))
        for i in range(-24*64+1,4*64+1):
            new=bounds(F(i,64))
            for tag in new:
                assert checked(old,new,tag),(i,tag)
            old=new
