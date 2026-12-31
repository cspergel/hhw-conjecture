"""Exact margins and mixed history bookkeeping."""
from fractions import Fraction as Q
from unittest import TestCase
from itertools import product

def low_log(x):
    # 2^b <= floor(x^N) < 2^(b+1)
    N=16384
    return Q((x.numerator**N // x.denominator**N).bit_length()-1,N)


def margin(R,paired):
    c=Q(142-33*R,100)
    pinned=Q(9,10000)
    p=c*Q(245,1000) if paired else 0
    a=0 if paired else c*Q(49,100)
    b=c-2*p-a-pinned
    u=1+R-5*p-4*a-3*b-pinned
    left=1-pinned
    value=c-Q(2399,1000)-Q(3005,10000)*R
    for n,m,t in [(p,[1,8,10,5,1],[285,537,158,19,1]),
                  (a,[4,6,4,1],[740,228,30,2] if R==2 else [710,250,38,2]),
                  (b,[3,3,1],[820,170,10] if a and R==2 else [800,185,15])]:
        assert sum(t)==1000
        for i,(x,y) in enumerate(zip(t,m),1):
            count=n*Q(x,1000)
            value+=count*low_log(Q(1000*y,x))
            left-=i*count
    assert 0<left<u
    for z in (left,u-left):
        value+=z*low_log(u/z)
    return value


class PathChecks(TestCase):
    def test_margins(self):
        for R in (2,4):
            for paired in (True,False):
                v=margin(R,paired)
                print('Entropy margin lower bound',R,paired,float(v))
                self.assertGreater(v,Q(2,1000))

    def test_split(self):
        for need1,need2 in product((0,1),repeat=2):
            for w in range(3):
                pairs=[(a,b) for a,b in product(range(2),repeat=2) if a+b==w]
                old=sum(a>=max(need1,need2) for a,b in pairs)
                new=sum(a>=need1 and b>=need2 for a,b in pairs)
                self.assertGreaterEqual(old,new)

    def test_history(self):
        for b,c,m,r in product(range(1,8),range(2,10),range(5),range(8)):
            t=b+c+2*m+r-3
            x=t-(b-1)-c//2-m
            penalty=b-2+1
            self.assertEqual(3-1-(c+1)//2-m-r,-x)
            self.assertEqual(3-t-1-c%2-r,-2*x-penalty)
