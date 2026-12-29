"""Integer lower bounds on six and seven local observations."""
from functools import lru_cache
from unittest import TestCase
from test_pending import F,lg
from test_compensation import p

scale=10000
unit=10**8


@lru_cache(None)
def gain(j):
    if j>=scale//2:return 0
    y=F(j,scale)
    return int(unit*(1+y*lg(y)+(1-y)*lg(1-y)))


def bound(clauses,extra=False):
    labels=255 if 7 in clauses else 221
    if extra:labels|=256
    limit=512 if extra else 256
    weights={}
    for w in range(limit):
        if w&~labels or not all(w&m for m in clauses):continue
        a=1
        for b in (1,2,4,8,16,32,64,128,256):
            if not b&labels:continue
            x=190983 if b&392 else 190648
            a*=x if b&w else 1000000-x
        weights[w]=a
    root=sum(1<<w for w in weights)
    misses={sum(1<<w for w in weights if not w&t)
            for t in range(1,limit) if not t&~labels}

    @lru_cache(None)
    def mass(v):
        if not v:return 0
        b=v.bit_length()-1
        return weights[b]+mass(v^(1<<b))

    @lru_cache(None)
    def cost(v,d):
        if not d or not v&(v-1):return 0
        m=mass(v)
        def immediate(h):
            small=min(mass(h),m-mass(h))
            return gain(small*scale//m+2)*m
        best=unit*m*(d+1)
        for g,h in sorted((immediate(h),h) for h in {x&v for x in misses}-{0,v}):
            if g>=best:break
            best=min(best,g+cost(h,d-1)+cost(v^h,d-1))
        return best

    result=F(cost(root,7 if extra else 6),mass(root)*unit)*F(99998,100002)
    cost.cache_clear()
    mass.cache_clear()
    return result


class Local(TestCase):
    def test_six(self):
        self.assertTrue(p.between('.190983','.1909832'))
        self.assertGreater(F(999998,1000000)**9,F('.99998'))
        self.assertLess(F(1000002,1000000)**9,F('1.00002'))
        self.assertLess(F(100002,99998)-1,F(1,scale))
        for x in [F('.190648'),F('.190983')]:
            self.assertLess((x+F('.0000002'))/x,F('1.000002'))
            self.assertGreater((1-x-F('.0000002'))/(1-x),F('.999998'))
        self.assertGreater(F('.5332')*(1-F('.4915')),F('.271'))
        self.assertGreater(F('.466')*F('.078')+F('.271')*F('.128'),2*F('.01717816')/F('.519'))
        a=bound((7,9,112,144,34))
        b=bound((5,9,80,144,68))
        print('Six-step floors per million',int(a*10**6),int(b*10**6))
        self.assertGreaterEqual(a,F('.080552'))
        self.assertGreaterEqual(b,F('.130620'))
        self.assertGreater(F('.466')*a+F('.271')*b,2*F('.01717816')/F('.519'))

    def test_seven(self):
        a=bound((7,9,112,144,34),True)
        b=bound((5,9,80,144,68),True)
        print('With one free item per million',int(a*10**6),int(b*10**6))
        self.assertGreaterEqual(a,F('.084826'))
        self.assertGreaterEqual(b,F('.123084'))
        self.assertGreater(F('.466')*F('.084826')+F('.271')*F('.123084'),
                           2*F('.01717816')/F('.519'))
