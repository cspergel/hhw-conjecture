"""Rational local checks for LAYER_AVERAGE.md. No external packages."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb
from unittest import TestCase


@lru_cache(None)
def deficit(u, upper=False):
    """Bound 1-h via the series for (1+x)ln(1+x)+(1-x)ln(1-x)."""
    x=(1-2*u)**2
    n=6 if upper else 16
    partial=sum(x**i/(2*i*(2*i-1)) for i in range(1,n+1))
    if upper:
        return (partial+x**7/(182*(1-x)))/Q('.6931')
    return partial/Q('.694')


def cells():
    for i in range(618,724):
        yield i,6,Q('.03' if i<700 else '.025' if i<722 else '.023')
    for i in range(500,619):
        yield i,5,Q('.03')


class Average(TestCase):
    def test_grid(self):
        # ln(2) = 2 atanh(1/3)
        lower=sum(Q(2,(2*i+1)*3**(2*i+1)) for i in range(6))
        self.assertTrue(Q('.6931')<lower<lower+Q(9,4*13*3**13)<Q('.694'))
        # derivative at u=.39 even with maximal linear term
        self.assertLess(Q(39,61)**3*2,1)
        count=0
        for i,B,c in cells():
            a,b=Q(i,1000),Q(i+1,1000)
            F=max(deficit(q,True)+c*q+(1/(1+q)-q if B==6 else 0)
                  for q in (a,b))
            P=deficit(1/(1+a),True)+(F+c*b)/(1+a)
            for w in range(2,2*B):
                for l in range(w+1):
                    k=w-l
                    z=c*w-int(w>=B)
                    if w==2 and l==0:
                        k=1
                        u=min(b*b,(1-Q('.694')*c)/2)
                        pay=2*(u-Q(1,2))**2/Q('.694')
                    else:
                        u=b**w/(1+a)**l
                        self.assertLess(u,Q('.39'))
                        pay=deficit(u)
                    slack=pay+z*u-k*F-l*P
                    self.assertGreater(slack,Q('.00004'),(i,B,w,k,l,float(slack)))
                    count+=1
        self.assertEqual(count,106*75+119*52)

    def test_canonical(self):
        for p in (Q(1,3),Q('.28'),Q('.38')):
            q=1-p
            rate=p+1/(1+q)
            slope=1+1/(1+q)**2
            D,G=rate+q*slope,rate-p*slope
            for x,y in product((0,1),repeat=2):
                old=(D if x else G)+(D if y else G)
                new=[0,1+G/2,1+D][x+y]
                self.assertEqual(1+new-old,(x-p)*(y-p)/(1+q)**2)

    def test_conditional(self):
        for f in range(2,9):
            for b in range(8):
                for t in range(f+b+1):
                    weights=[comb(f,i)*comb(b,t-i)*2**(b-t+i)
                             if 0<=t-i<=b else 0 for i in range(f+1)]
                    single=Q(sum(i*w for i,w in enumerate(weights)),f*sum(weights))
                    joint=Q(sum(i*(i-1)*w for i,w in enumerate(weights)),f*(f-1)*sum(weights))
                    self.assertTrue(0<=single**2-joint<=Q(1,2*(f+b-1)))

    def test_pair_scan(self):
        for n in range(2,13):
            for d in range(1,n):
                total=0
                for word in combinations(range(n),d):
                    j=used=0
                    while j+1<n:
                        used+=1+int(j in word or j+1 in word)
                        j+=1 if j in word else 2
                    total+=used+int(j<n)
                p=Q(d,n)
                q=1-p
                self.assertLessEqual(Q(total,comb(n,d)),n*(p+1/(1+q))+1/(1-q*q))
