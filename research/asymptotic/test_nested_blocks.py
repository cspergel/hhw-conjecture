"""Rational certificate for NESTED_BLOCKS.md."""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from unittest import TestCase
from functools import lru_cache

z=Q('.50954')
s=1-z
R=z/s
# (number of edges, charge for full copy, available nonfork credits)
# Proper nonempty vertex restrictions of K(2,3) are K(1,1), K(1,2),
# K(1,3) and K(2,2). A lost edge supplies an unused source instead.
shapes=((0,0,0),(1,0,1),(2,0,0),(3,0,1),(4,0,1),(6,1,0))

def patterns():
    for k in range(2,6):
        for group in combinations_with_replacement(range(6),k):
            e,r,b=map(sum,zip(*(shapes[i] for i in group)))
            if r<2 or b>=r:continue
            # At most one initial fork per nonempty component.
            # For five blocks, a cleared pad occurs in every full block.
            for j in range(1+sum(i>=2 for i in group)):
                if k==5 and 0<j<r:continue
                yield group,e,r,b,j

@lru_cache(None)
def lower_root(v,k):
    # Largest millionth with kth power no greater than v.
    a,b=0,1000001
    while a+1<b:
        m=(a+b)//2
        if m**k*v.denominator<=v.numerator*1000000**k:a=m
        else:b=m
    return Q(a,1000000)

def cost(n,v,high,low,j,k):
    # Plain product bound, then the one- and two-hit improvements.
    def gap(x):return max(0,x-z)**2
    best=n*gap(lower_root(v,n))
    if j or k<=3:return best
    x=1-(1-high)**3
    best=max(best,(x-z)**2+(n-1)*gap(lower_root(v/x,n-1)))
    if k==5:
        q=1-low
        y=1-q*q*(1-1/(1+q+q*q))
        small=2*(x-z)**2+(n-2)*gap(lower_root(v/(x*x),n-2))
        t=min(y,lower_root(v/(x*y),n-2))
        large=(x-z)**2+(y-z)**2+(n-2)*gap(t)
        best=max(best,min(small,large))
    return best

class Nested(TestCase):
    def test_dense_projection(self):
        for i in range(1690,1841,10):
            p=Q(i,10000)
            u=Q(min(1842,i+10),10000)
            H=p*p+p**3-p**5
            self.assertLess(u+(1-u)*u*u,z*z)
            masses=[1,2*p-p*p,p+(1-p)*p*p,p+(1-p)*p**3,2*p*p-p**4]
            v=min(lower_root(H**2*b,12+shapes[k][0]) for k,b in enumerate(masses))
            self.assertGreater(v,z)
            self.assertGreaterEqual(H,v**6)
            for k,b in enumerate(masses):
                self.assertGreaterEqual(H**2*b,v**(12+shapes[k][0]))
            rate=Q('2.88')*(Q(100,103)-Q('.003')-(Q('.354') if i==1840 else 0))
            m=[2,13,24,35,46,57,68,79,90,101,111,122,133,144,154,250][(i-1690)//10]
            self.assertGreater(6*rate*(v-z)**2,Q(m,10000))

    def test_short_price(self):
        p=Q('.1842')
        self.assertLess(((1+p-p**3)/R**4)**125*s**2,1)
        self.assertEqual(Q('.016')+Q('.0012')*7,Q('.0244'))
        self.assertLess(6*Q('2.471')+Q('.8')*2*Q('2.429')-5-
                        (1-Q('.8')*Q('.286'))*(2/p-2),7)
        self.assertLess(1+Q('.169')-Q('.169')**3,R**4)

    def test_first_two(self):
        for i in range(1690,1841,10):
            p=Q(i,10000)
            q=1-p
            x=1-(1-Q(min(i+10,1842),10000))**3
            y=1-q*q*(1-1/(1+q+q*q))
            self.assertLess(x,z)
            self.assertGreater(y,z)
            for cleared in (0,1):
                width=3-cleared
                for shared in range(1,width+1):
                    # Failure of second and success of first.
                    h=1-q**3*(1-q**(width-shared))/(1-q**width)
                    self.assertGreaterEqual(h,y)

    def test_nested(self):
        count=0
        worst=None
        for i in range(1690,1841,10):
            p=Q(i,10000)
            u=Q(min(1842,i+10),10000)
            H=p*p+p**3-p**5
            F=u+(1-u)*u*u
            masses=[1,2*p-p*p,p+(1-p)*p*p,p+(1-p)*p**3,2*p*p-p**4,H]
            mult=Q('2.88')*(Q(100,103)-Q('.003')-(Q('.354') if i==1840 else 0))
            # Outside the short interval use a checked upper price.
            if i==1840:price=Q('.0244')
            else:
                m=[2,13,24,35,46,57,68,79,90,101,111,122,133,144,154][(i-1690)//10]
                self.assertLess(((1+u-u**3)/R**4)**10000*s**m,1)
                price=Q(m,10000)
            for g,e,r,b,j in patterns():
                v=Q(1)
                for t in g:v*=masses[t]
                v/=F**j
                margin=cost(e-2*j,v,u,p,j,len(g))*mult+b*Q('.025')-price*r
                count+=1
                if worst is None or margin<worst[0]:worst=(margin,i,g,j)
        print('nested',count,'minimum margin millionths',int(worst[0]*10**6),worst[1:])
        self.assertGreater(worst[0],0)
        self.assertEqual(count,3200)

