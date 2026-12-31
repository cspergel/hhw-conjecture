"""Two partner recurrence. All threshold comparisons are rational."""
from fractions import Fraction as Q
from functools import lru_cache
from math import comb
from unittest import TestCase
from test_stars_reserve import log
from test_path_cost import low_log


def entropy(a,b):
    return a*log((a+b)/a)+b*log((a+b)/b)


# Upper approximation to 2^(-689/2500).
def upper():
    u,v=0,10**6
    while v-u>1:
        m=(u+v)//2
        if m**2500*2**689>=10**15000:
            v=m
        else:
            u=m
    return Q(v,10**6)


factor=upper()


@lru_cache(None)
def mass(n,s):
    if s<0 or s>n:
        return Q(0)
    if n==0:
        return Q(1)
    a,b,c=(mass(n-1,s-j) for j in range(3))
    return min(a+b,factor*(a+2*b+c))


class Partners(TestCase):
    def test_thresholds(self):
        p=Q(1,4)
        upper_h=sum(x*(low_log(1/x)+Q(1,16384)) for x in (p,1-p))
        self.assertGreater(2*entropy(p/2,1-p/2)-upper_h,Q(689,2500))
        for R in (2,4):
            b=Q(1160-265*R,1000)
            d=1-b-p*b
            g=R-2*b+p*b
            v=3*b+b*entropy(p,1-p)+entropy(d,g)-Q(2399,1000)-Q(3005,10000)*R
            print("Matching lower rate",R,float(v/b*Q(2500,1811)))
            self.assertGreater(v/b,Q(401,1000)*Q(1811,2500))

    def test_product(self):
        paths=set()
        for x in range(3):
            for y in range(5):
                hit=x==0 or y==0
                if not hit:
                    path=(hit,x==1,y<=2,y%2)
                elif 1<=y<=3:
                    path=(hit,True,y==1,y==2)
                else:
                    path=(hit,False,x==0,y==4 if x==0 else x==1)
                paths.add(path)
        self.assertEqual(len(paths),15)
        self.assertGreater(low_log(Q(5,4)),Q(321,1000))

    def test_envelope(self):
        for b in range(1,33):
            for r in range(b+1):
                self.assertTrue(0<mass(b,r)<=comb(b,r))
                self.assertLessEqual(mass(b,r),factor**b*comb(2*b,r))

    def test_contact_small(self):
        # Exhaustive over splitting tests only. Each bitset in choices
        # is a subset of triples matchable to hits already observed.
        from functools import lru_cache
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def solve(words,active,choices):
                score=1811*max(m.bit_count()//3 for m in choices)
                if len(words)<=1:
                    return score
                best=2500*(n-1)+score
                for test in masks:
                    miss=tuple(x for x in words if not x&test)
                    if not miss or len(miss)==len(words):
                        continue
                    width=max(len(miss),len(words)-len(miss))
                    if score+2500*(1+(width-1).bit_length())>=best:
                        continue
                    after=set(choices)
                    for r in active:
                        if (r&test).bit_count()==1 and test&~r:
                            after.update(m|r for m in choices if not m&r)
                    alive=tuple(r for r in active if not r&test or test&~r)
                    rest=tuple(r for r in active if not r&test)
                    hit=tuple(x for x in words if x&test)
                    best=min(best,2500+max(solve(hit,alive,tuple(sorted(after))),
                                        solve(miss,rest,choices)))
                return best
            for b in range(1,n//3+1):
                rows=tuple(7<<(3*j) for j in range(b))
                for d in range(b,n-b+1):
                    words=tuple(x for x in masks if x.bit_count()==d and
                                all(x&y for y in rows))
                    outside=n-3*b
                    total=sum(comb(outside,j)*mass(b,d-b-j)
                              for j in range(outside+1))
                    cost=solve(words,rows,(0,))
                    self.assertGreaterEqual(2**cost,(2**(2*b-1)*total)**2500)

    def test_rotations(self):
        for n in range(1,11):
            good=[0]*(n+1)
            for x in range(1<<n):
                if all(((x & ((1<<j)-1)).bit_count()*2500>=689*j)
                       for j in range(1,n+1)):
                    good[x.bit_count()]+=1
            for r in range(n+1):
                if 2500*r>=689*n:
                    self.assertGreaterEqual(n*good[r],comb(n,r))
