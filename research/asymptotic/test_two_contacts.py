"""Exhaust the contact masks in TWO_CONTACTS.md."""
from itertools import combinations_with_replacement
from unittest import TestCase
from test_narrow import inventory,conv,params
from test_pending import (arm,path,small,check,data,TRI,F,dim,weights,
                          BOW,chain_counts)
from test_collisions import certify


def candidates(s):
    if s in params or s==arm(0):
        paid=[]
        for mask in sorted(range(1,1<<dim(s)),key=int.bit_count):
            if any(mask&x==x for x in list(s)+paid):
                continue
            if check(s,0,small(s,mask,0,True)):
                paid.append(mask)
            else:
                yield mask
    elif s[0]==7:
        # The large local menu already pays every other mask
        # privately, up to the permutation of b and c.
        yield 2
        yield 1<<(dim(s)-1)
    else:
        yield 1  # reflection of the path


def family(s,i):
    if s==BOW and i==2:
        return 'B'
    if s==path(2):
        return 'E' if i in (1,4) else 'D' if i==5 else '-'
    if s==path(4) and i in (1,16):
        return 'G'
    if s==arm(1) and i==8:
        return 'Y'
    if s[0]==7 and len(s)>1 and i in (2,4):
        return 'J' if s==arm(1) else 'A'
    return '-'


def rows():
    seen=set()
    for s in data:
        if s==TRI:
            continue
        for i in candidates(s):
            if s==BOW:
                total=weights(s,dim(s))
                miss=tuple(a-b for a,b in zip(total,weights(s+(i,),dim(s))))
            else:
                t=s[0]==7
                miss,pos=chain_counts(t,len(s)-int(t),i,0)
                total=tuple(a+b for a,b in zip(miss,pos))
            key=s,family(s,i),total,miss
            if key not in seen:
                seen.add(key)
                yield key


def prove(net,m,h):
    return certify((0,)*len(net),net,1,m,h,F(0))


class TwoContacts(TestCase):
    def test_pairs(self):
        with inventory():
            cases=list(rows())
            paid=padded=skipped=0
            for (s,f,a,b),(t,g,c,d) in combinations_with_replacement(cases,2):
                pair=''.join(sorted((f,g)))
                if (f in 'AJE' and g in 'AJE') or pair in ('BJ','BE','GJ','EG'):
                    skipped+=1
                    continue
                m,h=map(sum,zip(data[s],data[t]))
                total,miss=conv(a,c),conv(b,d)
                pos=tuple(x-y for x,y in zip(total,miss))
                if pair in ('JY','EY','DE'):
                    # Public prediction 1/8 for a miss. Coefficients
                    # scaled up by 8 and corrected by subtracting 3.
                    net=tuple(7*x+y for x,y in zip(pos,miss))
                    self.assertTrue(prove(net,m,h-3),(s,t,pair))
                    self.assertTrue(prove(tuple(7*x for x in total),m,h-3))
                    padded+=1
                else:
                    self.assertTrue(prove(pos,m,h),(s,t,pair))
                    paid+=1
            print('Two contacts',len(cases),paid,padded,skipped)
