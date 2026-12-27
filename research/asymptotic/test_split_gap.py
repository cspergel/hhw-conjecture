"""Exact inequalities and independent finite checks for SPLIT_GAP."""
from fractions import Fraction as Q
from itertools import combinations
from unittest import TestCase

class Split(TestCase):
    def test_interval(self):
        z=Q('.50954')
        s=1-z
        R=z/s
        p=Q('.18405')
        y=Q('.1842')
        self.assertTrue((1-p)**2000 < s**571)
        self.assertTrue(((p+(1-p)*p*p)/R**2)**800 < s**1829)
        self.assertTrue(((y+(1-y)*y*y)/R**2)**7 > s**16)
        self.assertTrue(((2*y-y*y)/R)**1000 < s**1459)
        self.assertTrue(((y+(1-y)*y**3)/R**3)**1000 < s**2459)
        self.assertTrue(R**100*s**3>1)
        self.assertGreater(s**10,Q(1,2**11))
        self.assertLess(Q(85,100)*Q(11,10),1)
        self.assertGreater(Q('.0017')*Q('.045'),Q('.000064'))
        self.assertLess(Q('.0017')*10,Q('.03'))
        # Narrow enclosure for g by interval arithmetic on subintervals.
        for n in range(18400,18420):
            l,r=Q(n,100000),Q(n+1,100000)
            def num(x):return 1+4*x-2*x**2
            def den(x):return x+(1-x)*x*x
            self.assertGreater(num(l)/den(r)-3,Q('4.875'))
            self.assertLess(num(r)/den(l)-3,Q('4.885'))
        self.assertGreater(Q('.3')+Q('.2855')+(Q('.5')-Q('.4')*Q(2,7))*Q('4.875'),Q('2.465'))
        self.assertLess(Q('.3')+Q(2,7)+(Q('.5')-Q('.4')*Q('.2855'))*Q('4.885'),Q('2.471'))
        self.assertGreater(1+(1-Q('.8')*Q(2,7))*(1-y)/y-Q('.8')*Q('2.429'),Q('2.471'))
        self.assertGreater(4-3*Q('2.471')-Q('.8')*Q('2.429'),-10)
        self.assertGreater(2-Q('2.471')-Q('.8')*Q('1.429'),-10)

    def test_split(self):
        z=Q('.50954')
        A=Q('2.465')
        q=Q('.816')
        self.assertLess(1-Q('.8158')**3,Q('.4571'))
        self.assertLess(2-A*z+A*A/5600,Q('.755'))
        self.assertLess(3-A*z-24*(z-Q('.4571'))+(A+24)**2/5600,Q('.755'))
        for k in range(4,8):
            m=1-q**k
            self.assertGreater(m,z)
            price=k if k<7 else 4+24*q
            self.assertLess(price-A*m-1400*(m-z)**2,Q('.755'))
        self.assertLess(5*q**5,2)
        self.assertGreater(5*q,4)
        self.assertLess(6*q,5)

    def test_extra_sources(self):
        # Two disjoint forks plus one or two arbitrary extra positives.
        # Weights use the exact rational p=23/125.
        p=Q(23,125)
        mu=(p*(1+2*p)+2*(1-p)*p**2)/(p+(1-p)*p**2)
        masks=[i for i in range(64) if all(i&a for a in (3,5,24,40))]
        weight={x:23**x.bit_count()*102**(6-x.bit_count()) for x in masks}
        drops=0
        for a,b in combinations(range(64),2):
            allowed=[x for x in masks if (not a or a&x) and b&x]
            mean=Q(sum(weight[x]*x.bit_count() for x in allowed),sum(weight[x] for x in allowed))
            drops+=mean<2*mu
            self.assertGreaterEqual(mean,2*mu-2*p*(1+bool(a)))
        self.assertGreater(drops,0)
        print('extra-source families with mean drop',drops)

    def test_pivotal(self):
        # Initially untracked ten labels. Two long queries followed by
        # three disjoint triples, with the second and third chosen adaptively.
        p=Q(23,125)
        weights={x:23**x.bit_count()*102**(10-x.bit_count()) for x in range(1024)}
        def traverse(states,depth,used,hits):
            if depth==5:return Q(0)
            mass=sum(weights[x] for x in states)
            if depth<2:
                pool=(127 if depth==0 else 1016)
                if not hits and depth==1:return Q(0)
            else:
                free=[1<<j for j in range(10) if not used>>j&1]
                if len(hits)%2:free.reverse()
                pool=sum(free[:3])
            pos=[x for x in states if x&pool]
            neg=[x for x in states if not x&pool]
            h=Q(sum(weights[x] for x in pos),mass)
            if depth>=2:
                pivotal=0
                for x in states:
                    for j in range(10):
                        bit=1<<j
                        if pool&bit and x&bit and any((x&a)==bit for a in hits):
                            pivotal+=weights[x]
                self.assertLessEqual(h-1+(1-p)**3,(1-p)*pivotal/mass)
                total=h-1+(1-p)**3
            else:total=-(1-p)*h
            if pos:total+=h*traverse(pos,depth+1,used|(pool if depth>=2 else 0),hits+[pool])
            if neg and depth>=2:total+=(1-h)*traverse(neg,depth+1,used|pool,hits)
            return total
        self.assertLessEqual(traverse(list(weights),0,0,[]),0)
