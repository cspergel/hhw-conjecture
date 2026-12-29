"""Local checks for SIDE_RESET.md. All acceptance tests are rational."""
from fractions import Fraction as F
from math import comb
from unittest import TestCase
from test_compensation import p,q,mu
from test_pending import lg


def fan(k):
    # Positions x,b,c,e, then x',b',c', then x",b",c".
    clauses=[7,9]
    for i in range(k-1):
        x=1<<(4+3*i)
        clauses.extend((7*x,x|8))
    return tuple(clauses)


def hist(clauses,goods=0):
    n=max(clauses).bit_length()
    a=[0]*(n-goods.bit_count()+1)
    for w in range(1<<n):
        if not w&goods and all(w&c for c in clauses):
            a[w.bit_count()]+=1
    return tuple(a)


def lower_score(counts,weight,h,ratio):
    # Rational trial probabilities, corrected at the lowest two weights.
    m=next(i for i,x in enumerate(counts) if x)
    a=[x*ratio**(i-m) if x else 0 for i,x in enumerate(counts)]
    z=sum(a)
    a=[x/z for x in a]
    delta=weight-sum(i*x for i,x in enumerate(a))
    a[m]-=delta
    a[m+1]+=delta
    assert sum(a)==1 and sum(i*x for i,x in enumerate(a))==weight
    assert all(x>0 if n else x==0 for x,n in zip(a,counts))
    entropy=sum(x*lg(n/x) for n,x in zip(counts,a) if n)
    return h+entropy+weight*lg(p.interval()[0])+(len(counts)-1-weight)*lg(q.interval()[0])


# k, clauses, fixed goods, trial odds, claimed floor
cases=[
    (1,fan(1),2,'.225','.0124'),
    (2,fan(2),2,'.140','.056'),
    (2,fan(2),34,'.217','.129'),
    (3,fan(3),0,'.084','.313'),
    (2,(7,9,112,17),0,'.185','.652'),
    (3,fan(2)+(896,129),0,'.143','.638'),
    (1,fan(1),0,'.126','-.138'),
    (2,fan(2),0,'.0975','-.074'),
]


class Reset(TestCase):
    def test_gains(self):
        self.assertTrue(__debug__)
        for k,clauses,goods,ratio,bound in cases:
            g=goods.bit_count()
            a=hist(clauses,goods)
            self.assertEqual(len(a)-1+g,3*k+1)
            for w in (k*mu+p).interval():
                # Goods still count for the input debt.
                val=lower_score(a,w,2*k+F(g,2),F(ratio))+g*lg(q.interval()[0])
                self.assertGreater(val,F(bound),(k,goods,ratio,float(val)))
        for w in mu.interval():
            self.assertGreater(lower_score((0,3,3,1),w,1,F('.285')),F('-.094'))

    def test_shapes(self):
        self.assertEqual(hist(fan(1),2),(0,1,3,1))
        self.assertEqual(hist(fan(2),34),(0,0,1,6,5,1))
        for side in (2,4):
            self.assertEqual(hist(fan(1),side),hist(fan(1),2))
            for bit in (side,side<<4):
                self.assertEqual(hist(fan(2),bit),hist(fan(2),2))
            for other in (32,64):
                self.assertEqual(hist(fan(2),side|other),hist(fan(2),34))
        self.assertEqual(hist(fan(2)+(896,144)),hist(fan(2)+(896,129)))

    def test_type(self):
        for w in (mu+p).interval():
            c=F('.029')
            b=(w-1-2*c)/3
            a=1-3*b-c
            self.assertEqual(a+6*b+3*c,w)
            self.assertTrue(min(a,b,c)>F('.028'))
            h=a*lg(1/a)+3*b*lg(1/b)+c*lg(1/c)
            self.assertGreater(h+F('2.5')+w*lg(p.interval()[0])+
                               (4-w)*lg(q.interval()[0]),F('.01248'))
        self.assertTrue((3*(mu-1)/(1-3*p)).between('1.81475','1.81476'))

    def test_layers(self):
        # Compare convolution and a direct multinomial expression.
        coeff=[1]
        for n in range(1,33):
            b=[0]*(2*n+1)
            for i,x in enumerate(coeff):
                for j,c in enumerate((1,3,1)):
                    b[i+j]+=x*c
            for r in range(2*n+1):
                self.assertEqual(b[r],sum(comb(n,j)*comb(n-j,r-2*j)*3**(r-2*j)
                                           for j in range(r//2+1)))
            coeff=b
