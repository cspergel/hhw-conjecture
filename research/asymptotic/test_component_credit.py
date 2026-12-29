"""Exact corner and query checks for COMPONENT_CREDIT.md."""
from itertools import product,combinations_with_replacement
from unittest import TestCase
from test_pending import arm,path,dim,same,sum_or,TRI,F
from test_padding_odds import log,ln

BOW=(7,9,10)
FULL=(7,9,18,36)
marks={arm(0):27,path(3):27,path(5):13,path(7):5,arm(2):5,BOW:27,FULL:18}
values={path(1):55,TRI:360,**marks}
loss=F('.01717816')


def pieces(s,k):
    old={a&~k for a in s}
    assert 0 not in old
    rest={a for a in old if a.bit_count()>=2 and not any(b!=a and b&a==b for b in old)}
    while rest:
        part={rest.pop()}
        while True:
            v=next((x for x in rest if x&sum_or(part)),None)
            if v is None:break
            part.add(v)
            rest.remove(v)
        yield tuple(part)


def residual(s,k):
    total=0
    for t in pieces(s,k):
        choices=[v for g,v in values.items() if same(g,t)]
        assert len(choices)<=1
        total+=sum(choices)
    return F(total,1000)


def bounds(s):
    n=dim(s)
    ans=[F(0)]*(1<<n)
    feasible=[w for w in range(1<<n) if all(w&a for a in s)]
    for params in product((184,222),repeat=n):
        weights=[1]
        for x in params:
            weights=[u*(1000-x) for u in weights]+[u*x for u in weights]
        a=[0]*(1<<n)
        for w in feasible:a[w]=weights[w]
        for i in range(n):
            b=1<<i
            for k in range(1<<n):
                if k&b:a[k]+=a[k^b]
        for k,w in enumerate(reversed(a)):
            if w*ans[k].denominator>ans[k].numerator*a[-1]:
                ans[k]=F(w,a[-1])
    return ans


def minimum(u,v):
    # Conservative quadratics clipped from above.
    g=F('2.88')
    w=F('.98')
    y=max(0,min(u,F('.5')-v/(2*g)))
    t=max(0,min(u,F('.79944')-F('.58')*v/(2*w)))
    old=min(g*F('.04'),g*(F('.5')-y)**2+v*y)
    new=min(w*F('.13'),w*(F('.79944')-t)**2+F('.58')*v*t)-loss
    return min(old,new)


def rows():
    for s,w in marks.items():
        for k,u in enumerate(bounds(s)):
            if not k:continue
            assert bool(u)==(not any(a&k==a for a in s))
            if u:yield s,k,u,residual(s,k),F(w,1000)


class Components(TestCase):
    def test_masks(self):
        cases=list(rows())
        reduced=set()
        for s,k,u,v,w in cases:
            self.assertLess(u,F('.691'))
            self.assertGreater(minimum(u,v),w,(s,k,u,v,w))
            reduced.add((u,v,w))
        for (u,v,w),(a,b,c) in combinations_with_replacement(reduced,2):
            self.assertGreater(minimum(u*a,v+b),w+c)
        print('Assigned masks',len(cases),'summary rows',len(reduced))

    def test_many(self):
        self.assertGreater(2/ln(F(2))[1],F('2.88'))
        self.assertGreater(2*F('.27')**2-11*F('.041')**2,F('.13')*F('.98')*ln(F(2))[1])
        for k in (3,4):
            self.assertGreater(minimum(F('.691')**k,0),k*F('.027'))
        u=F('.691')**5
        self.assertLess(u,F('.16'))
        self.assertGreater(1-u+u*log(F('.16'))+(1-u)*log(F('.84')),5*F('.027'))

    def test_triangle(self):
        cost=loss/F('.38')
        self.assertGreater(2-log(3)-F(1,10**9)-cost,F('.36'))
        self.assertGreater(2+log(F(1,3))-cost,F('.36'))
        words=[w for w in range(8) if all(w&a for a in TRI)]
        self.assertEqual(sorted(w.bit_count() for w in words),[2,2,2,3])

    def test_terminal(self):
        for s in marks:
            # Two distinct satisfying words suffice for a uniform bound.
            self.assertGreater(sum(all(w&a for a in s) for w in range(1<<dim(s))),1)
