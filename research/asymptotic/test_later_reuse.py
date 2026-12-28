"""Rational certificates for LATER_REUSE.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_old_pool import P,U,ranges
from test_padding_odds import log


def cost(l,x,r):
    return l*log(x*r/l)+(1-l)*log((1-x)/(1-l))


def tilted(m,arm,old,t,branch):
    n=m+3
    lo=hi=wl=wh=0
    for i in range(1<<n):
        if not i&7 or bool(i&9)!=branch:
            continue
        if branch and (not all(i&(3<<k) for k in range(3,m+2))
                       or not old and i&arm):
            continue
        w=i.bit_count()
        factor=t**w*2**(m+2 if branch else 2+int(i&6==6))
        a=factor*P**w*(1-U)**(n-w)
        b=factor*U**w*(1-P)**(n-w)
        lo+=a
        hi+=b
        wl+=w*a
        wh+=w*b
    a,b=wl/hi,wh/lo
    return a,b,log(lo)+min(a*log(1/t),b*log(1/t))


class Later(TestCase):
    def test_tilt(self):
        # m, mask, x in hundredths, r in ten-thousandths, tilts, charge
        for m,arm,x,r,t0,t1,C in [
                (1,8,97,1820,127,56,160),
                (1,2,77,2940,119,73,85),
                (2,16,31,1398,101,90,193),
                (3,2,22,2612,101,95,100)]:
            for old in (0,1):
                t=F(t1 if old else t0,100)
                a,b,g=tilted(m,arm,old,t,False)
                c,d,h=tilted(m,arm,old,t,True)
                low=(F(1,2)+(m+4)*P-b)/(d-a)
                high=(F(1,2)+(m+4)*U-a)/(c-b)
                self.assertTrue(0<low<=high<1 and b<c)
                for l in (low,high):
                    val=(1-l)*g+l*(h+old*F(C,100))
                    val+=cost(l,F(x,100),F(r if old else 10000-r,10000))
                    self.assertGreater(val,0,(m,arm,old,float(val)))

    def test_regular(self):
        tab={}
        for name,m,(z,Z,l,h) in ranges():
            tab[name,m]=z,(4*P-F(1,2))/(h-1-m*P),(4*U-F(1,2))/(l-1-m*U)
        for arm,C in [('e',F(180,100)),('b',F(150,100))]:
            for m in range(2,101):
                if (arm,m) in [('e',2),('b',3)]:
                    continue
                z,lo,hi=tab[arm+'0',m]
                x=(lo+hi)/2
                r=1-1/z-F(1,1000000)
                self.assertTrue(0<r<1)
                for old in (0,1):
                    Z,a,b=tab['all' if old else arm+'0',m]
                    for l in (a,b):
                        self.assertTrue(0<l<1)
                        self.assertGreater(l*(log(Z)+C*old)+cost(l,x,r if old else 1-r),0,
                                           (arm,m,old))

    def test_tail(self):
        # Tail intervals inherited from Old pool. Each mass is above its
        # smaller anchor at 30,31 minus rounding.
        tab={(name,m):z for name,m,(z,_,_,_) in ranges()}
        for arm,charge,r in [('e',F(18,10),F(157,1000)),('b',F(15,10),F(22,100))]:
            for old in (0,1):
                name='all' if old else arm+'0'
                z=min(tab[name,30],tab[name,31])
                x=F(62,100)
                q=log(z*(r if old else 1-r))+old*charge
                penalty=F(1443,1000)*F(14,1000)**2/(x*(1-x/101))
                self.assertGreater(F(606,1000)*q,penalty)

    def test_split(self):
        self.assertLess(U,F(20,100))
        self.assertGreater(F(1,5)-U,F(8,1000))
