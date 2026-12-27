"""Interval DP for LIVE_PADDING. Only integer arithmetic in the certification."""
from functools import cache
from unittest import TestCase
from itertools import product

edges=[(1<<a)|(1<<b) for a,b in product(range(2),range(2,5))]
bits=[1<<i for i in range(6)]
scale=10**6
z=509540
# hist[m][d] counts assignments with d defectives meeting the edge mask m.
def polynomial(m):
    return [sum(g.bit_count()==d and all(g&e for i,e in enumerate(edges) if m>>i&1)
                for g in range(32)) for d in range(6)]
hist=list(map(polynomial,range(64)))

def masses(k):
    w=[k**d*(10000-k)**(5-d) for d in range(6)]
    return [sum(a*b for a,b in zip(row,w)) for row in hist]

def bounds(j):
    # p in [j,j+1]/10000. Each summand with d>=1 is increasing here.
    left,right=masses(j),masses(j+1)
    # Even the unconstrained event is constant.
    assert all(a<=b for a,b in zip(left,right))
    return {(m,i):(scale*left[m|i]//right[m],
                    min(scale,(scale*right[m|i]+left[m]-1)//left[m]))
            for m in range(64) for i in bits if not i&m}

def solve(j,cap=1):
    ranges=bounds(j)
    @cache
    def best(seen,live):
        if seen==63:return 0
        result=10**16
        for i in bits:
            if i&seen:continue
            low=scale
            high=0
            subset=live
            while True:
                l,h=ranges[seen^subset,i]
                low,high=min(low,l),max(high,h)
                if not subset:break
                subset=(subset-1)&live
            for pad in (0,i):
                lo=low+(scale-low)*j//10000 if pad else low
                hi=scale if pad else high
                loss=max(0,lo-z,z-hi)**2
                # Any formerly padded edges may clear before the next test.
                keep=live|pad
                while True:
                    if keep.bit_count()<=cap:
                        result=min(result,loss+best(seen|i,keep))
                    if not keep:break
                    keep=(keep-1)&(live|pad)
        return result
    # Empty start, or two incoming edges sharing either endpoint type.
    return tuple(best(m,0) for m in (0,3,9))

def shared(j):
    # One common extra position on all unresolved earlier sources.
    L,H=masses(j),masses(j+1)
    @cache
    def best(s,b):
        if s==63:return 0
        answer=10**16
        d=s^b
        denlo=j*L[d]+(9999-j)*L[s]
        denhi=(j+1)*H[d]+(10000-j)*H[s]
        for i in bits:
            if i&s:continue
            lo=min(scale*L[d|i]//H[d],
                   scale*(j*L[d|i]+(9999-j)*L[s|i])//denhi)
            hi=max((scale*H[d|i]+L[d]-1)//L[d],
                   (scale*((j+1)*H[d|i]+(10000-j)*H[s|i])+denlo-1)//denlo)
            joint=scale*(j*L[d]+(9999-j)*L[s|i])//denhi
            fresh=lo+(scale-lo)*j//10000
            for low,high,k in ((lo,hi,b),(joint,scale,b|i),
                               (fresh,scale,i),(fresh,scale,b)):
                loss=max(0,low-z,z-high)**2
                answer=min(answer,loss+min(best(s|i,k),best(s|i,0)))
        return answer
    return tuple(best(m,0) for m in (0,3,9))

class Live(TestCase):
    def test_price(self):
        from fractions import Fraction as Q
        p=Q('.1842')
        s=Q('.49046')
        R=(1-s)/s
        r=Q('1.0322')
        self.assertLess(((1+p-p**3)/R**4)**125*s**2,1)
        self.assertLess((Q('1.185')*R**2/r**8*(R/r)**2)**40*s,1)
        cost=6*Q('2.471')+Q('.8')*2*Q('2.429')-5-(1-Q('.8')*Q('.286'))*(2/p-2)
        self.assertLess(cost,Q(7))
        self.assertLess(Q('.016')+7*Q('.0012'),Q('.025'))
        self.assertEqual(Q(100,103)-340*Q('.0012'),Q(7247,12875))

    def test_shared(self):
        for lo,hi,budget,num,den in ((1640,1840,18,100,103),(1840,1842,25,7247,12875)):
            worst=list(map(min,zip(*(shared(j) for j in range(lo,hi)))))
            print('shared padding',lo,hi,worst)
            for x in worst:
                self.assertGreater(14*num*x*1000,5*den*scale**2*budget)

    def test_bounds(self):
        for lo,hi,budget,num,den in ((1640,1840,18,100,103),(1840,1842,50,7247,12875)):
            # 100/103 - .408 = 7247/12875
            rows=[solve(j) for j in range(lo,hi)]
            worst=list(map(min,zip(*rows)))
            print('live padding',lo,hi,worst)
            for x in worst:
                self.assertGreater(14*num*x*1000,5*den*scale**2*budget)

    def test_limitation(self):
        self.assertEqual(min(solve(1840,2)),0)

