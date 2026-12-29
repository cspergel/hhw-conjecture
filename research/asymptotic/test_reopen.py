"""Rational interval verification for REOPEN.md."""
from fractions import Fraction as F
from unittest import TestCase
from functools import lru_cache
import test_mixed_paths as mixed
import test_path_crossings as cross
from test_path_crossings import t,A,U,W,TWO,mul,singles


old=t.data[t.path(3)]


def setUpModule():
    assert __debug__
    t.data[t.path(3)]=(old[0],F('3.287'))
    t.exact.cache_clear()


def tearDownModule():
    t.data[t.path(3)]=old
    t.exact.cache_clear()


def menu(s,i,j,private):
    n=t.dim(s)+j
    if private:
        # Both modes assign all positions. No residual projection here.
        if s in (U,W,t.BOW,t.FORK,t.LONG):
            c=t.weights(s,n)
            hit=t.weights(s+(i+(((1<<j)-1)<<t.dim(s)),),n)
        else:
            arm=s[0]==7
            m=len(s)-int(arm)
            assert s==(t.arm(m) if arm else t.path(m))
            neg,hit=t.chain_counts(arm,m,i,j)
            c=tuple(map(sum,zip(neg,hit)))
        opts=[(0,0,0,hit,())]
    else:
        assert t.dim(s)<=9
        opts=t.small(s,i,j,False)
        c=t.weights(s,n)
    return opts+[(n,0,0,(1,),()),(0,0,-1,c,())]


def certify(s,i,j,private,margin=F('.0001'),left=F(0)):
    """Subdivide until a single entropy tangent works on each interval."""
    M,H=t.data[s]
    opts=menu(s,i,j,private)
    n=t.dim(s)+j

    @lru_cache(None)
    def witness(x):
        target=M+j*x
        ends=[]
        for sign in (-1,1):
            pair=t.proposed_pair(opts,float(target)+sign*1e-7)
            assert len(pair)==2,(s,i,j,x)
            _,_,o,k=pair[0 if sign==-1 else 1]
            d,g,b,c,u=o
            assert 100000<=k<=6000000
            assert d+g+len(c)-1+t.dim(u)==n
            if b==-1:
                assert o==opts[-1]
                w,v=t.exact((0,0,0,c,()),F(k,10**6))
                v-=1
            else:
                assert 0<=b<=d
                w,v=t.exact(o,F(k,10**6))
            ends.append((w,v))
        (l,a),(r,b)=ends
        assert l+F('1e-8')<target<r-F('1e-8')
        return l,a,r,b

    def paid(x,mid):
        l,a,r,b=witness(x)
        w=M+j*x
        h=H-margin+j*(x*t.lg(mid/t.P)+(1-x)*t.lg((1-mid)/t.Q))
        return (r-w)*(a+h)+(w-l)*(b+h)>F('1e-7')

    def cover(lo,hi,level):
        mid=(lo+hi)/2
        if paid(lo,mid) and paid(hi,mid):
            return 1
        assert level<15,(s,i,j,lo,hi)
        return cover(lo,mid,level+1)+cover(mid,hi,level+1)

    return cover(left,F(1),0)


class Reopen(TestCase):
    def test_paths(self):
        count=0
        for m in range(2,28):
            s=t.path(m)
            count+=certify(s,1,1,m>=8)
            if m<8:
                count+=certify(s,1,2,True)
        print("Path intervals",count)
        certify(t.path(2),1,1,True,margin=F('-.081'))

    def test_triples(self):
        s=t.arm(0)
        self.assertTrue(1+t.P<t.data[s][0] and t.data[s][0]+F('.49')<t.data[A][0])
        print("Triple intervals",certify(s,1,1,False,left=F('.49'))+certify(s,1,2,True))

    def test_other(self):
        count=0
        for s in (U,W,t.BOW,t.FORK,t.LONG):
            for i in singles(s):
                if i.bit_count()==1:
                    count+=certify(s,i,1,False)
        print("Other intervals",count)

    def test_arms(self):
        count=0
        for m in range(1,57):
            s=t.arm(m)
            count+=certify(s,2,3,True)
            count+=certify(s,1<<(m+2),2,True)
        print("Arm intervals",count)

    def test_previous(self):
        suite=cross.Revised()
        for name in sorted(dir(suite)):
            if name.startswith("test_"):
                getattr(suite,name)()
        mixed.HighMiss().test_high()
        mixed.HighMiss().test_coupled()
        mixed.MixedPaths().test_coverage()
        mixed.Split().test_free()
        # Only the uniform cost on length five and one nonpath
        # example need weaker figures than the original checks.
        for m,i,k,x,h,r,y,j,u,c in mixed.ROWS:
            if m==5:
                c=28
            for limit,z,keep,pred,floor in [(F(k,100),x,h,r,F('.0005')),
                                           (F(1),y,j,u,-F(c,1000))]:
                f,g,s=mixed.line(m,i,z,keep,pred)
                self.assertGreater(min(f,limit*g+(1-limit)*f),floor+F('1e-8'))
        for s,i,v in [(t.path(2),5,'.122'),(t.path(4),4,'.0044'),
                      (t.path(4),17,'.031'),(TWO,9,'.012'),
                      (A,6,'.011'),(t.arm(3),6,'.060'),
                      (t.arm(3),8,'.048'),(t.arm(3),34,'.0008')]:
            mixed.check_split(s,0,t.weights(s,t.dim(s)),t.small(s,i,0,True),F(v))

# Lower forced-fiber probability in thousandths and a tilt in ten-thousandths.
FORCED=[(2,205,9446),(3,24,6750),(4,130,9136),
        (5,37,8424),(6,33,9949),(7,6,9570)]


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
                                  (4,950,1160,35),(6,950,1085,6)]:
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

class Feedback(TestCase):
    def test_identical_hidden_bits(self):
        # Every deleted bit is a copy of the SAME fair bit. With no
        # feedback, the discrepancy has second moment (n/2)^2.
        L=3
        blocks=6
        public=[[(F(1,2),0,0),(F(1,2),1,0)]]
        for _ in range(blocks):
            nxt=[]
            for group in public:
                prior=sum(w for w,x,d in group)
                mean=sum(w*x for w,x,d in group)/prior
                children=[[],[]]
                for w,x,d in group:
                    z=L*(x-mean)
                    prob=(1+z/L)/2
                    self.assertEqual(prob*L-(1-prob)*L,z)
                    for i,u in enumerate([1-prob,prob]):
                        children[i].append((w*u,x,d+z))
                for group2 in children:
                    self.assertEqual(sum(r[0] for r in group2),prior/2)
                nxt.extend(children)
            public=nxt
        variance=sum(w*d*d for group in public for w,x,d in group)
        self.assertLess(variance,F((L*blocks)**2,4))

    def test_increasing_fibers(self):
        # Enumerate every increasing family up to three erased bits.
        for j in range(1,4):
            size=1<<j
            for mask in range(1,1<<size):
                c={i for i in range(size) if mask>>i&1}
                if any(i|(1<<k) not in c for i in c for k in range(j)):
                    continue
                self.assertTrue(0 not in c or len(c)==size)
                for z in [F(1,3),F(3,2)]:
                    def wt(i):
                        return (t.P*z)**i.bit_count()*t.Q**(j-i.bit_count())
                    miss=(wt(0) if 0 in c else 0)/sum(wt(i) for i in c)
                    self.assertLessEqual(miss,(t.Q/(t.Q+t.P*z))**j)
