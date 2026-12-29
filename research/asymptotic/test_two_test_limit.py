"""Exact arithmetic for TWO_TEST_LIMIT.md."""
from unittest import TestCase
from test_marked_return import I,W,mu,F


def mul(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            c[i+j]+=v*w
    return c


def val(a,x):
    v=0
    for c in reversed(a):
        v=v*x+c
    return v


def slope(a,b,t):
    diff=[0]*(len(a)+len(b)-1)
    for i,v in enumerate(a):
        for j,w in enumerate(b):
            diff[i+j]+=(i-j-t)*v*w
    return diff


P,Q=[3,6,4,1],[4,3]
R,S=[1,9,18,15,6,1],[2,8,7,2]
cross=[-2,3,22,32,21,7,1]


class Limit(TestCase):
    def test_root(self):
        assert __debug__
        self.assertEqual([x-y for x,y in zip(mul(R,Q),mul(P,S))],cross)
        l,r=F('.21'),F('.214')
        self.assertLess(val(cross,l),0)
        self.assertGreater(val(cross,r),0)
        for power in (mu.a-1,mu.b-1):
            for num,den,point,sign in [(P,Q,r,-1),(R,S,l,1)]:
                poly=slope(num,den,power)
                self.assertTrue(all(x>0 for x in poly[1:]))
                self.assertGreater(sign*val(poly,point),0)
        for _ in range(65):
            x=(l+r)/2
            if val(cross,x)<0:
                l=x
            else:
                r=x
        z=I(l,r)
        g=(4*val(P,z)/val(Q,z)).log()-W-(mu-1)*z.log()
        self.assertTrue(F('-.014740185')<g.a<=g.b<F('-.014740183'))
        m=1+z
        u=m*m+2+z
        a=1-m*u/(2*m+2+z)
        self.assertTrue(0<a.a<a.b<F('.04'))
        self.assertTrue(0<(a*m/(z+a)).a<(a*m/(z+a)).b<(1/m).a)
        proj=(a*2*m+(1-a)*(2*z+2*z*m)/m)/(m*m)
        self.assertLess(proj.b,(val(P,z)/val(Q,z)).a)
        print('crossing',float(l),'gain',float(g.a))

    def test_finite_tree(self):
        # 0,1,2 = x,b,c. 3,4,5 = y,t,u. 6 = center v.
        edges=[(3,6),(6,7),(6,8),(6,9),(6,10),
               (8,11),(9,12),(10,13),(10,14)]
        pairs=[(1<<i)|(1<<j) for i,j in edges]
        z=F('.2134')
        powers=[z**k for k in range(16)]
        old=F(0)
        mass=[F(0)]*5
        for w in range(1<<15):
            if not all(w&e for e in pairs):
                continue
            if not w&7:
                old+=powers[w.bit_count()]
                continue
            m=powers[w.bit_count()]
            if not w&9:
                mass[0]+=2*m
                # Project b, keep c. Deleted b represented as one.
                if w&2:
                    mass[1]+=4*m
            elif not w&(2+16+32):
                mass[2]+=4*m
                # Project c, keeping x and the x,y clause.
                if w&4:
                    mass[3]+=8*m
            else:
                mass[4]+=4*m
        for out in mass:
            g=I(out/old).log()-W-mu*I(z).log()
            self.assertLess(g.b,F('-.013'))
            print('finite',float(g.b))

    def test_rows(self):
        # Independent direct word sums over all 19 nonempty upsets.
        for z in map(F,('.1','.21','.214','.3','1','3')):
            m=1+z
            for u in (F(1,2),F(1)):
                j=3+3*z+z*z
                k=m*m
                if u==1:
                    j=2*(j-(2+z)/m**2)
                    k=2*(k-1/m)
                r=2*m/(2*m+j-k)
                target=2*r*j
                self.assertEqual(target,4*val(P,z)/val(Q,z) if u<1
                                 else 4*val(R,z)/val(S,z))
                n=0
                for mask in range(1,256):
                    family={w for w in range(8) if (mask>>w)&1}
                    if any((w|v) not in family for w in family for v in range(8)):
                        continue
                    n+=1
                    inp=out=0
                    for w in family:
                        e=z**w.bit_count()
                        inp+=e
                        if not w&1:
                            out+=4*(1-r)*e*(1+z)
                        for a in range(1,8):
                            if (a|w)&1:
                                out+=4*e*r*(u if a&2 or w&6 else 1-u)*z**(a.bit_count()-1)
                    self.assertGreaterEqual(out,target*inp)
                self.assertEqual(n,19)
