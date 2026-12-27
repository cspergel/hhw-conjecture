"""Independent finite minimax checks of lower carry with adaptive stopping."""
from functools import cache
from itertools import combinations
from fractions import Fraction as Q
from unittest import TestCase

def terminal(n,old,S):
    # Reconstruct minimal positive clauses from the unrestricted family.
    full=(1<<n)-1
    avail=0
    forced=full
    for x in S:
        avail|=x
        forced&=x
    g=n-avail.bit_count()
    free=avail^forced
    bad=set()
    for p in range(1,full+1):
        if p&~free or avail^p in S:continue
        if all(((avail^p)|i) in S for i in bits(p)):bad.add(p)
    def classify(r):
        edges=[p for p in bad if not p&r]
        if any(p.bit_count()!=2 for p in edges):return
        s=P=c=0
        while edges:
            center=max(bits(full),key=lambda j:sum(bool(e&j) for e in edges))
            star=frozenset(e for e in edges if e&center)
            edges=[e for e in edges if not e&center]
            if any(e&f for e in edges for f in star):return
            if len(star)==1:P+=1
            else:
                s+=1
                c+=star in old
        D=forced.bit_count()+r.bit_count()+s+P-len(old)
        return D,g,P,len(old)-c,r.bit_count()
    for r in sorted(range(full+1),key=int.bit_count):
        z=classify(r)
        if z is not None:return z

def bits(x):
    while x:
        yield x&-x
        x&=x-1

def minimax(n,count,weights,permanent=None):
    old=[frozenset((3<<(3*i),5<<(3*i))) for i in range(count)]
    start=frozenset(x for x in range(1<<n) if all(x&e for pair in old for e in pair))
    @cache
    def score(S):
        d,g,p,lost,r=terminal(n,old,S)
        if permanent is None:
            worst=[(p+3*r)*300-(300+2*u)*d-(300-u)*g-price*lost for u,price in weights]
        else:
            theta,loss=permanent
            worst=[(p+3*r)*300-(300+2*u)*d-(300-u)*g
                   -theta*(300-u)*lost+loss*300*(d+lost) for u,_ in weights]
        seen=set()
        for pool in range(1,1<<n):
            hit=frozenset(x for x in S if x&pool)
            if not hit or hit==S or hit in seen:continue
            seen.add(hit)
            miss=S-hit
            worst=[min(w,300+max(a,b)) for w,a,b in zip(worst,score(hit),score(miss))]
        return worst
    out=score(start)
    return out,score.cache_info().currsize

class LowerCarry(TestCase):
    def test_stopping(self):
        weights=[(u,300-2*u if u<=100 else
                  min(u,((300-u)*643+999)//1000) if u<=150
                  else ((300-u)*643+999)//1000)
                 for u in (0,40,75,90,99,100,101,110,120,149,150,151,170,190,207,210)]
        total=0
        for n,c in ((3,1),(4,1),(5,1),(6,2)):
            vals,num=minimax(n,c,weights)
            total+=num
            self.assertTrue(all(x==0 for x in vals),(n,c,vals))
        print("adaptive fork states",total)

    def test_loss(self):
        # Bound log2(8/7) by 96323/500000 using integer powers.
        t=Q(96323,150000)
        self.assertTrue(8**500000 < 7**500000 * 2**96323)
        self.assertGreater(1-(2*t-1)/9,Q('.96841'))
        for u in [Q(1,3),Q(1,2),Q('.70')]:
            b=1-u
            self.assertGreaterEqual(b,min(u,t*b))
        self.assertGreater(2*Q('.642')/3,Q(1,3))
        for u in [Q('.5'),Q('.70')]:
            b=1-u
            rho=u-Q('.5')
            self.assertGreaterEqual(2*b-2*rho,t*b)
            self.assertGreaterEqual(2*b-3*rho,max(0,t*b-rho))
            self.assertGreaterEqual(1-2*rho,t*b)

    def test_endpoints(self):
        self.assertLessEqual(84+Q('.65')*500,410)
        self.assertLessEqual(2000000+410**2/2,2100000)
        self.assertLess((152+Q('.65')*31)/(2-Q('.65')/2),104)
        self.assertLess(Q('.70')/(2-Q('.65')/2),Q('.42'))
        self.assertLess((2+Q('.65')/2)*104,250)
        self.assertLess((2+Q('.65')/2)*Q('.42')+Q('.245'),2)
