"""Integer certificates for EXTERIOR_BIAS. Uses only Python's standard library."""
from functools import cache
from fractions import Fraction as Q
from unittest import TestCase
from test_live_padding import bits,masses

def solve(a,b):
    # Probability of coverage given earlier exterior outcomes, in [a,3350]/10000.
    # Probability scale 100000. Only lower bounds are needed.
    L,H=masses(a),masses(b)
    @cache
    def best(seen,live):
        if seen==63:return 0
        opt=10**14
        for i in bits:
            if seen&i:continue
            def certify(t):
                def rec(m,left):
                    if not left:return 100000*L[m|i]-t*H[m]
                    k=left&-left
                    keep=rec(m,left^k)
                    drop=rec(m^k,left^k)
                    return 10000*keep+(drop-keep)*(a if drop>=keep else 3350)
                return rec(seen,live)>=0
            low,high=0,100001
            while low+1<high:
                mid=(low+high)//2
                if certify(mid):low=mid
                else:high=mid
            for pad in (0,i):
                h=low+(100000-low)*a//10000 if pad else low
                loss=max(0,h-50954)**2
                nxt=live|pad
                while True:
                    opt=min(opt,loss+best(seen|i,nxt))
                    if not nxt:break
                    nxt=(nxt-1)&(live|pad)
        return opt
    result=tuple(best(i,0) for i in (0,3,9))
    best.cache_clear()
    return result

class Exterior(TestCase):
    def test_balanced_sources(self):
        # For each polynomial ratio bracket all p on [.184,.1842].
        # Joint masses are increasing since they condition only on positive
        # requirements after substituting the earlier misses.
        s=Q('.49046')
        R=(1-s)/s
        p=Q('.1841')
        f=p+(1-p)*p**2
        self.assertLess(s**1829,(f/R**2)**800)
        self.assertLess((f/R**2)**7,s**16)
        def row(k,second):
            p=Q(k,10000)
            q=1-p
            M=masses(k)
            s,a,b,c=(7,8,16,32) if second else (0,1,2,4)
            def pair(x,t):
                return x*M[s|t]+(1-x)*M[s|a|t]
            def two(x,y,t):
                return y*pair(x,t)+(1-y)*pair(x,t|b)
            x=Q(3,4)
            h1=Q(M[s|a],M[s])
            h2=pair(x,b)/pair(x,0)
            t=Q('.50954')
            h3=two(x,(t-h2)/(1-h2),c)/two(x,(t-h2)/(1-h2),0)
            checks=[p+(1-p)*h1,t+(1-t)*h1,p+(1-p)*h2,h3,h2]
            def weight(seq):
                v=q
                for n in seq:v*=1-q**n
                return p+v
            def joint(i,j,stage):
                X,Y=weight(i),weight(j)
                if stage==1:return (p*M[s]+(X-p)*M[s|a],X*M[s])
                f=lambda d:two(p/X,p/Y,d)*X*Y
                if stage==2:return (f(0),pair(p/X,0)*X*Y)
                return (f(c),f(0))
            i,j,l,u=((6,),(6,1,1),(7,),(7,6)) if second else ((5,),(5,1,2),(6,),(6,))
            return checks,[joint(i,(),1),joint(j,l,2),joint(j,u,3)]
        for second in (False,True):
            for k in range(1840,1842):
                for t in (k,k+1):
                    vals,_=row(t,second)
                    self.assertLess(vals[0],Q('.49'))
                    self.assertGreater(vals[1],Q('.6'))
                    self.assertLess(vals[2],Q('.501'))
                    self.assertGreater(vals[3],Q('.53'))
                    self.assertLess(vals[4],Q('.39'))
                left,right=row(k,second)[1],row(k+1,second)[1]
                for (l,d),(h,e) in zip(left,right):
                    self.assertTrue(Q('.50')<l/e<=h/d<Q('.52'))

    def test_intervals(self):
        for a,b,step,price in [(1640,1740,10,8),(1740,1840,10,18),(1840,1842,2,25)]:
            rows=[solve(k,k+step) for k in range(a,b,step)]
            minima=list(map(min,zip(*rows)))
            print('exterior histories',a,b,minima)
            rate=Q(100,103)-(Q('.0012')*310 if a==1840 else 0)
            self.assertGreater(rate*Q('2.8')*min(minima)/10**10,Q(price,1000))

    def test_constants(self):
        p=Q('.1842')
        self.assertLess(p/(1-(1-p)**4),Q('.335'))
        self.assertLess(1-(1-p)**2,Q('.335'))
        self.assertLess(2*Q('.836')**4,1)
        s=Q('.49046')
        z=1-s
        R=z/s
        p=Q('.174')
        self.assertLess(((1+p-p**3)/R**4)**125*s,1)
        A=Q('2.465')
        self.assertLess(2-A*z+A*A/3472,Q('.746'))
        self.assertLess(3-A*z-24*(z-Q('.4571'))+(A+24)**2/3472,Q('.746'))
        for k in range(4,8):
            h=1-Q('.816')**k
            self.assertLess((k if k<7 else 4+24*Q('.816'))-A*h-868*(h-z)**2,Q('.746'))

