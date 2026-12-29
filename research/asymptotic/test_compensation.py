"""Exact arithmetic and labeled tests for COMPENSATION.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_padding_odds import log,ln
from test_pending import P,weights,arm,check,data
from test_narrow import inventory


class Field:
    """a + b p with 4p^2 - 6p + 1 = 0, p the smaller root."""
    def __init__(self,a=0,b=0):
        if isinstance(a,Field):
            self.a,self.b=a.a,a.b
        else:
            self.a,self.b=F(a),F(b)

    def __add__(self,y):
        z=Field(y)
        return Field(self.a+z.a,self.b+z.b)

    __radd__=__add__

    def __neg__(self):return Field(-self.a,-self.b)
    def __sub__(self,y):return self+(-Field(y))
    def __rsub__(self,y):return -self+y

    def __mul__(self,y):
        z=Field(y)
        return Field(self.a*z.a-self.b*z.b/4,
                     self.a*z.b+self.b*z.a+F(3,2)*self.b*z.b)

    __rmul__=__mul__

    def __truediv__(self,y):
        z=Field(y)
        w=Field(z.a+F(3,2)*z.b,-z.b)
        norm=z*w
        assert not norm.b and norm.a
        return self*w*(1/norm.a)

    def __rtruediv__(self,y):return Field(y)/self
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        return Field(1) if not n else self*self**(n-1)

    def __eq__(self,y):
        z=self-y
        return not z.a and not z.b

    def interval(self):
        a=self.a+self.b*P
        b=a+self.b*F(1,10**19)
        return min(a,b),max(a,b)

    def between(self,a,b):
        x,y=self.interval()
        return F(a)<x<=y<F(b)


p=Field(0,1)
q=1-p
D=1-q**3
r=(D-p)/(D-p+2*p*q)
Z=4*(1-r)*D
t0=Z/(8*p*q)
s=r/t0
u=1+(2-s)*p
v=3*p/D
mu=t0*u+(1-t0)*v
s2=Z/(8*q*((1-t0)*(1-q*q)+t0*p))
s3=Z/(16*p*q*q*s2)


class Compensation(TestCase):
    def test_bounds(self):
        self.assertTrue((3-4*P)**2>5>(3-4*(P+F(1,10**19)))**2)
        self.assertEqual(Z,4*(2*r*p*q+(1-r)*p))
        self.assertEqual(s,8*r*p*q/Z)
        for x,a,b in [(r,'.47493','.47494'),(t0,'.79944','.79945'),
                      (s,'.59407','.59408'),(u-v,'.05074','.05075'),
                      (mu,'1.25833085','1.25833086'),
                      (s2,'.68783','.68784'),(s3,'.71831','.71832')]:
            self.assertTrue(x.between(a,b))
        lo,hi=Z.interval()
        self.assertGreater(log(lo),F('-.01717816'))
        self.assertLess(-log(1/hi),F('-.01717815'))
        self.assertTrue((2*s*s-8*(u-v)**2).between('.681',1))
        self.assertLess(F('.98')*ln(F(2))[1],F('.681'))
        for a,b in [(q,p),(q*q,2*p*q),(3*p*q*q/D,3*p*p*q/D)]:
            self.assertTrue(a.between('.6',1) and b.between('.18',1))
            self.assertTrue((1/a+1/b).between(0,8))

    def test_sums(self):
        # Project the first miss, with the retained bit last.
        leaves=[Field() for _ in range(4)]
        for miss in product((0,1),repeat=3):
            y=Field(1)
            for flag,prob in zip(miss,(t0,s2,s3)):
                y*=prob if flag else 1-prob
            for x,b,c in product((0,1),repeat=3):
                w=x+b+c
                if not w:continue
                if miss[0] and not x:
                    if not b:continue
                    leaf=0
                elif not miss[1] or b:leaf=1
                else:leaf=3 if miss[2] and not c else 2
                leaves[leaf]+=y*(8 if leaf<2 else 16)*p**w*q**(3-w)
        self.assertEqual(leaves,[Z]*4)

    def test_drift(self):
        for t in (Field(0),t0,q,Field(1)):
            shift=(t0-t)*(u-v)
            for active in [0,1]:
                mean=(u if active else v)+shift
                self.assertEqual(mean-mu,(u-v)/s*(active*s-t*s))
            self.assertEqual(t*(u+shift)+(1-t)*(v+shift),mu)

    def test_private(self):
        with inventory():
            m=mu.interval()[0]
            self.assertLess(mu.interval()[1]-m,F(1,10**16))
            a=arm(0)
            data[a]=(m,1)
            # Private pair from a single triple, then contract.
            self.assertTrue(check(a,0,[(1,0,1,(1,2,1),())],F('-.4')))
            # One position each from two positive triples.
            words=weights((7,56,9),6)
            opts=[(0,0,0,words,())]
            # Use a dummy key of size six with the total target and price.
            key=(7,56)
            data[key]=(2*m,2)
            self.assertTrue(check(key,0,opts,F('-.16')))

    def test_density(self):
        self.assertTrue((1-2*p).between('.618','.619'))
        self.assertGreater(1+log(q.interval()[0]),F('.694'))
        self.assertGreater(F('.694')*F('.618'),F('1.5')*F('.191'))
        c=(1-3*p)/(mu-3*p)
        self.assertTrue(c.between('.62308476','.62308477'))
        ratio=F('2.978819')
        self.assertGreater((3-ratio)/2-(ratio-1)/2*F('.01717816')*F('.62308477'),
                           F('.00000039'))
