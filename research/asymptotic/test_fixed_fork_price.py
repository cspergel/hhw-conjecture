"""Exact endpoint checks and small graphs for FIXED_FORK_PRICE."""
from fractions import Fraction as Q
from itertools import combinations
from unittest import TestCase

def mass(p,j):
    return p+(1-p)*p**j

def cover(sets):
    return min((x for x in range(64) if all(x&s for s in sets)),key=int.bit_count)

def bits(x):
    return [1<<i for i in range(6) if x>>i&1]

def certificate(yes,no):
    sets={s&~no for s in yes}
    if 0 in sets:return None
    sets={s for s in sets if not any(v!=s and not v&~s for v in sets)}
    f=sum(s for s in sets if s.bit_count()==1)
    pairs=[s for s in sets if s.bit_count()==2]
    bad=[s for s in sets if s.bit_count()>=3]
    for p in pairs:
        if all(sum(bool(e&i) for e in pairs)>=2 for i in bits(p)):
            for a,b in combinations([v for v in pairs if v!=p],2):
                if a&p and b&p and a&p!=b&p:bad.append(p|a|b)
    r=cover(bad)
    left=[p for p in pairs if not p&r]
    sizes=[]
    big=0
    while left:
        x=max(bits(63),key=lambda i:sum(bool(p&i) for p in left))
        star=[p for p in left if p&x]
        left=[p for p in left if not p&x]
        assert not any(p&e for p in star for e in left)
        sizes.append(len(star))
        if len(star)>=4:big|=x
    return f,r,big,sizes

class FixedPrice(TestCase):
    def test_constants(self):
        lo,hi=Q('.174'),Q('.188')
        self.assertLess((mass(lo,2)*Q(7,8))**25*2**63,1)
        self.assertGreater((mass(hi,2)*Q(7,8))**5*2**12,1)
        self.assertGreater(lo*(1-lo),Q(1,7))
        self.assertLess(lo**25*2**63,1)
        self.assertLess(Q('.81225')**10*8,1)
        self.assertLess((mass(Q('.18775'),2)*Q(7,8))**5*2**12,1)
        self.assertLess(Q(8,7)**1000,2**193)
        self.assertLess(2*hi*Q('1.2'),1-2*hi)
        ratio=lambda p,j: Q(8,7)*mass(p,j)/mass(p,2)
        self.assertGreater(ratio(hi,3)**1000,2**28)
        self.assertLess(ratio(lo,3)**1000,2**35)
        self.assertLess(ratio(lo,4)**1000,2**6)
        self.assertLess(2*Q('.826')**20,Q(1,2))

    def test_transitions(self):
        checks=0
        p=Q(9,50)
        q=1-p
        masses=[p**i.bit_count()*q**(6-i.bit_count()) for i in range(64)]
        for old,c,h in [((3,5,9),0,1),((3,5,24,40),2,0)]:
            allowed=[i for i in range(64) if all(i&e for e in old)]
            self.assertEqual(sum(masses[i] for i in allowed),mass(p,2)**c*mass(p,3)**h)
            for no in range(64):
                for new in range(1,64):
                    out=certificate((*old,new),no)
                    if out is None:continue
                    f,r,big,sizes=out
                    fixed=(f|r|big).bit_count()
                    self.assertLessEqual(h-sizes.count(3),fixed)
                    d=(f|r).bit_count()+len(sizes)-c-h
                    self.assertTrue(0<=d<=2*no.bit_count()+1+r.bit_count())
                    self.assertLessEqual(r.bit_count(),1)
                    joint=sum(masses[i] for i in allowed if not i&no and i&new)
                    bound=p**f.bit_count()*q**no.bit_count()
                    for j in sizes:bound*=mass(p,j)
                    self.assertLessEqual(joint,bound)
                    checks+=1
        print("overlapping input/output transitions",checks)

    def test_price_changes(self):
        for g in (28,31,35):
            for before in range(9):
                for after in range(9):
                    diff=before-after
                    self.assertGreaterEqual(g*diff,35*diff-7*max(diff,0))
        for path in ((0,3,1,4,0),(2,1,6,4,1)):
            delta=[i-j for i,j in zip(path,path[1:])]
            self.assertEqual(sum(delta),path[0]-path[-1])
            for prices in ((28,35,28,35),(35,28,35,28)):
                self.assertGreaterEqual(sum(i*j for i,j in zip(prices,delta)),
                    35*sum(delta)-7*sum(max(i,0) for i in delta))
