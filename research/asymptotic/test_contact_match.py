"""Rational margins and small matching checks."""
from fractions import Fraction as Q
from unittest import TestCase
from test_stars_reserve import blocks, sizes, log


def rate(R,p,w,z):
    c=Q(138-32*R,100)
    m=c/w
    free=1+R-m*(len(p)-1)
    v=c-Q(2399,1000)-Q(3005,10000)*R
    odds=Q(z,1000)
    total=sum(a*odds**i for i,a in enumerate(p))
    left=1
    for i,a in enumerate(p):
        if a:
            q=a*odds**i/total
            left-=i*m*q
            v+=m*q*log(a/q)
    assert 0<left<free
    return (v+sum(x*log(free/x) for x in (left,free-left)))/c


class ContactMatch(TestCase):
    def test_rates(self):
        for R,z in [(2,[285,284,275,346,239,206,210,193]),
                    (4,[235,235,234,240,232,231,210,230])]:
            types=blocks[:5]+[[0,4,4,0],[0,1],[0,3,3,1]]
            rates=[rate(R,p,w,a) for p,w,a in
                   zip(types,sizes[:5]+[1,1,1],z)]
            print(R,[round(float(r),6) for r in rates])
            if R==4:
                self.assertGreater(rates[-1],Q(13,1000))
            for r,floor in zip(rates,[87]*5+[301,-1483,-98]):
                self.assertGreater(r,Q(floor,1000))

    def test_contact_small(self):
        # Exhaustive over splitting tests only. Each bitset in choices
        # is a subset of triples matchable to hits already observed.
        from functools import lru_cache
        for n in range(3,7):
            masks=range(1,1<<n)
            @lru_cache(None)
            def solve(words,active,choices):
                score=max(m.bit_count()//3 for m in choices)
                if len(words)<=1:
                    return score
                best=n-1+score
                for test in masks:
                    miss=tuple(x for x in words if not x&test)
                    if not miss or len(miss)==len(words):
                        continue
                    width=max(len(miss),len(words)-len(miss))
                    if 1+score+(width-1).bit_length()>=best:
                        continue
                    after=set(choices)
                    for r in active:
                        if (r&test).bit_count()==1 and test&~r:
                            after.update(m|r for m in choices if not m&r)
                    alive=tuple(r for r in active if not r&test or test&~r)
                    rest=tuple(r for r in active if not r&test)
                    hit=tuple(x for x in words if x&test)
                    best=min(best,1+max(solve(hit,alive,tuple(sorted(after))),
                                        solve(miss,rest,choices)))
                return best
            for b in range(1,n//3+1):
                rows=tuple(7<<(3*j) for j in range(b))
                for d in range(b,n-b+1):
                    words=tuple(x for x in masks if x.bit_count()==d and
                                all(x&y for y in rows))
                    shadow=tuple(x for x in range(1<<(n-2*b))
                                 if x.bit_count()==d-b)
                    self.assertGreaterEqual(solve(words,rows,(0,)),
                                            2*b+solve(shadow,(),(0,))-1)

    def test_clocks(self):
        A,B=Q(2399,1000),Q(3005,10000)
        self.assertEqual(A+2*B,3)
        self.assertLess(A+B,3)
        self.assertEqual(A-2,Q(399,1000))
        self.assertGreater(log(Q(3125,256)),Q(3609,1000))
        for singles in range(12):
            for pairs in range(12):
                d=singles//3+pairs//2
                g=singles-singles//3+2*((pairs+1)//2)
                cost=singles+pairs+pairs//2
                self.assertTrue(-4<=2*d-g<=0)
                self.assertGreaterEqual(cost,A*d+B*g)
