"""Exact rational checks for NESTED_CLEARANCE.md."""
from fractions import Fraction as Q
from math import isqrt
from unittest import TestCase

z=Q('.50954')
s=1-z
prices=(2,13,24,35,46,57,68,79,90,101,111,122,133,144,154,250)

def down_sqrt(x):
    return Q(isqrt(x.numerator*10**18//x.denominator),10**9)

class Clearance(TestCase):
    def test_joint_removal(self):
        # 5 primary positions, two forks, an edge, then X and Y.
        # Both first arms and the isolated edge become direct at X.
        # Y can already satisfy other clauses and couples the factors.
        x,y=1<<13,1<<14
        for also in (0,x):
            pools=(5|x,9,17,6,10|y,(3<<5)|x,
                   (5<<5)|y|also,(3<<8)|x,(5<<8)|also,(3<<11)|x)
            hist=[[0]*15 for _ in range(2)]
            for a in range(1<<15):
                if all(a&e for e in pools):
                    hist[int(bool(a&x))][(a&~x).bit_count()]+=1
            for j in (1690,1780,1842):
                p=Q(j,10000)
                q=1-p
                A=1-q*q
                F=p+q*p*p
                m0,m1=[sum(t*p**k*q**(14-k) for k,t in enumerate(h)) for h in hist]
                self.assertGreater(m0,0)
                self.assertGreaterEqual(m1/m0,Q('1.058')*(A/F)**2/A)
                self.assertGreaterEqual((q*m0+p*m1)/m0,(q+p*Q('1.058')*(A/F)**2)*(q+p/A))

    def test_prices_and_products(self):
        margins=[]
        p=Q('.169')
        self.assertLess(1+p-p**3,(z/s)**4)
        for i,m in enumerate(prices):
            p=Q(169+i,1000)
            u=min(p+Q('.001'),Q('.1842'))
            q=1-p
            y=Q('.532') if i==15 else Q('.511')+i*Q('.0008')
            c=2*y*(y-z)
            v=y/(1+(y-z)/(2*y))
            rate=Q('2.88')*(Q(100,103)-Q('.003')-(Q('.354') if i==15 else 0))
            self.assertGreater(y,z)
            self.assertEqual(c*(y/v-1),(y-z)**2)
            if i<15:
                self.assertLess(((1+u-u**3)/(z/s)**4)**10000*s**m,1)
            A=1-q*q
            F=p+q*p*p
            H=p*p+p**3-p**5
            self.assertLess(u+(1-u)*u*u,v*v)
            self.assertGreater(F,A*A)
            self.assertGreater(A,F)
            # The primary also activates its own edge. The witness
            # ratio p*q^2/(2-p^2) is greater than .058.
            tau=Q('1.058')
            self.assertGreater(1+p*(1-u)**2/(2-p*p),tau)
            def f2(k,t=tau):
                return (F/v**2)**k*(q+p*t*(A/F)**k)**2
            # A positive weighted sum of two geometric sequences is
            # log-convex. Its successive ratios are nondecreasing.
            self.assertGreater(f2(7),f2(6))
            g=min(Q(1),down_sqrt(min(f2(k) for k in range(7))))
            self.assertTrue(0<g<=1)
            B=H*g**6/v**6
            self.assertGreater(B,1)
            full=rate*c*2*(B-1)/(B+1)-Q(m,10000)
            self.assertGreater(full,0)
            h4=1-q**4
            self.assertGreater(h4,y)
            external=(h4-y)**2+c*(1-1/down_sqrt(f2(1,1)))
            self.assertGreater(external,0)
            proper=min((q*A+p)/v,(p+q*p**3)/v**3,(2*p*p-p**4)/v**4)
            spare=Q('.025')+rate*c*(1-1/proper)
            self.assertGreater(spare,0)
            margins.append((full,external,spare))
        print('minimum full, external, partial margins in millionths',
              [int(min(t)*10**6) for t in zip(*margins)])

    def test_primary(self):
        # By symmetry the newly enforced edge can be fixed to {0,2}.
        edges=[(1<<a)|(1<<b) for a in (0,1) for b in (2,3,4)]
        for i in (1690,1700,1740,1840,1842):
            p=Q(i,10000)
            q=1-p
            upper=2*p*p-p**4
            weights=[p**x.bit_count()*q**(5-x.bit_count()) for x in range(32)]
            for m in range(32):
                feasible=[x for x in range(32)
                          if all(e&x for j,e in enumerate(edges[1:]) if m>>j&1)]
                before=sum(weights[x] for x in feasible)
                after=sum(weights[x] for x in feasible if x&edges[0])
                self.assertGreaterEqual(before/after,1+p**3*q*q/upper)
                if m==7:
                    self.assertEqual(before/after,1+p**3*q*q/upper)
                    self.assertLess(before/after,Q('1.099'))

    def test_shared_primary(self):
        # Each of six edges is absent, already required, or switches
        # on at X. Count every nonempty simultaneous switch.
        edges=[(1<<a)|(1<<b) for a in (0,1) for b in (2,3,4)]
        for i in (1690,1740,1842):
            p=Q(i,10000)
            q=1-p
            masses=[sum(p**x.bit_count()*q**(5-x.bit_count()) for x in range(32)
                        if all(x&e for j,e in enumerate(edges) if mask>>j&1))
                    for mask in range(64)]
            count=0
            for old in range(64):
                for new in range(64):
                    if old!=new and old&new==old:
                        self.assertGreaterEqual(masses[old]/masses[new],1+p*q*q/(2-p*p))
                        count+=1
            self.assertEqual(count,3**6-2**6)

    def test_ratio(self):
        # All ways two arms can be absent, already enforced, or
        # newly enforced by the same clearing position.
        from itertools import product
        for i in range(1690,1843):
            p=Q(i,10000)
            q=1-p
            A=1-q*q
            F=p+q*p*p
            def mass(active):
                return sum(p**x.bit_count()*q**(3-x.bit_count()) for x in range(8)
                           if all(x&e for e in active))
            for kinds in product(range(3),repeat=2):
                before=mass([e for e,t in zip((3,5),kinds) if t==1])
                after=mass([e for e,t in zip((3,5),kinds) if t!=0])
                self.assertGreaterEqual(before/after,(A/F)**kinds.count(2))

