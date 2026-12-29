"""Regression tests and ordinary assigned-padding checks for CROSS_LINKS.md."""
from collections import Counter
from unittest import TestCase
from test_pending import (arm,path,dim,TRI,F,P,data,binomial,lg,check,small,large,
                          small_options,exact,proposed_pair)
from test_narrow import inventory,conv,params
from test_collisions import counts as sides
from test_two_contacts import candidates
from verify_boundary import revised,sub
from verify_cross_links import catalogue,variants,tests
from verify_link_padding import test_split,bounded
from verify_long_product import prove


def private(s,i,j):
    if s in params or s==arm(0):
        return small(s,i,j,True)
    t=s[0]==7
    return large(t,len(s)-int(t),i,j,True)


def ordinary():
    totals=Counter()
    assert 1+lg(F('.57'))>F('.1761')
    for s in data:
        if s==TRI:continue
        for i in candidates(s):
            miss,hit=sides(s,i)
            allwords=tuple(x+y for x,y in zip(miss,hit))
            m,h=data[s]
            for j in range(2,5):
                if check(s,j,private(s,i,j)):
                    totals['private']+=1
                    break
                if s==path(2) and i in (1,4) and j==2:
                    totals['skipped']+=1
                    continue
                neg=miss+(0,)*j
                pos=sub(conv(allwords,binomial(j)),neg)
                if bounded(pos,neg,m+j*P,h,F('.43')):
                    totals['bounded']+=1
                    continue
                assert s==arm(1) and i in (2,4) and j==2
                extra=small_options(tuple(x&~i for x in s),dim(s)+j,i.bit_count()+j)
                low=(0,3,0,(1,),path(2))
                high=(0,0,0,pos,())
                assert low in extra
                opts=[low,high]
                assert check(s,j,opts)
                pts=proposed_pair(opts,float(m+j*P))
                assert [z[2] for z in pts]==opts
                a,b=[exact(opt,F(r,10**6))[0] for _,_,opt,r in pts]
                assert b-m-j*P<F('.43')*(b-a)-F(1,10**7)
                totals['retained']+=1
            else:raise AssertionError((s,i))
    return totals


class Contacts(TestCase):
    def test_inventory(self):
        with inventory():
            revised()
            direct,implicit=catalogue()
            self.assertEqual(len(implicit),240)
            self.assertEqual(Counter(t[-1] for t in direct),Counter(C=11,Z=1))
            for s,f,a,b,k in direct:
                if k=='C':
                    self.assertTrue(prove(a,b,*data[s],2,0,F('-.25')))
            self.assertEqual(sum(len(held) for i,j,held in variants()),8067)

    def test_ordinary(self):
        with inventory():
            revised()
            counts=ordinary()
            print('Ordinary with two free positions',dict(counts))
            self.assertEqual(counts['skipped'],2)
            self.assertEqual(counts['retained'],2)

    def test_links(self):
        with inventory():
            revised()
            direct,_=catalogue()
            stats=Counter()
            for i,j,held in variants():
                if (i,j) in [(5,5),(8,8),(15,100),(16,16),(98,100),(100,100)]:
                    test_split(i,j,held)
                    tests(i,j,direct,held,stats)
            self.assertGreaterEqual(stats['C'],6)
            self.assertEqual(stats['C']*11,stats['direct C'])
            self.assertEqual(stats['Z'],stats['direct Z'])
