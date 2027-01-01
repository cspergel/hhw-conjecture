"""Exact checks for EARLY_PRICES.md."""
from fractions import Fraction as Q
from math import comb
from random import Random
from unittest import TestCase
from test_layer_replay import subsets, tree

def coefficients(n,t):
    ans=[comb(n-3*t,j) for j in range(n-3*t+1)]
    for _ in range(t):
        cur=[0]*(len(ans)+3)
        for i,x in enumerate(ans):
            for j in range(1,4):
                cur[i+j]+=comb(3,j)*x
        ans=cur
    return ans

class Early(TestCase):
    def test_constants(self):
        r=Q(1496,1000)
        self.assertGreater(r**5-5*r,Q(13,1000))
        self.assertGreater(2*(r-1)/(r+1)*r**5,Q(29,10))
        for w,c in zip((2,3,4),(755,1141,976)):
            self.assertLess(w*r-r**w,Q(c,1000))
        h=Q(49,100)
        self.assertLess(1/(1+h+h*h/3),Q(65,100))
        self.assertGreater(Q(496,1000)-Q(35,100)*Q(4,650),h)
        q=Q(665,1000)
        self.assertLess((1+q)/(1+q+q*q),Q(791,1000))
        for w in range(1,5):
            self.assertLess(Q(791,1000)*w/r**(w-1),Q(107,100))
        self.assertGreaterEqual(Q(28,100),Q(4,10)*Q(65,100))

    def test_prefix(self):
        # D,E,net rows erased,cost,number of mixed hits
        for d,e,h,c,m in [(0,0,-1,1,0),(1,1,1,2,0),(1,0,1,2,0),
                          (1,0,1,1,1),(2,0,2,1,1),(1,2,0,3,0)]:
            y=c+h-d-e
            self.assertGreaterEqual(y,m)
            self.assertGreaterEqual(y,(2*d-e)*Q(1,4))

    def test_modes(self):
        for n in range(4,49):
            for t in range(n//3+1):
                a=coefficients(n,t)
                for k in range(t+1,n):
                    g=n-k
                    z=Q(a[k-1],a[k])
                    self.assertGreaterEqual(z*(g+1),k-t)
                    self.assertLessEqual(z*(g+1),k)
                    self.assertTrue(all(a[i]*z**(i-k)<=a[k] for i in range(n+1)))
                    if k-t>=Q(49,100)*g:
                        self.assertGreaterEqual(z*(g+1),k-Q(65,100)*t)

    def test_conditional_paths(self):
        rng=Random(723)
        for n,t,k in [(8,1,4),(9,2,5),(11,1,5),(12,2,6)]:
            mask=(1<<n)-1
            rows={7<<(3*i) for i in range(t)}
            ok=[x for x in subsets(mask) if all(x&r for r in rows)]
            words=[x for x in ok if x.bit_count()==k]
            nodes={}
            tree(words,mask,rng,nodes)
            a=coefficients(n,t)
            z=Q(a[k-1],a[k])
            R=1+z
            prob=sum(c*z**i for i,c in enumerate(a))
            step=Q(1,27)
            expectation=exact=0
            for x in ok:
                fresh=rows.copy()
                history=()
                cover=0
                val=Q(1)
                while history in nodes:
                    pool=nodes[history]&~cover
                    hit=bool(pool&x)
                    w=pool.bit_count()
                    first={r for r in fresh if pool&r}
                    fresh-=first
                    if first and w<=4:
                        q=1/R
                        bound=(1+q)/(1+q+q*q)*w/R**(w-1)
                        val/=1+step*bound
                        if not hit:
                            val*=1+step*R*w
                    else:
                        val/=1+step
                        if not hit:
                            val*=1+step*R**w
                    history+=(hit,)
                    if not hit:
                        cover|=pool
                expectation+=val*z**x.bit_count()
                if x.bit_count()==k:
                    exact+=val*z**k*R**(n-k-cover.bit_count())
            self.assertLessEqual(expectation,prob)
            self.assertLessEqual(exact,expectation)
