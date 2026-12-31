"""Exact interval certificate for arbitrary link forests."""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations
from unittest import TestCase


def log(x):
    """Lower dyadic approximation to log2 on positive rationals."""
    a,b=x.numerator,x.denominator
    assert a>0
    e=a.bit_length()-b.bit_length()
    if e>=0:
        b <<= e
    else:
        a <<= -e
    if a<b:
        a*=2
        e-=1
    a=(a<<48)//b
    for _ in range(22):
        a=a*a>>48
        e*=2
        if a>=2<<48:
            a>>=1
            e+=1
    return Q(e,1<<22)


def entropy(x):
    return x*log(1/x)+(1-x)*log(1/(1-x))


@lru_cache(None)
def score(p):
    q=1-p
    f,g=1-q*q,1-q**3
    m=1-q**3/(1+q)
    F,G=log(2*f),log(2*g)
    @lru_cache(None)
    def u(k,i,root=0):
        w=q**3/(1+q)**k*(f/g)**i
        return 1+i*G+k*F/2+log(1-w/m**(k-1+root))
    v=[(u(1,i,1)+u(1,j))/(3+i+j) for i in range(3) for j in range(3)]
    v+=[(u(1,i)+u(3,0))/(4+i) for i in range(3)]
    v+=[u(2,i)/(2+i) for i in range(2)]
    v+=[1+log(g**l-q**3*f**l)/(1+l) for l in (1,2,3)]
    return min(v),G


P=Q(3,20)
H=entropy(P)


def valid(lo,hi):
    L,G=score(lo)
    a=log(1/hi)
    z=log(1/(1-lo))
    for R,c in [(2,Q(82,100)),(4,Q(1,10))]:
        base=Q(2399,1000)+Q(3005,10000)*R
        for B in (0,Q(1,4),1) if R==4 else (0,Q(1,4)):
            if a+R*z+c*((1-B)*L+B*G)<=base:
                return False
        for B in (Q(1,4),1):
            D=1-c*B*(1+P)
            E=R-c*B*(2-P)
            result=D*a+E*z+c*((1-B)*L+B*(3+H))
            if result<=base+c*(270*B+40*(1-B))/1000:
                return False
    return True


def cover(lo,hi,depth=0):
    if valid(lo,hi):
        return 1
    if depth>=20:
        raise AssertionError((float(lo),float(hi)))
    mid=(lo+hi)/2
    return cover(lo,mid,depth+1)+cover(mid,hi,depth+1)


class Forest(TestCase):
    def test_intervals(self):
        print("Certified intervals",cover(Q(1,100),Q(2,5)))
        upper=-P*log(P)-(1-P)*log(1-P)
        self.assertGreater(2*entropy(P/2)-upper,Q(158,1000))

    def test_small_layers(self):
        for n in range(1,6):
            rows=[i for i in range(1,1<<n) if i.bit_count()<=3]
            for k in range(min(4,len(rows))+1):
                for family in combinations(rows,k):
                    if any(sum(bool(r&(1<<i)) for r in family)>2
                           for i in range(n)):
                        continue
                    a=[0]*(n+1)
                    for w in range(1<<n):
                        if all(w&r for r in family):
                            a[w.bit_count()]+=1
                    for j in range(1,n):
                        self.assertGreaterEqual(a[j]**2,a[j-1]*a[j+1])

    def test_accounting(self):
        for d,g,h,c,e in [(1,0,2,1,0),(1,0,1,2,0),(1,1,2,1,0),
                          (1,2,2,1,0),(1,1,1,2,0),(1,2,1,2,0),
                          (2,0,3,2,0),(2,2,4,1,1)]:
            self.assertLessEqual(23990*d+3005*g-10000*(h+c),3990*e)
            self.assertGreaterEqual(2*d,g)
        for h,c in [(2,0),(1,1)]:
            self.assertEqual(23990-10000*(h+c),3990)

    def test_reservations(self):
        words=[w for w in range(64) if w&7 and w&56 and w&9]
        expected=[[5,14,14,6,1],[1,6,9,5,1],[0,1,5,4,1],
                  [0,0,2,3,1],[0,0,0,2,1]]
        for j,row in enumerate(expected):
            self.assertEqual(row,[min(sum(w.bit_count()==k and w&s==s for w in words)
                                   for s in range(64) if s.bit_count()==j)
                                  for k in range(2,7)])
            for i in range(j):
                self.assertTrue(all(not r or expected[i][k]>=2
                                    for k,r in enumerate(row[:-1])))
        a=[37,249,421,263,30]
        self.assertEqual(sum(a),1000)
        self.assertEqual(sum(j*x for j,x in enumerate(a,2)),4000)
        lower=sum(Q(x,1000)*log(Q(1000*m,x)) for x,m in zip(a,[2,12,18,10,1]))
        z=Q(3023,2000)
        upper=-log(z**4/sum(m*z**i for i,m in enumerate(expected[0],2)))
        print("Dense layer",float(lower),float(upper))
        self.assertGreater(lower,Q(5418,1000))
        self.assertLess(upper,Q(5202,1000))
