"""Independent local and cumulative checks of the link accounting."""
from collections import Counter
from itertools import combinations
from random import Random
from unittest import TestCase
from test_network import logbounds,q,p,Q

def census(groups,links):
    c=Counter(x for a in groups for x in a)
    assert max(c.values(),default=0)<=2
    ends=[x for pair in links for x in pair]
    assert len(set(ends))==len(ends)
    assert all(c[x]<=1 for x in ends)
    assert all(any(c[x] for x in pair) and not any(pair<=a for a in groups) for pair in links)
    h=sum(all(c[x]==1 and x not in ends for x in a) for a in groups)
    return c,h,sum(not c[x] for x in ends)

def check(seed,counts):
    rng=Random(seed)
    def new():
        nonlocal slot
        slot+=1
        return slot
    slot=0
    T=[];L=[]
    P=R=C=S=Z=K=M=J=joins=0
    for step in range(140):
        c,h,u=census(T,L)
        ends=set().union(*L)
        priv=[x for x in c if c[x]==1 and x not in ends]
        dangling=list(ends-set(c))
        choices=['triple']
        if priv: choices+=['direct','one','one','singleton']
        if len(T)>1 and len(priv)>1: choices+=['join']*4
        if dangling: choices+=['discard','force']
        if any(c[x]==2 for x in c):choices+=['common']
        if ends-set(dangling):choices+=['port']
        if any(len(set(priv)&a)>=2 for a in T):choices+=['subpair']
        move=rng.choice(choices)
        gone=[];cut=None
        if move=='triple':T.append({new(),new(),new()})
        elif move=='direct':T.append({rng.choice(priv),new(),new()})
        elif move=='one':
            L.append({rng.choice(priv),new()});P+=1
        elif move=='join':
            x,y=rng.sample(priv,2)
            if any({x,y}<=a for a in T):continue
            L.append({x,y})
        elif move in ('force','discard','port'):
            x=rng.choice(dangling if move!='port' else list(ends-set(dangling)))
            cut=next(a for a in L if x in a)
            if move=='discard':R+=1
            else:gone=[a for a in T if a&cut and (move=='force' or x in a)]
        elif move=='common':
            x=rng.choice([x for x in c if c[x]==2])
            gone=[a for a in T if x in a]
        elif move=='subpair':
            gone=[rng.choice([a for a in T if len(set(priv)&a)>=2])]
        else:
            x=rng.choice(priv)
            a=next(a for a in T if x in a)
            gone=[a]
            if a&ends:cut=next(pair for pair in L if pair&a)
            elif any(c[y]==2 for y in a):
                y=next(y for y in a if c[y]==2)
                gone=[b for b in T if y in b]
        if cut:
            L.remove(cut)
            if move!='discard' and any(not c[y] for y in cut):Z+=1
        for a in gone:T.remove(a)
        s=sum(len(a&pair) for a in gone for pair in L)
        S+=s
        survivors=set().union(*T)
        for a in L.copy():
            if not a&survivors:L.remove(a);C+=1
        _,hh,uu=census(T,L)
        assert uu+R+2*C+Z==P+S
        J+=move in ('triple','direct')
        joins+=move=='join'
        assert P+joins<=3*J+R
        ports=set().union(*L)
        outside=ports-survivors
        mates=set().union(*(pair for pair in L if pair&outside))-outside
        grades=Counter(len(a&ports) for a in T for x in a&mates)
        assert sum(grades.values())==uu
        price=47*grades[1]+183*grades[2]+250*grades[3]
        assert price+412*R+390*C-510*K-230*M-22*S==250*P+228*S+162*R-110*C-250*Z-510*K-230*M-203*grades[1]-67*grades[2]
        if gone:
            if move in ('force','singleton'):
                M+=1
                assert s+max(hh-h,0)<=3
            else:
                K+=1
                assert s+max(hh-h,0)<=4
        elif move=='discard':assert hh-h<=1
        elif move!='triple':assert hh<=h
        assert 250*uu+412*R+390*C-510*K-230*M-22*S==250*P+228*S+162*R-110*C-250*Z-510*K-230*M
        counts[move,s]+=1

class History(TestCase):
    def test_flow(self):
        counts=Counter()
        for s in range(220):check(s,counts)
        print(sum(counts.values()),'network updates',sorted(counts.items()))
        self.assertTrue(counts['common',4])
    def test_concentrated_release(self):
        # Directly shared triples with four other triples attached by links.
        t=[{0,1,2},{0,3,4}]+[set(range(x,x+3)) for x in (5,8,11,14)]
        links=[{1,5},{2,8},{3,11},{4,14}]
        self.assertEqual(census(t,links)[2],0)
        self.assertEqual(census(t[2:],links)[2],4)
        self.assertEqual(250*4-510-22*4,402)
        self.assertEqual(47*4-510-22*4,-410)
    def test_reuse(self):
        for i in range(1,31):
            self.assertEqual(census([{1,2,3}],[{1,3+i}])[2],1)
            self.assertEqual(census([{1,2,3}],[])[1],1)
            self.assertLessEqual(i,3+i-1)
    def test_cycle(self):
        from test_network import unit
        links=[{1,5},{2,8},{3,11},{4,14},{6,9},{10,12},{13,15},{16,7}]
        leaves=[set(range(i,i+3)) for i in (5,8,11,14)]
        self.assertEqual(census(leaves+[{0,1,2},{0,3,4}],links)[2],0)
        self.assertEqual(census(leaves,links)[2],4)
        self.assertTrue(all(a<=set().union(*links) for a in leaves))
        for hit,lo,hi in [(True,'-.259','-.258'),(False,'.992','.993')]:
            clauses=links+leaves+([] if hit else [{1,2},{3,4}])
            masks=[sum(1<<(i-1) for i in a) for a in clauses]
            hist=Counter(x.bit_count() for x in range(65536) if all(x&m for m in masks))
            self.assertEqual(min(hist),8)
            def mass(b):
                return (b if hit else 1-b)*sum(v*b**k*(1-b)**(16-k) for k,v in hist.items())
            # Coupling the 17 input bits bounds any event's probability change.
            lower=15+logbounds(mass(p)-Q(17,unit))[0]
            upper=15+logbounds(mass(p)+Q(17,unit))[1]
            self.assertTrue(Q(lo)<lower<=upper<Q(hi))
            print('cycle hit',hit,'score',float(lower),float(upper))
    def test_weight(self):
        # Integer polynomial evaluated at lower p, summing over all inputs.
        # Includes parallel links, a link cycle, and direct overlaps.
        for groups,edges in [
          ([7,56],[9,18,36]),([7,56,448],[9,80,130]),
          ([7,28,224],[33,258]),([7,28,112],[129,258,520]),
          ([7],[9,18,36]),([7,28,112,896],[129,258,544])]:
            n=max(x.bit_length() for x in groups+edges)
            def as_set(x):return {i for i in range(n) if x>>i&1}
            _,h,u=census(list(map(as_set,groups)),list(map(as_set,edges)))
            self.assertEqual(h,0)
            hist=Counter(i.bit_count() for i in range(1<<n) if all(x&i for x in groups+edges))
            prob=sum(c*p**k*q**(n-k) for k,c in hist.items())
            self.assertGreater(len(groups)+len(edges)+logbounds(prob)[0]+Q(u,4),Q('.014')*len(groups))

