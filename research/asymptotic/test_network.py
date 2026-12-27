"""Outward rational bounds for all local factors used in GLOBAL.md."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from unittest import TestCase
from test_intervals import logbounds

unit=10**14
root=isqrt(5*unit**2)
p=Q(3*unit-root-1,4*unit)
q=1-p
f=1-q**2
g=1-q**3
low=lambda x:logbounds(x)[0]
cs={1:Q('.707'),2:Q('.79'),3:Q('.88')}
def y(i,j=0):
    return (q/(1+q))**i*q**(3-i)*(f/g)**j
def cases():
    for i in range(1,4):
        for j,a in product(range(4-i),range(i+1)):
            base=1+Q(i+a,2)*low(2*f)+Q(a,4)+j*low(2*g)
            def lg(c,k):return low(1-y(i,j)/c**k)
            if i==1:
                term=lg(1,0) if a else min(lg(Q('.77'),1),(lg(1,0)+lg(cs[1],1))/2)
            elif i==2:
                term=lg(cs[2],2-a)
            else:
                term=sum(lg(cs[3],k) for k in range(4-a))/(4-a)
            yield (base+term)/(1+j),(i,j,a)
class Local(TestCase):
    def test_tilt(self):
        self.assertTrue((3-4*p)**2>5>(3-4*(p+Q(1,unit)))**2)
        self.assertGreater(low(q/(4*p+Q(8,unit))),Q('.082'))
        self.assertLess(logbounds(q/(4*p))[1],Q('.083'))
        self.assertLess(Q('.083')*Q('.270715'),Q('.0225'))
        self.assertGreater(1+low(1-q**4),Q('.193'))
        for j in range(1,4):
            # f,g and the powers here use the same p. The star hit event
            # is increasing, so evaluation at the lower p suffices.
            self.assertGreater(1+low(g**j-q**3*f**j)/(1+j),Q('.099'))
    def test_insertion(self):
        for m,c in cs.items():
            for i in range(m,4):
                self.assertGreater(1-y(i)/c**(i-1),c)
        for i in (2,3):
            self.assertGreater(1-y(i)/cs[1]**(i-1),Q('.77'))
        vals=list(cases())
        print('linked types',len(vals),'minimum',float(min(vals)[0]),min(vals)[1])
        self.assertGreater(min(vals)[0],Q('.014'))
        for value,(i,j,a) in vals:
            discount={1:Q('.203'),2:Q('.067'),3:0}[i]
            self.assertGreater(value-a*discount/(1+j),Q('.014'))
    def test_credits(self):
        for s in range(5):
            self.assertGreater(Q(2,3)-Q('.083')*2/3-Q('.0225')*(4-s),Q('.52')+Q('.022')*s)
        for s in range(4):
            self.assertGreater(Q(1,3)-Q('.083')/3-Q('.0225')*(3-s),Q('.235')+Q('.022')*s)
        self.assertGreater(-Q(1,3)-Q('.083')*2/3-Q('.0225'),-Q('.412'))
        self.assertGreater(-Q(1,3)-Q('.083')*2/3,-Q('.39'))

