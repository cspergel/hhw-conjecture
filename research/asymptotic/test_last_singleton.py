"""Finite checks for LAST_SINGLETON.md. No external packages."""
from itertools import permutations
from fractions import Fraction as F
from unittest import TestCase
from test_marked_return import I,W,mu,h

# l, r, gain floor, unpaid ceiling
rows=[
    ('.1','.553394','.00352','.13751'),
    ('.2','.582365','.02764','.26304'),
    ('.3','.614522','.05391','.37852'),
    ('.5','.690741','.11419','.58497'),
    ('.7','.788397','.18769','.76554'),
    ('.9','.917959','.27943','.92600'),
]


def weights(l,r,e):
    # 1=x, 2=b, 4=c. Miss codes 8,9 denote pair weight 1,2.
    a={u:r*(1+l if u==1 else 1 if u&1 else 1-l)
       for u in range(1,8) if e or u&1}
    if not e:
        a.update({8:2*(1-r),9:2*(1-r)})
    return a


def wt(u):
    return u.bit_count() if u<8 else u-7


def law(a,z):
    q={u:y*z**wt(u) for u,y in a.items()}
    total=sum(q.values())
    mean=sum(wt(u)*v for u,v in q.items())/total
    return total,mean,{u:v/total for u,v in q.items()}


def bounds(a):
    d=10**6
    lo,hi=0,d
    while hi-lo>1:
        m=(lo+hi)//2
        if law(a,F(m,d))[1]<mu.a:
            lo=m
        else:
            hi=m
    for k in (lo-1,hi+1):
        z=F(k,d)
        total,m,w=law(a,z)
        assert m<mu.a if k<lo else m>mu.b
        ans=1+I(total).log()-m*I(z).log()-W
        yield w,ans


class Tickets(TestCase):
    def test_gain(self):
        assert __debug__
        for row in rows:
            l,r,g,c=map(F,row)
            self.assertLess(I(1+l).log().b,c)
            for e in (0,1):
                for w,ans in bounds(weights(l,r,e)):
                    self.assertGreater(ans.a,g)
                    # Recompute directly from the entropy of the actions.
                    hit=sum(v for u,v in w.items() if u<8)
                    score=1-W+hit*I(r).log()+(1-hit)*I(1-r).log()
                    for u,v in w.items():
                        score-=v*I(v).log()
                        if u>=8:
                            score+=v
                        elif u==1:
                            score+=v*I(1+l).log()
                        elif not u&1:
                            score+=v*I(1-l).log()
                    self.assertTrue(score.a<=ans.b and ans.a<=score.b)
                    if not e:
                        self.assertTrue(F('.1')<w[9]/(1-hit)<F('.3'))
            print('l',l,'gain',g,'ceiling',c)

    def test_exposures(self):
        for e in (0,1):
            for order in permutations((1,2,4)):
                for length in range(4):
                    seen=sum(order[:length])
                    valid=[u for u in range(1,8) if e or u&1]
                    for v in valid:
                        left=[u for u in valid if (u^v)&seen==0]
                        sizes={wt(u) for u in left}
                        self.assertEqual(sizes,set(range(min(sizes),max(sizes)+1)))
                        if not seen&1 and 1 in left and len(sizes)==1:
                            self.assertEqual(seen,6)
                            self.assertEqual(left,[1])
                        if len(sizes)==1:
                            self.assertEqual(len(left),1)

    def test_payment(self):
        for row in rows:
            l=F(row[0])
            a=2*l/(1+l)
            for x in (0,1):
                b=a*x
                # Depth less divergence to reference l.
                val=I(b)-(1-b)*I((1-b)/(1-l)).log()
                if b:
                    val-=b*I(b/l).log()
                expected=I(1+l if x else 1-l).log()
                self.assertTrue(val.a<=expected.b and expected.a<=val.b)

    def test_endpoint(self):
        v=I('.028')
        b=(mu-1)/2-v
        a=1-2*b-v
        self.assertGreater(b.a,0)
        val=1-W+a-a*a.log()-2*b*b.log()-v*v.log()
        self.assertGreater(val.a,F('.33450'))
        self.assertGreater((2+h(mu-1)-W).a,F('.28'))

    def test_frequency_example(self):
        l,r=map(F,rows[3][:2])
        self.assertEqual(l,F(1,2))
        for w,_ in bounds(weights(l,r,0)):
            self.assertGreater(w[1],F('.47'))
        self.assertLess(8+2*(mu.b-1),11)
        self.assertLess(F('.195')*F(rows[3][3]),F(rows[3][2]))

    def test_first_companion(self):
        l,r,g,c=map(F,rows[3])
        t=I('.752')
        for e in (0,1):
            for w,_ in bounds(weights(l,r,e)):
                a=sum(v for u,v in w.items() if u<8)
                for bit in (2,4):
                    b=sum(v for u,v in w.items() if u<8 and u&bit)
                    delta=a*(t/r).log()+(1-a)*((1-t)/(1-r)).log()
                    val=I(g)+delta+a+b*I('.211').log()+(a-b)*I('.789').log()-c*w[1]
                    print(e,bit,float(val.a))
                    self.assertGreater(val.a,F('.046'))
