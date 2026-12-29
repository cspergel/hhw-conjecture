"""Finite certificate for THREE_LABELS.md. Run with assertions enabled."""
from fractions import Fraction as F
from unittest import TestCase
from test_marked_return import I,W,mu,h
from test_anchor import power

m=F('.47')
df=F('1.557')
da=W+I('.075')
# Number of singles, doubles, assigned, numerator of prediction over 100.
table=((1,0,3,73),(2,0,2,84),(3,0,0,86),(0,1,1,61),(1,1,0,73))
S=1<<72


def bounds(d):
    z=power(d)
    lo,hi=int(z*S),int(z*S)+2
    a=da+(mu-1)*d
    f=df+m*d
    up=F(10**12+1,10**12)
    A=int(power(a.b)*up*S)+1
    B=int(power(f)*up*S)+1
    assert power(a.a)>power(f)*up
    return lo,hi,A,B


def check(d):
    z,t,A,B=bounds(d)
    U=3*S*S+3*S*z+z*z
    V=(S+z)**2
    for s,j,k,u in table:
        n=s+j
        costs=[(A*S)**(n-i)*(B*S)**i for i in range(n+1)]
        full=[U**(n-i)*V**i for i in range(n+1)]
        for f in range(n+1):
            r=min(n-f,s)
            miss=(2*S+z)**r*(S+z)**(s-r)*S**(2*n-s)
            base=u*full[f]-(2*u-100)*miss
            assert 2*u*full[f]*1000>100100*costs[f],(d,s,j,k,f)
            for g in range(f+1 if k else 1):
                num=base*S**k+u*full[g]*((S+z)**k-S**k)
                den=costs[f]*S**k+costs[g]*((S+t)**k-S**k)
                assert 2000*num>100100*den,(d,s,j,k,f,g)
    # Bare joint at .565. x+b with a guaranteed hit.
    for forced,cost in enumerate((A,B)):
        joint=2*(435*S*S+1130*(S+z)*(z if forced else S+z))
        assert joint>1001*cost*S
        guaranteed=2*(V if forced else U-S*S)
        assert 1000*guaranteed>1001*cost*S


class ThreeLabels(TestCase):
    def test_open(self):
        assert __debug__
        b,r=I('.338'),I('.475')
        s=(mu-1-b*m)/(1-b)
        self.assertTrue(F('.15')<s.a<s.b<F('.17'))
        x=1+r.log()+I('.075')
        y=1+b*r.log()+(1-b)*(1-r).log()+h(b)+b*df+(1-b)*(1+h(s))-W
        self.assertGreater(min(x.a,y.a),F('.0009'))
        self.assertGreater((2*h(I(m/2))).a,df+F('.016'))
        self.assertGreater((2+h(mu-1)-W).a,F('.28'))
        print('opening',float(x.a),float(y.a))

    def test_grid(self):
        self.assertLess(da.b,3)
        self.assertTrue(F('.25')<mu.a-1<mu.b-1<m<F('.5'))
        for i in range(-24*64,4*64+1):
            check(F(i,64))

    def test_words(self):
        for forced in (0,1):
            words=[v for v in range(1,8) if not forced or v&1]
            for z in (F(1,10),F(1,4),F(2)):
                mass=lambda v:z**(v.bit_count()-1)
                self.assertEqual(sum(map(mass,words)),
                                 (1+z)**2 if forced else 3+3*z+z*z)
                for bit in (1,2,4):
                    x=sum(mass(v) for v in words if not v&bit)
                    self.assertEqual(x,(0 if bit==1 else 1+z) if forced else 2+z)
                    self.assertLessEqual(sum(mass(v) for v in words if not v&(7-bit)),1)
                self.assertEqual(sum(2*z**(x+y) for x in range(forced,2)
                                     for y in (0,1)),2*(z if forced else 1+z)*(1+z))
