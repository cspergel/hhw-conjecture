"""Local arithmetic for TRANSFER.md and the two-triple reduction."""
from fractions import Fraction as F
from math import comb,prod
from itertools import product,combinations_with_replacement
from unittest import TestCase
from test_restart import mean,leaf,free,both,zero,W,price,z,lower,rows
from test_lineage import g

cut=F(437,1000)

def core(r,a):
    n=3*r+2
    size=comb(n,r)-2*comb(n-3,r)+comb(n-6+a,r)
    # Membership classes: shared, left, right, neither.
    types=sum(l<=b and x+l<3 and x+b<3 and 0<x+l+b+f<=n-r
              for x,l,b,f in product(range(a+1),range(4-a),range(4-a),range(n-5+a)))
    return size,types

class Transfer(TestCase):
    def test_cores(self):
        for k,pairs in [(6,[(17011,77),(19013,116)]),
                        (7,[(109565,89),(121941,134)]),
                        (8,[(707617,101),(785137,152)])]:
            self.assertEqual([core(k,a) for a in (0,1)],pairs)

    def test_cut(self):
        units=[(free,free,1,1),(leaf,mean,1+free,2),(both,mean,2,2)]
        for a in range(1,4):
            for group in combinations_with_replacement(units,a):
                if sum(x[3] for x in group)>3:
                    continue
                u=prod(x[0] for x in group)
                E=sum(x[1] for x in group)
                C=sum(x[2] for x in group)
                for n in range(4):
                    for keys in combinations_with_replacement(rows,n):
                        q=min(cut,u*prod(rows[x][0] for x in keys))
                        v=sum(rows[x][1] for x in keys)
                        need=sum(rows[x][2] for x in keys)
                        self.assertGreater(lower(q,v+price*C),price*E+need)
        self.assertLess(zero(W,'x'),F(425,1000))
        self.assertLess(free*F(776,1000)**4,F(425,1000))

    def test_feedback(self):
        low=F(639,1000)
        self.assertGreater((low-1/(2+z))/(free-1/(2+z)),F(528,1000))
        self.assertGreater((low-1/(3+z))/(1-1/(3+z)),F(477,1000))
        self.assertLess(leaf,F(702,1000))
        self.assertLess(both,F(569,1000))
        t=F(1166,1000)
        coeff=1+(t-1)/F(739,1000)
        fee=F(79,1000)*coeff
        v=F(563,1000)+(t-1)*F(373,739)
        self.assertLess(fee,F(97,1000))
        self.assertLess(v,F(647,1000))
        self.assertLess(free-cut,F(373,1000))
        self.assertLess((F(702,1000)-cut)/F(528,1000)+cut*v,F(785,1000))
        self.assertLess((F(569,1000)-cut)/F(477,1000),F(785,1000))
        self.assertLess(F(533,1000)*t+F(467,1000)*F(785,1000),F(992,1000))
        self.assertLess(F(47,100)+F(53,100)*2*v,F(992,1000)*t)
        self.assertGreater(F(8,1000)*F(2342,10**7)/g/t,F(398,10**6))
