"""Finite checks for TWO_FREE.md. Python 3.10+, no dependencies outside this folder."""
from collections import Counter
from itertools import combinations_with_replacement
from unittest import TestCase
from test_pending import (small,small_options,check,exact,proposed_pair,TRI,arm,
                          path,dim,weights,binomial,lg,P,F,data,bits,sum_or)
from test_narrow import params,inventory,conv,hit
from test_collisions import counts
from test_two_contacts import rows,candidates,prove
from test_cross_links import ordinary
from verify_boundary import revised,fund,sub
from verify_link_padding import bounded
from verify_long_product import prove as product_floor


START=(F(1,2)+4*P,F(1))
NEXT=(F('1.30'),F(1))
FIRST=(F('1.841'),F(2))
MAIN=(F('1.58021'),F('2.13161'))
OTHER=(F('1.73120'),F('2.20681'))
changed=(arm(0),arm(1),path(2))


def set_prices(p2=MAIN,triple=NEXT):
    data[arm(1)]=FIRST
    data[arm(0)]=triple
    data[path(2)]=p2
    exact.cache_clear()
    small_options.cache_clear()


def changed_rows():
    out=[]
    for s,price in [(arm(0),START),(arm(0),NEXT),(arm(1),FIRST),
                    (path(2),MAIN),(path(2),OTHER)]:
        set_prices(price if s==path(2) else MAIN,price if s==arm(0) else NEXT)
        out.extend((s,f,a,b,price) for t,f,a,b in rows() if t==s)
    set_prices()
    return out


def direct_cases():
    out=[]
    for s,f,a,b,(m,h) in changed_rows():
        if f in ('E','J'):
            if product_floor(a,b,m,h,2,0,F('-.25')):continue
            assert f=='E' and product_floor(a,b,m,h,2,0,F('-.42'))
            out.append(('Z',a,b,m,h))
        elif not product_floor(a,b,m,h,2,0,F('.19')):
            assert product_floor(a,b,m,h,2,0,F('-.25'))
            out.append(('C',a,b,m,h))
    return out


def mixture(price):
    m,h=price
    z=conv(weights(path(2),3),binomial(2))
    assert z==(0,1,5,8,5,1)
    a,x=exact((0,0,0,z,()),F(816958,10**6))
    x-=1  # no gain from an ordinary observation
    b,c=data[arm(2)]
    y=1-c
    target=m+2*P
    assert a+F('.1')<target<b-F('.1')
    return ((b-target)*(h+x)+(target-a)*(h+y))/(b-a)


class TwoFree(TestCase):
    def test_mix(self):
        with inventory():
            revised()
            set_prices()
            self.assertEqual(data[arm(2)],(F('2.42476'),3))
            self.assertGreater(mixture(MAIN),F('.000073'))
            self.assertGreater(mixture(OTHER),F('.118'))
            self.assertLess(mixture((F('1.55637'),F('2.12671'))),0)

    def test_small(self):
        with inventory():
            revised()
            count=0
            for idx,s in enumerate([arm(0),*params,arm(0),path(2)]):
                alternate=idx>len(params)
                set_prices(OTHER if s==path(2) and alternate else MAIN,
                           START if idx==0 else NEXT)
                paid=[]
                for i in sorted(range(1,1<<dim(s)),key=int.bit_count):
                    if any(i&x==x for x in s):continue
                    for j in range(8):
                        if any(i&a==a and j>=b for a,b in paid):break
                        if check(s,j,small(s,i,j,True)):
                            paid.append((i,j))
                            count+=1
                            break
                        if j==1 and ((s==arm(0) and i.bit_count()==1) or
                                     (s[0]==7 and i==1<<(dim(s)-1))):
                            continue
                        switch=s==arm(1) and i in (2,4) and j==1
                        if switch:set_prices(OTHER)
                        self.assertTrue(check(s,j,small(s,i,j,False)),(s,i,j))
                        if switch:set_prices()
                        count+=1
            print('Two free small rows',count)

    def test_extensions(self):
        with inventory():
            revised()
            for triple in [START,NEXT]:
                set_prices(MAIN,triple)
                for k in range(5):
                    t=data[arm(k)][0]+P
                    lo=(1+P if k==0 else 1+2*P if k==1 else 1+data[arm(k-2)][0])
                    self.assertTrue(lo+F('.01')<t<data[arm(k+1)][0]-F('.01'))

    def test_products(self):
        with inventory():
            revised()
            for s,f,a,b,(m,h) in changed_rows():
                set_prices((m,h) if s==path(2) else MAIN,(m,h) if s==arm(0) else NEXT)
                self.assertTrue(fund(a,m,h-1+F('.176')))
                for i in bits(sum_or(s)):
                    for r,j in [(2,1),(3,0),(1,4)]:
                        self.assertTrue(hit(s,i,r,j,F('.001')))
            self.assertEqual([z[0] for z in direct_cases()],['C','Z'])

    def test_padding(self):
        with inventory():
            revised()
            set_prices()
            self.assertEqual(ordinary()['skipped'],2)
            for s,v in [(arm(0),START),(path(2),OTHER)]:
                set_prices(v if s==path(2) else MAIN,v if s==arm(0) else NEXT)
                m,h=data[s]
                for i in candidates(s):
                    a,b=counts(s,i)
                    z=tuple(x+y for x,y in zip(a,b))
                    for j in range(2,5):
                        if check(s,j,small(s,i,j,True)):break
                        neg=a+(0,)*j
                        pos=sub(conv(z,binomial(j)),neg)
                        self.assertTrue(bounded(pos,neg,m+j*P,h,F('.43')))
                    else:self.fail((s,i))

    def test_mixed(self):
        with inventory():
            revised()
            cases=changed_rows()
            cases.extend((s,f,a,b,data[s]) for s,f,a,b in rows() if s not in changed)
            stats=Counter()
            for (s,f,a,b,(m,h)),(t,g,c,d,(u,v)) in combinations_with_replacement(cases,2):
                if s not in changed and t not in changed:continue
                pair=''.join(sorted((f,g)))
                if (f in 'AJE' and g in 'AJE') or pair in ('BJ','BE','GJ','EG'):
                    stats['skipped']+=1
                    continue
                total,miss=conv(a,c),conv(b,d)
                pos=sub(total,miss)
                if prove(pos,m+u,h+v):
                    stats['private']+=1
                    continue
                net=tuple(7*x+y for x,y in zip(pos,miss))
                self.assertTrue(prove(net,m+u,h+v-3),(s,f,t,g,m,u))
                self.assertTrue(prove(tuple(7*x for x in total),m+u,h+v-3))
                stats['padded']+=1
            print('Two free mixed rows',dict(stats))
