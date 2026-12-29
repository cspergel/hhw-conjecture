"""Rational replay for NARROW.md. No optimizer or third-party packages."""
from contextlib import contextmanager
from unittest import TestCase
import test_pending as base
from test_pending import (P,F,data,arm,path,TRI,BOW,FORK,LONG,bits,sum_or,
                          dim,binomial,small,small_options,check,weights,
                          chain_counts)
from test_collisions import counts,certify

params={
    arm(1):('1.81510','2'), arm(2):('2.42476','3'),
    arm(3):('3.09813','4'), arm(4):('3.66082','5'),
    arm(5):('4.30337','6'), path(2):('1.55637','2.12671'),
    path(3):('2.41921','3.28175'), path(4):('2.95818','4.21715'),
    path(5):('3.69518','5.29910'), path(6):('4.34786','6.32250'),
    BOW:('2.32','2.987')
}


@contextmanager
def inventory():
    original=data.copy()
    try:
        small_options.cache_clear()
        base.exact.cache_clear()
        del data[FORK],data[LONG]
        data.update({s:tuple(map(F,v)) for s,v in params.items()})
        yield
    finally:
        small_options.cache_clear()
        base.exact.cache_clear()
        data.clear()
        data.update(original)


def conv(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b):
                out[i+j]+=x*y
    return tuple(out)


def hit(s,i,r,j,floor):
    # r equal copies, selecting i on each, with j free positions.
    m,h=data[s]
    miss,pos=counts(s,i)
    allwords=tuple(a+b for a,b in zip(miss,pos))
    total=binomial(j)
    neg=(1,)+(0,)*j
    for _ in range(r):
        total=conv(total,allwords)
        neg=conv(neg,miss)
    net=tuple(a-b for a,b in zip(total,neg))
    assert min(net)>=0 and sum(net)>0
    return certify((0,)*len(net),net,1,r*m+j*P,r*h,floor)


class Narrow(TestCase):
    def test_local(self):
        with inventory():
            base.Pending().test_constants()
            base.Pending().test_extend()
            base.Pending().test_long()
            count=0
            for s in [arm(0),*params]:
                paid=[]
                for i in sorted(range(1,1<<dim(s)),key=int.bit_count):
                    if any(i&x==x for x in s):
                        continue
                    for j in range(8):
                        if any(i&a==a and j>=b for a,b in paid):
                            break
                        if check(s,j,small(s,i,j,True)):
                            paid.append((i,j))
                            count+=1
                            break
                        if j==1 and ((s==arm(0) and i.bit_count()==1)
                                  or (s[0]==7 and i==1<<(dim(s)-1))):
                            continue
                        self.assertTrue(check(s,j,small(s,i,j,False)),(s,i,j))
                        count+=1
            print('Narrow local rows',count)

    def test_release(self):
        with inventory():
            for s in data:
                if s==TRI:
                    continue
                if s[0]==7 or s==path(len(s)):
                    t=s[0]==7
                    c=chain_counts(t,len(s)-int(t),0,0)[0]
                else:
                    c=weights(s,dim(s))
                self.assertTrue(check(s,0,[(0,0,0,c,())],F('.176')-1),s)

    def test_product(self):
        with inventory():
            n=0
            for s,(m,h) in data.items():
                if s==TRI:
                    continue
                for i in bits(sum_or(s)):
                    self.assertTrue(certify(*counts(s,i),3,m,h,F('.001')),(s,i,3))
                    self.assertTrue(hit(s,i,2,1,F('.001')),(s,i,2))
                    self.assertTrue(hit(s,i,1,4,F('.001')),(s,i,1))
                    n+=1
            print('Narrow product rows',3*n)
