"""Finite checks for LAST_PATH.md, using the older menus with new path rows."""
from fractions import Fraction as F
from unittest import TestCase
import test_reopen as reopen
import test_path_crossings as cross
import test_mixed_paths as mixed
from test_path_crossings import t,A,U,W,TWO,mul

old={t.path(i):t.data[t.path(i)] for i in (3,4,6)}


def setUpModule():
    assert __debug__
    reopen.setUpModule()
    t.data[t.path(4)]=(F('3.063'),F('4.2905'))
    t.data[t.path(6)]=(F('4.314'),F('6.307'))
    t.exact.cache_clear()


def tearDownModule():
    t.data.update(old)
    t.exact.cache_clear()


class Inherited(TestCase):
    def test_menus(self):
        r=cross.Revised()
        r.test_inherited()
        r.test_short_frontier()
        r.test_tight_moves()
        r.test_path_closure()
        r.test_long_crossings()
        r.test_remaining_crossings()
        for s in t.data:
            if s in (t.TRI,TWO):
                continue
            if s in (U,W,t.FORK,t.BOW,t.LONG):
                c=t.weights(s,t.dim(s))
                cost={U:26,W:46,t.FORK:38,t.BOW:177,t.LONG:25}[s]
            elif s[0]==7:
                c=t.chain_counts(True,len(s)-1,0,0)[0]
                cost=96 if s==t.arm(0) else 42 if s==A else 70
            else:
                self.assertEqual(s,t.path(len(s)))
                c=t.chain_counts(False,len(s),0,0)[0]
                cost={2:118,3:165,4:130}.get(len(s),105)
            self.assertTrue(t.check(s,0,[(0,0,0,c,())],F(cost,1000)-1),s)

    def test_reopening(self):
        u=reopen.Reopen()
        u.test_paths()
        u.test_arms()
        u.test_triples()
        u.test_other()
        reopen.certify(t.path(6),1,1,True)

    def test_interiors(self):
        for m in range(2,7):
            s=t.path(m)
            for j in range(1,m):
                if (m,j)!=(4,2):
                    self.assertTrue(t.check(s,0,t.small(s,1<<j,0,True)))
            if m not in (2,4):
                self.assertTrue(t.check(s,0,t.small(s,1+(1<<m),0,True)))
        for s,i,v in [(t.path(2),5,'.122'),(t.path(4),4,'.0044'),
                      (t.path(4),17,'.031'),(TWO,9,'.012'),
                      (A,6,'.011'),(t.arm(3),6,'.060'),
                      (t.arm(3),8,'.048'),(t.arm(3),34,'.0008')]:
            mixed.check_split(s,0,t.weights(s,t.dim(s)),t.small(s,i,0,True),F(v))

    def test_short_endpoints(self):
        # Keep the earlier sufficient ranges only where needed.
        m,i,k,x,h,r,*_=mixed.ROWS[0]
        self.assertEqual((m,i,k),(2,1,57))
        f,g,_=mixed.line(m,i,x,h,r)
        self.assertGreater(min(f,F('.57')*g+F('.43')*f),F('.00051'))
        s,g=mixed.coupled(2,1)
        a=F('.995')
        self.assertTrue(0<s<a)
        self.assertGreater(g+a*mixed.h_lower(s/a)-mixed.h_lower(s),F('.00051'))

# Lower forced-fiber probability in thousandths and a tilt in ten-thousandths.
FORCED=[(2,205,9446),(6,0,10460)]


class Forced(TestCase):
    def test_sign(self):
        from math import comb
        def val(c,y):
            return sum(a*y**i for i,a in enumerate(c))

        def D(c):
            return tuple(i*a for i,a in enumerate(c))

        for m,k,r in FORCED:
            M,H=t.data[t.path(m)]
            f,z=F(k,1000),F(r,10000)
            y=z*t.P/t.Q
            a=t.chain_counts(False,m,0,0)[0]
            b=t.chain_counts(False,m,1,1)[1]
            e=(1,1)
            self.assertEqual(b,t.weights(t.path(m)+(1+(1<<(m+1)),),m+2))
            # At the split, both log bounds have a positive margin.
            g=H+(m+1)*t.lg(t.Q)+t.lg(val(a,y))+M*t.lg(1/z)
            h=g+1+(1-f)*t.lg(val(b,y)/(val(a,y)*(1+y)))
            self.assertGreater(min(g,h),F('.0001'))
            self.assertLess(val(D(a),y),M*val(a,y))
            # Numerator of the log derivative on the right.
            prod=lambda u,v,w:mul(mul(u,v),w)
            rows=[prod(D(a),b,e),prod(a,D(b),e),prod(a,b,D(e)),prod(a,b,e)]
            c=[f*x+(1-f)*(v-w)-M*u for x,v,w,u in zip(*rows)]
            for j in range(len(c)):
                self.assertGreaterEqual(sum(c[i]*comb(i,j)*y**(i-j)
                                            for i in range(j,len(c))),0,(m,j))

class ThreeRanges(TestCase):
    def test_three_ranges(self):
        from math import comb
        def val(c,y):
            return sum(a*y**i for i,a in enumerate(c))

        def D(c):
            return tuple(i*a for i,a in enumerate(c))

        p,q=t.P,t.Q
        for m,start,stop,cost in [(3,600,840,0),(5,800,1000,0),(7,900,1000,0),
                                  (4,950,1160,0)]:
            M,H=t.data[t.path(m)]
            a=t.chain_counts(False,m,0,0)[0]
            b=t.chain_counts(False,m,1,1)[1]

            def mass(c,z):
                return val(c,z*p/q)*q**(len(c)-1)

            def base(z):
                return H+F(cost,1000)+t.lg(mass(a,z))+M*t.lg(1/z)

            left,right=F(start,1000),F(stop,1000)
            self.assertGreater(base(left),F('.00001'))
            y=right*p/q
            self.assertLess(val(D(a),y),M*val(a,y))
            high=base(right)+1+t.lg(val(b,y)/(val(a,y)*(1+y)))
            self.assertGreater(high,F('.00001'))
            c=[x-v-M*u for x,v,u in zip(mul(D(b),(1,1)),mul(b,(0,1)),mul(b,(1,1)))]
            for j in range(len(c)):
                self.assertGreaterEqual(sum(c[i]*comb(i,j)*y**(i-j)
                                            for i in range(j,len(c))),0,(m,j))

            def eta(z):
                if m==3:
                    return -t.lg(2*(q+p*z)/(2*q+p*z))
                w,h=t.data[t.path(m-2)]
                return h-t.lg(1/mass(t.chain_counts(False,m-2,0,0)[0],z))-w*t.lg(z)

            for k in range(start,stop):
                l,r=F(k,1000),F(k+1,1000)
                e=max(eta(l),eta(r))
                self.assertGreater(base(r)-e/2-e*e/8,F('.00001'),(m,k))


class ShortBarrier(TestCase):
    def test_bracket(self):
        p,q=t.P,t.Q
        M,H=t.data[t.path(2)]
        R,K=t.data[t.path(3)]
        lo,hi=F('1.17936'),F('1.17937')

        def path(z):
            r=p*z
            f=q+r
            return r*f*f+q*r*r

        def N(z):
            return q*p*z*(q+p*z)

        def slope(z):
            r=p*z
            return (r*q*q+6*r*r*q+3*r**3)/path(z)-M

        def log_ratio(z):
            return t.lg(q*N(z))+K-R*t.lg(z)

        self.assertGreater(log_ratio(lo),F('1e-8'))
        self.assertLess(log_ratio(hi),-F('1e-8'))
        self.assertLess(log_ratio(F(2)),-F('.5'))
        self.assertGreater(log_ratio(F(2)),F('-1'))
        self.assertLess(p*2/(q+p*2),F('.33'))
        self.assertTrue(F('-.17')<slope(lo)<slope(hi)<0<slope(F(2)))
        self.assertLess(-H-t.lg(path(hi))+M*t.lg(hi),F('.062205')-F('1e-8'))
        self.assertGreater(-H-t.lg(path(lo))+M*t.lg(lo),F('.062202')+F('1e-8'))
        # f = 1 - A F/(2 q N), so here f = 1 - A/(2 q^2 p z).
        def forced(z):
            return 1-path(z)/(2*q*q*p*z)
        self.assertTrue(F('.04362')<forced(hi)<forced(lo)<F('.04364'))
        self.assertLess(4*(p*hi)**2*(q+p*hi),path(lo))
        self.assertLess(2*(F('.04364')+p*hi/(q+p*hi)),F('.9'))
        self.assertGreater(H+t.lg(path(hi))-M*t.lg(hi),F('-.07'))

    def test_local_counts(self):
        # x,b,c,y in this order. Context zero forces y=1.
        for forced in (False,True):
            for z in (F('1.17936'),F('1.17937')):
                r,q=t.P*z,t.Q
                f=r+q
                n=q*r*f
                a=r*f*f+q*r*r
                norm=r if forced else f
                hits=misses=0
                for word in range(16):
                    if not word&3 or not word&6 or (forced and not word&8):
                        continue
                    w=word.bit_count()
                    mass=r**w*q**(4-w)
                    if word&9:
                        hits+=mass
                    else:
                        misses+=mass
                self.assertEqual((hits+misses)/norm,a)
                self.assertEqual(misses,0 if forced else q*n)

class Leaf(TestCase):
    def test_partner(self):
        from math import comb
        p,q=t.P,t.Q
        M,H=t.data[t.path(2)]
        z=F('.9446')
        y=z*p/q
        a=t.weights(t.path(2),3)
        d=(0,4,6,4,1)
        # Positive path and old four-set, with the additional cross pair.
        c=t.weights((3,6,120,9),7)
        neg=mul((0,1,1,0),(0,3,3,1,0))
        self.assertEqual(tuple(x-v for x,v in zip(mul(a,d),neg)),c)
        def val(v):
            return sum(x*y**i for i,x in enumerate(v))
        def D(v):
            return tuple(i*x for i,x in enumerate(v))
        g=H+3*t.lg(q)+M*t.lg(1/z)
        self.assertGreater(g+t.lg(val(a)),F('.0001'))
        self.assertLess(val(D(a)),M*val(a))
        self.assertGreater(1+g+t.lg(val(c)/val(d)),F('.066'))
        co=[x-v-M*w for x,v,w in zip(mul(D(c),d),mul(c,D(d)),mul(c,d))]
        for j in range(len(co)):
            self.assertGreaterEqual(sum(co[i]*comb(i,j)*y**(i-j)
                                        for i in range(j,len(co))),0,j)
