"""Support checks for COMPANION_MISS.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,guard,half,checked,I


def cases(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    L=2+z
    V=M*M
    U=V+L
    for name,fee,h,k in [
            ('flat',F('.059'),L,M),
            ('miss',0,L*power(F('.212')),M*power(F('.212'))),
            ('return',0,2*M,2*M),
            ('only',0,L+F('.29'),M+F('.29'))]:
        rows=[(A,U,0),(B,V,0),(A*V,V*U-L,h),
              ((B+z*A)*V,(V+z*U)*V-(M+z*L),k+z*h)]
        lo,hi=half,F(1)
        for cost,hit,miss in rows:
            b=cost*guard/power(fee)-2*miss
            a=2*(hit-miss)
            if a>0:
                lo=max(lo,b/a)
            elif a<0:
                hi=min(hi,b/a)
            elif b>0:
                lo=2
        yield name,(lo,hi)


class Miss(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(cases(F(-24)))
        for i in range(-24*64+1,4*64+1):
            new=dict(cases(F(i,64)))
            for name in new:
                assert checked(old,new,name),(i,name)
            old=new
        self.assertLess(I('1.29').log().b,F('.368'))

    def test_exact_words(self):
        for z in (F('.1'),F('.3'),F(1)):
            for y in (0,1):
                # Force b=0, keep x,c. In F, x is forced.
                words=[v for v in (1,4,5) if y or v&1]
                self.assertEqual(sum(z**(v.bit_count()-1) for v in words),1+y+z)
                self.assertEqual(sum(z**(v.bit_count()-1) for v in words if v&1),1+z)
                self.assertEqual(words.count(1),1)
