"""Finite checks for PATH_CROSSINGS.md. Keep earlier parameter sets isolated."""
from fractions import Fraction as F
from itertools import combinations_with_replacement
from pathlib import Path
import runpy
from unittest import TestCase

base=runpy.run_path(str(Path(__file__).with_name('test_cross_arms.py')))
t=base['t']
A,P2,TWO,U,AA=(base[k] for k in ('A','P2','TWO','U','AA'))
mul,singles,mixed=(base[k] for k in ('mul','singles','mixed'))
W=(5,22,24)
t.data[A]=(F('1.761'),F(2))
t.data[P2]=(F('1.68'),F('2.164'))
t.data[TWO]=tuple(2*x for x in t.data[P2])
t.data[t.arm(3)]=(F('3.07'),F(4))
t.data[t.FORK]=(F('2.55'),F('2.942'))
t.data[W]=(F('2.44'),F('3.279'))


def shape(a):
    return t.arm(-a) if a<=0 else t.path(a)

def labels(a):
    if -5<=a<=6:
        return [i for i in singles(shape(a)) if i.bit_count()==1]
    return [2,1<<(-a+2)] if a<=0 else [1]

def private(a,b,i,j,free=0):
    s=shape(a);r=shape(b)
    st=s+tuple(c<<t.dim(s) for c in r)
    old=t.data.get(st)
    t.data[st]=tuple(x+y for x,y in zip(t.data[s],t.data[r]))
    try:
        neg=(1,)
        total=t.binomial(free)
        for k,mask in ((a,i),(b,j)):
            aa,bb=t.chain_counts(k<=0,abs(k),mask,0)
            neg=mul(neg,aa)
            total=mul(total,tuple(map(sum,zip(aa,bb))))
        hit=tuple(x-y for x,y in zip(total,neg+(0,)*free))
        return t.check(st,free,[(0,0,0,hit,())])
    finally:
        if old:t.data[st]=old
        else:del t.data[st]

def special(s,i,b,j,free=0):
    r=t.path(b)
    st=s+tuple(c<<t.dim(s) for c in r)
    assert st not in t.data
    t.data[st]=tuple(x+y for x,y in zip(t.data[s],t.data[r]))
    try:
        aa,bb=t.chain_counts(False,b,j,0)
        neg=mul(aa,t.weights(tuple(c&~i for c in s),t.dim(s)-1)+(0,))
        total=mul(tuple(map(sum,zip(aa,bb))),mul(t.weights(s,t.dim(s)),t.binomial(free)))
        hit=tuple(x-y for x,y in zip(total,neg+(0,)*free))
        return t.check(st,free,[(0,0,0,hit,())])
    finally:del t.data[st]


def path_only(opts):
    return [o for o in opts if o[-1]==t.TRI or o[-1]==t.path(len(o[-1]))]


class Revised(TestCase):
    def test_inherited(self):
        c=base['Cross']()
        c.test_original()
        c.test_bridge()
        c.test_cross()
        for i in singles(W):
            for j in range(8):
                if t.check(W,j,t.small(W,i,j,True)):
                    break
                self.assertTrue(t.check(W,j,t.small(W,i,j,False)),(i,j))
        self.assertEqual(min(i for i,v in enumerate(t.weights(W,5)) if v),2)

    def test_discharge(self):
        for s in t.data:
            if s in (t.TRI,TWO):
                continue
            if s in (U,W,t.FORK,t.BOW,t.LONG):
                c=t.weights(s,t.dim(s))
                cost={U:26,W:46,t.FORK:38,t.BOW:177,t.LONG:25}[s]
            elif s[0]==7:
                c=t.chain_counts(True,len(s)-1,0,0)[0]
                cost=96 if s==t.arm(0) else 42 if s==A else 70
            else:
                self.assertEqual(s,t.path(len(s)))
                c=t.chain_counts(False,len(s),0,0)[0]
                cost=165 if s==t.path(3) else 118 if s==P2 else 105
            self.assertTrue(t.check(s,0,[(0,0,0,c,())],F(cost,1000)-1),s)

    def test_short_frontier(self):
        classes=base['classes']
        costs={(0,3):(19,0),(1,2):(58,0),(1,3):(46,23),
               (2,3):(18,0),(3,3):(34,50)}
        for x,y in combinations_with_replacement(range(4),2):
            s,r=classes[x],classes[y]
            for i in singles(s):
                for j in singles(r):
                    parts=((s,i),(r,j))
                    for free in range(3):
                        if mixed(parts,free,True):
                            break
                        self.assertLess(free,2,parts)
                        allow=costs.get((x,y),(0,0))[free]
                        if i.bit_count()+j.bit_count()>2 or (x,y,i)==(1,2,8):
                            allow=0
                        self.assertTrue(mixed(parts,free,False,allow),(parts,free))
        base['Frontier']().test_triples()
        for s,i,cost in ((A,2,5),(P2,1,0),(U,4,64)):
            self.assertTrue(mixed(((s,i),(U,4),(U,4)),0,False,cost))

    def test_tight_moves(self):
        # Check fixed witnesses, independent of the floating hull.
        for s,i,m,price,low,high,margin in [
            (TWO,9,'3.36','4.328',((2,2,0,(1,2,1),()),943874),
             ((0,0,0,(1,),t.path(5)),1000000),'.018'),
            (AA,34,'3.522','4',((0,2,0,(1,),TWO),1000000),
             ((0,0,0,(0,0,0,4,22,36,25,8,1),()),1278247),'.0014'),
            (AA,130,'3.522','4',((1,2,0,(0,1,5,8,5,1),()),840896),
             ((0,0,0,(1,),U),1000000),'.0009')]:
            options=t.small(s,i,0,False)
            for opt,r in (low,high):
                self.assertIn(opt,options)
            (l,x),(h,y)=[t.exact(o,F(r,1000000)) for o,r in (low,high)]
            target=F(m)
            z=F(price)-F(margin)
            self.assertTrue(l+F('1e-8')<target<h-F('1e-8'))
            self.assertGreater((h-target)*(x+z)+(target-l)*(y+z),F('1e-7'))

    def test_path_closure(self):
        for m in range(2,7):
            s=t.path(m)
            for k in range(m+1):
                if 1<<k not in labels(m):
                    self.assertTrue(t.check(s,0,path_only(t.small(s,1<<k,0,True))))
            for i in range(1,1<<(m+1)):
                if any(i&x==x for x in s):
                    continue
                for j in range(8):
                    if t.check(s,j,path_only(t.small(s,i,j,True))):
                        break
                    self.assertTrue(t.check(s,j,path_only(t.small(s,i,j,False))),(m,i,j))
        for m,n in combinations_with_replacement(range(2,28),2):
            if m==n==2:
                continue
            for i in labels(m):
                for j in labels(n):
                    self.assertTrue(private(m,n,i,j),(m,n,i,j))
        self.assertTrue(private(2,2,5,1))
        self.assertTrue(private(2,2,1,1,1))
        self.assertTrue(base['private_parts'](((P2,1),)*3))

    def test_long_crossings(self):
        for b in range(3,28):
            for j in labels(b):
                for a in range(-56,1):
                    for i in labels(a):
                        if a==-1 and i in (2,4) and b==4 and j in (1,16):
                            continue
                        self.assertTrue(private(a,b,i,j),(a,b,i,j))
                if b>=9 or b==3:
                    for s in (W,U,t.FORK,t.BOW,t.LONG):
                        for i in singles(s):
                            if i.bit_count()==1:
                                self.assertTrue(special(s,i,b,j),(s,i,b,j))

    def test_remaining_crossings(self):
        costs={(W,4):72,(W,5):26,(W,6):24,(W,7):4,(U,4):38,
               (t.FORK,4):50,(t.BOW,4):5,(t.LONG,4):12,(A,4):14}
        for b in range(4,9):
            r=t.path(b)
            for j in labels(b):
                # Long path labels use endpoint symmetry.
                bad=[]
                for s in (A,W,U,t.FORK,t.BOW,t.LONG):
                    for i in singles(s):
                        if i.bit_count()!=1 or special(s,i,b,j):
                            continue
                        bad.append((s,i))
                        parts=((s,i),(r,j))
                        charge=costs.get((s,b),0) if j in (1,1<<b) else 0
                        self.assertTrue(mixed(parts,0,False,charge),parts)
                        self.assertTrue(mixed(parts,1,True),parts)
                        for k in singles(s):
                            if k!=i and k&i:
                                self.assertTrue(mixed(((s,k),(r,j)),0,True))
                        for k in singles(r):
                            if k!=j and k&j:
                                self.assertTrue(mixed(((s,i),(r,k)),0,True))
                for a,c in combinations_with_replacement(bad,2):
                    self.assertTrue(base['private_parts']((a,c,(r,j))))
