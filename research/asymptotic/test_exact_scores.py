"""Rational enclosures for EXACT_SCORES.md. All tests use integers."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import P,lg


class I:
    def __init__(self,a,b=None):
        self.a=F(a)
        self.b=self.a if b is None else F(b)
        assert self.a<=self.b

    def __add__(self,x):
        x=box(x)
        return I(self.a+x.a,self.b+x.b)

    __radd__=__add__

    def __neg__(self):
        return I(-self.b,-self.a)

    def __sub__(self,x):
        return self+-box(x)

    def __rsub__(self,x):
        return box(x)+-self

    def __mul__(self,x):
        x=box(x)
        vals=[a*b for a in (self.a,self.b) for b in (x.a,x.b)]
        return I(min(vals),max(vals))

    __rmul__=__mul__

    def __truediv__(self,x):
        x=box(x)
        assert x.a>0
        return self*I(1/x.b,1/x.a)

    def __rtruediv__(self,x):
        return box(x)/self

    def __pow__(self,n):
        assert type(n)==int and n>=0 and self.a>=0
        return I(self.a**n,self.b**n)

    def log(self):
        return I(lg(self.a),lg(self.b)+F('1e-12'))


def box(x):
    return x if isinstance(x,I) else I(x)


p=I(P,P+F('1e-19'))
q=1-p
low,high=I('.35'),I('3.10')


def calc(g,k,h,z):
    # Polynomial parts only. Derivative is with respect to log z.
    r=p*z
    f=q+r
    a=(f+q)/2
    gap=f**g-a**g
    scale=1-F(1,2**g)
    b=q**g*(q/f)**k
    v=gap/(2*scale*b)
    gamma=((f+q)**g-f**g)/(2**g-1)
    gp=g*r*((f+q)**(g-1)-f**(g-1))/(2**g-1)
    vp=g*r*(f**(g-1)-a**(g-1)/2)/(2*scale*b)+k*r/f*v
    deriv=gp/gamma-(h+g)*p+h*r/f+vp/(1-v)
    score=gamma.log()+h*f.log()-(g+h)*p*z.log()-(1-v).log()
    rho=(2*b-f**g)/(2*scale*b-gap)
    return deriv,score,v,rho


# g,k,h and rounded root, then floor of log2 score times 10^6.
rows=[
 (1,0,0,'1.35857017',-138037),
 (1,1,0,'.95909300',-78609),
 (1,2,0,'.77208563',-37915),
 (1,3,0,'.65805858',-6385),
 (2,0,0,'.96952049',-105443),
 (2,1,0,'.80817320',-47162),
 (2,2,0,'.70114222',1360),
 (3,0,0,'.82161648',-59913),
 (3,1,0,'.71651213',6486),
 (4,0,0,'.72199057',10270),
 (1,3,1,'.73337958',6905),
]


class Scores(TestCase):
    def test_roots(self):
        assert __debug__
        self.assertTrue((3-4*p.a)**2>5>(3-4*p.b)**2)
        for g,k,h,x,floor in rows:
            # Refine by rational bisection with interval signs.
            l,u=F(x)-F('1e-6'),F(x)+F('1e-6')
            self.assertLess(calc(g,k,h,I(l))[0].b,0)
            self.assertGreater(calc(g,k,h,I(u))[0].a,0)
            for _ in range(16):
                t=(l+u)/2
                d=calc(g,k,h,I(t))[0]
                if d.b<0:
                    l=t
                else:
                    self.assertGreater(d.a,0)
                    u=t
            _,s,v,rho=calc(g,k,h,I(l,u))
            self.assertGreater(v.a,0)
            self.assertLess(v.b,F(1,2))
            self.assertGreater(rho.a,0)
            self.assertLess(rho.b,1)
            self.assertGreater(s.a,F(floor,10**6))
            self.assertLess(s.b,F(floor+1,10**6))
            self.assertLess(s.b,I('1.008').log().a)
            print(g,k,h,'score',round(float(s.a),9),'rho',round(float(rho.a),6))

    def test_middle(self):
        for g in range(1,5):
            self.assertGreater(calc(g,0,0,low)[2].a,F('.01'))
            for j in range(35,310,5):
                a,b=I(F(j,100)),I(F(j+5,100))
                f=q+p*a
                gamma=((f+q)**g-f**g)/(2**g-1)
                self.assertGreater((gamma.log()-g*p*b.log()).a,I('.51').log().b)
        self.assertGreater((-(2*p).log()-q*high.log()).a,0)
        self.assertGreater((-(2*p).log()+(F(-1,2)+2*p)*high.log()).a,0)

    def test_left(self):
        r=p*low
        f=q+r
        for m,t in [(1,p),(2,1+p),(3,F(1,2)+4*p)]:
            total=f if m==1 else f**m-q**m
            cost=I(1) if m==1 else 2*p if m==2 else I('.5')
            self.assertGreater((total.log()-cost.log()-t*low.log()).a,I('1.025').log().b)
            self.assertLess((m*r*f**(m-1)/total-t).b,0)

    def test_right(self):
        r=p*high
        f=q+r
        self.assertGreater((r/f-p).a,0)
        self.assertGreater((r/(f+q)-p).a,0)
        self.assertLess((q/f).b,F('.59'))
        self.assertGreater((((f+q)/2).log()-p*high.log()).a,I('.888').log().b)
        for g in range(2,5):
            self.assertGreater(2*F('.888')**g*(1-F('.59')**g),F('1.008'))
        for u,v in [(f,q),((f+q)/2,q/2)]:
            self.assertGreater(((F('1.55')*u-F('1.10')*v).log()-p*high.log()).a,
                               I('1.008').log().b)

    def test_literal_words(self):
        # Rational proxy inputs for polynomial identities, not the
        # directed interval enclosures used in the score test.
        for z in (F('.35'),F('.66'),F(1),F('3.10')):
            R,Q=z*P,1-P
            f=R+Q
            def sums(n,clause):
                allowed=[x for x in range(1<<n) if x&clause]
                return [sum(R**w.bit_count()*Q**(n-w.bit_count())
                            for w in allowed if not (w&bit)) for bit in (0,1)]
            for x,y,u in zip(sums(2,2),sums(2,3),sums(3,7)):
                self.assertEqual(f*x+Q*y,u)

    def test_matching_words(self):
        for g,k,h,x,_ in rows:
            R,Q=F(x)*P,1-P
            f=R+Q
            n=2*g+k
            selected=sum(1<<(2*i) for i in range(g))
            selected|=((1<<k)-1)<<(2*g)
            avg=[F(0),F(0)]
            b=Q**g*(Q/f)**k
            a=(f+Q)/2
            rate=(2*b-f**g)/(2*b*(1-F(1,2**g))-f**g+a**g)
            for active,u in [(True,rate),(False,1-rate)]:
                req=[(3 if active else 2)<<(2*i) for i in range(g)]
                # Remove the common z^(gp) in the denominator and
                # omit the optional independent outside helper.
                norm=((2 if active else 1)*R)**g*f**k
                for w in range(1<<n):
                    if all(w&e for e in req):
                        avg[int(bool(w&selected))]+=u*R**w.bit_count()*Q**(n-w.bit_count())/norm
            self.assertEqual(*avg)
            gamma=((f+Q)**g-f**g)/(2**g-1)
            v=(f**g-a**g)/(2*b*(1-F(1,2**g)))
            self.assertEqual(sum(avg),gamma/(1-v))
