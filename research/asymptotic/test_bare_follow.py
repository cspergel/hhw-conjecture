"""Exact checks of BARE_FOLLOW.md. Python 3.10+, no packages."""
from fractions import Fraction as F
from itertools import product, combinations_with_replacement as bags
from math import prod
from unittest import TestCase
from test_component_credit import rows, bounds, residual, BOW, loss
from test_shadow import S,U,V,L,H,mu
from test_padding_odds import log,ln

A=(7,9)
D=(7,9,14)
fee=F('.0375')
price=F('.0335')
coin=F('.0001')
cut=F('.212')
high=F('.068')
low=F('.065')
left=F('.190')
right=F('.192')


def pair(a,b):
    return a*b/(a+b-a*b)-fee-coin


def corners(s,a=L,b=H):
    for ps in product(*([(left,right)]*3+[(a,b)])):
        r=[F(1)]
        for p in ps:
            r=[x*(1-p) for x in r]+[x*p for x in r]
        weights={i:x for i,x in enumerate(r) if all(i&c for c in s)}
        yield [sum(x for i,x in weights.items() if not i&k)/sum(weights.values())
               for k in range(16)]


def upper(s,a=L,b=H):
    return list(map(max,zip(*corners(s,a,b))))


def quad(u,v,new=False):
    c,h,cap=map(F,('.98','.79944','.4') if new else ('2.88','.5','.16'))
    v=v*F('.58') if new else v
    y=max(0,min(u,h-v/(2*c)))
    return min(c*cap,c*(h-y)**2+y*v)-(loss if new else 0)


def on_hit(u,v):
    y=min(u,F('.5')+v/F('5.76'))
    return F('2.88')*(y-F('.5'))**2+(1-y)*v


Akeys={1:'c',2:'a',3:'c',4:'a',5:'c',6:'b',8:'e',10:'b',12:'b',14:'d'}
Bkeys={1:'X',2:'X',3:'Z',4:'Y',5:'Z',6:'Z',8:'Z',12:'Z'}
tags={k:(F(x),F(0),price) for k,x in zip('abecd',['.735','.522','.645','.248','.423'])}
tags.update(X=(F('.47'),F('.0673'),high),Y=(F('.66'),F('.36'),high),
            Z=(F('.259'),F(0),high))


def frontier():
    a={(u,v,w) for s,k,u,v,w in rows()}
    a.update((u,residual(D,k),F('.040')) for k,u in enumerate(bounds(D)) if k and u)
    return sorted((u,v,w) for u,v,w in a if not any(
        U>=u and V<=v and W>=w and (U,V,W)!=(u,v,w) for U,V,W in a))


def gaps(group):
    u=prod(x[0] for x in group)
    v=sum(x[1] for x in group)
    w=sum(x[2] for x in group)
    return w-quad(u,v),w-quad(u,v,True)


def classify(m):
    out=[{},{}]
    total=0
    for count in range(1,5):
        for j in range(count+1):
            for names in bags(tags,count-j):
                for others in bags(m,j):
                    group=[tags[k] for k in names]+list(others)
                    key=''.join(names)+'m'*j
                    total+=1
                    for i,g in enumerate(gaps(group)):
                        if g>0:out[i][key]=max(out[i].get(key,0),g)
    return out,total


class Follow(TestCase):
    def test_fees(self):
        v=fee*F('.58')
        self.assertGreater(v*F('.79944')-v*v/F('3.92'),loss)
        self.assertGreater(pair(L,L),F('.063'))
        self.assertGreater(pair(left,left),F('.0673'))
        self.assertGreater(pair(left,L),F('.0655'))
        self.assertGreater(2+log(F(1,3))-fee,F('.36'))
        self.assertGreater(1/(1+3*(1-L)/L),F('.06'))
        self.assertGreater(2*F('.42')**2-11*F('.041')**2,
                           F('.4')*F('.98')*ln(F(2))[1])

    def test_birth(self):
        self.assertLess((1-L)*U(left)+L*V(left),mu.interval()[0])
        self.assertGreater((1-H)*U(right)+H*V(right),mu.interval()[1])
        self.assertLess(S(left),F('.595'))
        self.assertGreater(price*(1-(1-L)*F('.595')),loss)
        for s,keys in [(A,Akeys),(BOW,Bkeys)]:
            for k,u in enumerate(upper(s)):
                if k:
                    self.assertEqual(bool(u),k in keys)
                    if u:self.assertLess(u,tags[keys[k]][0],(s,k,u))
        self.assertGreater(min(r[2] for r in corners(A)),F('.718'))
        self.assertGreater(F('2.88')*F('.218')**2,price)
        self.assertGreater(on_hit(F('.522'),F('.11')),price)
        self.assertGreater(on_hit(F('.423'),F('.040')),price)

    def test_bow(self):
        for a,b,w in [(L,cut,high),(cut,H,low)]:
            y=upper(A,a,b)[10]
            u=upper(BOW,a,b)[1]
            self.assertGreater(on_hit(y,w),price)
            self.assertGreater(F('2.88')*(F('.5')-u)**2+pair(left,L),w)
            self.assertGreater(quad(u*(1-L),F('.0673')),w)
            self.assertGreater(quad(u*F('.94')**2,F('.0673')+2*fee),w)
            self.assertGreater(quad(u*F('.94'),F('.0673')+fee)+F('.012'),w)
        self.assertEqual(residual(BOW,4),F('.360'))

    def test_small(self):
        m=frontier()
        self.assertEqual(len(m),10)
        (old,new),n=classify(m)
        print('Through four',n)
        for actual,table in [(old,dict(a=335,am=325,b=335,e=335,em=190,d=165,
                                      X=338,aa=670,aam=156,ab=281,ae=651,
                                      aX=95,ee=467,aaa=700,aae=344,aaaa=93)),
                             (new,dict(a=467,e=274,aa=184))]:
            self.assertEqual(set(actual),set(table))
            for name,x in actual.items():
                self.assertLessEqual(x,F(table[name],10000),name)

    def test_large(self):
        for u,v,w in frontier()+list(tags.values()):
            self.assertTrue((u<=F('.735') and w<=price) or
                            (u<=F('.66') and w<=high))
        for k in range(6):
            u=F('.735')**(5-k)*F('.66')**k
            w=price*(5-k)+high*k
            self.assertGreater(min(quad(u,0),quad(u,0,True)),w)
        for k in range(7):
            u=F('.735')**(6-k)*F('.66')**k
            w=price*(6-k)+high*k
            self.assertGreater(1-u+u*log(u)+(1-u)*log(1-u),w)

    def test_unpadded(self):
        # Positive masks on A, remove supersets.
        for k,expected in [(6,(6,9)),(10,BOW),(14,D)]:
            s=set(A+(k,))
            self.assertEqual(tuple(sorted(x for x in s if not any(
                x!=y and x&y==y for y in s))),expected)
        for k in (1,2):
            remaining=[a for a in BOW if not a&k]
            self.assertEqual(remaining,[11^k])
            self.assertEqual(residual(BOW,k),F('.055'))

    def test_width(self):
        self.assertGreater(L/(2-L),F('.101'))
        self.assertGreater(2+log(F(1,3))-F('.053'),F('.36'))
        m={(u,v,w,k.bit_count()) for s,k,u,v,w in rows()}
        m.update((u,residual(D,k),F('.04'),k.bit_count())
                 for k,u in enumerate(bounds(D)) if k and u)
        detail={}
        for name in 'a am b e em d aa aam ab ae aX ee aaa aae aaaa'.split():
            for u,v,w,j in (m if 'm' in name else [(1,0,0,0)]):
                count=j+len(name.rstrip('m'))+name.count('b')+2*name.count('d')
                group=[tags[k] for k in name if k!='m']+[(u,v,w)]
                for i,r,h in product(range(5),repeat=3):
                    if i+r+h>4:continue
                    z=(1-L)**i*F('.899')**r*F('.94')**h
                    extra=(z,fee*r+F('.053')*h,0)
                    for new,g in enumerate(gaps(group+[extra])):
                        if g<=0:continue
                        self.assertLess(i+r+h,4)
                        if not new and name in ('a','b','d') and i+r+h==0:
                            continue
                        key=name,new
                        size=count+i+r+h+new
                        self.assertLessEqual(size,4-new,(key,j,i,r,h))
                        detail[key]=max(detail.get(key,0),size)
        print('Maximum widths',sorted(detail.items()))
