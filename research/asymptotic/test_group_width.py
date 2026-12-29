"""Entropy checks for GROUP_WIDTH.md. Rational tilt brackets."""
from functools import lru_cache
from fractions import Fraction as F
from unittest import TestCase
from test_anchor import t,mul
from test_hidden_triples import p,mu


@lru_cache(None)
def counts(i,j,k,l):
    total=miss=(1,)
    for _ in range(i):
        total=mul(total,(0,3,3,1))
        miss=mul(miss,(0,2,1,0))
    for _ in range(j):
        total=mul(total,(0,2,1))
        miss=mul(miss,(0,1,0))
    total=mul(total,t.binomial(k+l))
    miss=mul(miss,t.binomial(l)+(0,)*k)
    return total,miss


def margin(weighted,target):
    # Start with [0,16] and bisect to the nearest 1/4096.
    lo,hi=0,16*4096
    while hi-lo>1:
        mid=(lo+hi)//2
        if t.evaluate(weighted,F(mid,4096))[0]<target:
            lo=mid
        else:
            hi=mid
    assert lo>1
    a,x=t.evaluate(weighted,F(lo-1,4096))
    b,y=t.evaluate(weighted,F(hi+1,4096))
    assert a+F('1e-8')<target<b-F('1e-8')
    assert abs(y-x)<1
    return 1+((b-target)*x+(target-a)*y)/(b-a)


def net(i,j,k,l,pi):
    total,miss=counts(i,j,k,l)
    a,b=pi.numerator,pi.denominator
    weighted=tuple(a*(x-y)+(b-a)*y for x,y in zip(total,miss))
    target=i*mu+j*(1+p)+(k+l)*p
    # Scaling the counts by b scales the tilted mass, not the mean.
    return margin(weighted,target)-t.lg(F(b))+i-j*t.lg(2*p)


class Width(TestCase):
    def test_counts(self):
        for i in range(4):
            for j in range(4-i):
                for k in range(4-i-j):
                    for l in range(3):
                        n=3*i+2*j+k+l
                        groups=[7<<(3*m) for m in range(i)]
                        groups+=[3<<(3*i+2*m) for m in range(j)]
                        mask=sum(e&-e for e in groups)+(((1<<k)-1)<<(3*i+2*j))
                        full=[0]*(n+1)
                        miss=[0]*(n+1)
                        for w in range(1<<n):
                            if all(e&w for e in groups):
                                full[w.bit_count()]+=1
                                if not mask&w:
                                    miss[w.bit_count()]+=1
                        self.assertEqual(counts(i,j,k,l),(tuple(full),tuple(miss)))

    def test_exact(self):
        for n,h,pi,gain in [(4,2,F('.77'),F('.008')),
                            (5,1,F('.94'),F('.059'))]:
            for i in range(n+1):
                for j in range(n+1-i):
                    if j>n-h:
                        continue
                    k=n-i-j
                    l=max(0,h-i)
                    self.assertLessEqual(l,k)
                    self.assertGreater(net(i,j,k,l,pi),gain+F('1e-6'),(n,i,j))
                    if k:
                        self.assertGreater(1+t.lg(pi)-i*F('.0951')-j*p,gain+F('1e-6'))

    def test_private(self):
        for n,floor in [(2,190),(3,94),(4,196),(5,29),(6,77)]:
            for i in range(n+1):
                for j in range(min(n-i,4 if n==6 else n)+1):
                    k=n-i-j
                    if n<6 and (i+j==0 or (n==2 and i==1 and j==0)):
                        continue
                    self.assertGreater(net(i,j,k,0,F(1)),F(floor,1000)+F('1e-6'),(n,i,j))
                    if k:
                        self.assertGreater(1-i*F('.0951')-j*p,F(floor,1000)+F('1e-6'))
        self.assertGreater(net(0,0,5,2,F(1)),F('.075'))

    def test_conditional(self):
        for n,h,ref,limit in [(3,0,821,146),(3,1,759,198),(3,2,765,248),
                              (3,3,773,288),(4,0,945,195),(4,1,881,488),
                              (5,0,995,60)]:
            pi=F(ref,1000)
            u=F(limit,1000)
            bad=net(0,0,n,h,pi)
            for i in range(n+1):
                for j in range(min(n-i,n-h)+1):
                    k=n-i-j
                    gains=[]
                    if i+j:
                        gains.append(net(i,j,k,max(0,h-i),pi))
                    if k:
                        gains.append(1+t.lg(pi)-i*F('.0951')-j*p)
                    for gain in gains:
                        self.assertGreater(gain,F('1e-6'))
                        self.assertGreater(u*bad+(1-u)*gain,F('1e-6'),(n,h,i,j))

    def test_three_obstruction(self):
        from test_hidden_triples import w,h
        x=F('.19')
        q=1-x
        zero=q**3
        one=(1-x/(1-zero))**3
        rho=(zero-F(1,2))/(zero-one)
        self.assertTrue(0<rho<1)
        self.assertEqual((1-rho)*zero+rho*one,F(1,2))
        slots=6+3*rho
        target=(1-rho)*6*p+rho*3*mu
        cross=-target*t.lg(x)-(slots-target)*t.lg(q)+3*rho*t.lg(1-zero)
        self.assertLess(cross-((1-rho)*6*h+rho*3*w),F('-.02560'))
