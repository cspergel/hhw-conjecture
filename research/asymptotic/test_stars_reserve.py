from fractions import Fraction as Q
from unittest import TestCase

blocks=[[0,1,8,10,5,1],[0,0,5,23,32,21,7,1],[0,0,0,19,69,102,80,36,9,1],[0,1,6,23,32,21,7,1],[0,4,6,4,1],[0,1,11,19,15,6,1]]
sizes=[2,3,4,3,1,2]
def log(x):
    n=0
    while x>=2:
        x/=2
        n+=1
    assert x>=1
    for j in range(16):
        x=Q(int(x*x*2**40),2**40)
        n*=2
        if x>=2:
            x/=2
            n+=1
    return Q(n,65536)

def margin(R,i,B,T,Z):
    c=Q(138-32*R,100)
    m=blocks[i]
    b=c*B
    t=c*T
    a=(c-b-t)/sizes[i]
    u=1+R-3*b-t-a*(len(m)-1)
    left=1-t
    v=c-Q(2399,1000)-Q(3005,10000)*R
    z=Q(Z,1000)
    for n,p in [(a,m),(b,[0,3,3,1])]:
        H=sum(x*z**j for j,x in enumerate(p))
        for j,x in enumerate(p):
            if x and n:
                q=x*z**j/H
                v+=n*q*log(x/q)
                left-=n*q*j
    if not 0<left<u:return -1
    return v+sum(y*log(u/y) for y in (left,u-left))

from itertools import combinations
from test_path_cost import low_log

trials=[(285,244,275),(285,243,274),(275,237,265),
        (346,282,333),(239,215,229),(288,245,277)]

class TestStars(TestCase):
    def test_blocks(self):
        for m,pattern in zip(blocks,["abc ade","abc ade bfg",
                    "abc ade bfg chi","abc ade afg","abcd","abc adef"]):
            rows=list(map(set,pattern.split()))
            labels=set.union(*rows)
            self.assertEqual(m,[sum(all(row.intersection(c) for row in rows)
                for c in combinations(labels,j)) for j in range(len(labels)+1)])

    def test_corners(self):
        values=[]
        for R in (2,4):
            for i,z in enumerate(trials):
                for j,(b,s) in enumerate([(0,0),(Q(1,2),0),(0,Q(3,50))]):
                    values.append(margin(R,i,b,s,z[j] if R==2 else 234))
        print("Minimum over 36 corners",float(min(values)))
        self.assertGreater(min(values),Q(1,1000))

    def test_reserve(self):
        for R,counts in [(2,[728,245,27]),(4,[781,202,17])]:
            t=Q(1200-275*R,1000)
            u=1+R-3*t-Q(43,100)
            left=Q(1)
            v=t+Q(43,200)-Q(2399,1000)-Q(3005,10000)*R
            for j,(a,x) in enumerate(zip(counts,[3,3,1]),1):
                p=Q(a,1000)
                v+=t*p*low_log(x/p)
                left-=t*p*j
            self.assertTrue(0<left<u)
            v+=sum(y*low_log(u/y) for y in (left,u-left))
            print("Reserve",R,float(v))
            self.assertGreater(v,Q(2,1000))

    def test_contact_rates(self):
        for r,minimum in [(62,144),(65,668),(74,2232)]:
            a=Q(26,100)
            b=Q(200-r,100)
            v=Q(2*r-226,100)+sum(x*log((a+b)/x) for x in (a,b))
            self.assertGreater(v,Q(minimum,10000))

    def test_contact_small(self):
        from functools import lru_cache
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def solve(words,rows):
                if len(words)<=1:
                    return 0
                best=n-1
                floor=(len(words)-1).bit_length()
                seen=set()
                for mask in masks:
                    if best==floor: break
                    miss=tuple(x for x in words if not x&mask)
                    if not miss or len(miss)==len(words):
                        continue
                    rest=tuple(y for y in rows if not y&mask)
                    charge=sum(bool(y&mask and mask&~y) for y in rows)
                    width=max(len(miss),len(words)-len(miss))
                    if 1+charge+(width-1).bit_length()>=best:
                        continue
                    key=(miss,rest,charge)
                    if key in seen:
                        continue
                    seen.add(key)
                    hit=tuple(x for x in words if x&mask)
                    best=min(best,1+charge+max(solve(hit,rest),solve(miss,rest)))
                return best
            for b in range(1,n//3+1):
                rows=tuple(7<<(3*j) for j in range(b))
                for d in range(b,n-b+1):
                    words=tuple(x for x in masks if x.bit_count()==d and
                                all(x&y for y in rows))
                    shadow=tuple(x for x in range(1<<(n-2*b))
                                 if x.bit_count()==d-b)
                    self.assertGreaterEqual(solve(words,rows),
                                            2*b+solve(shadow,())-1)
