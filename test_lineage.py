"""Rational certificates for LINEAGE.md. Only local components and price rows."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations
from math import prod
from unittest import TestCase
from test_continuations import distribution,subs,lower,rates,cap,miss,z,g
from test_settlement import kernel,e,price,deficit

U=('xb','xy','XAB','XY','bA')
P=('xy','xb','bA','AX','XY')
W=('xb','xy')
H=('ab','bc','cd')
K=('xab','xy','av')
extra={
 'ua':(448,0,7400), 'ub':(762,21480,7400), 'uy':(588,17400,7400),
 'uh':(562,43300,7400), 'pi':(413,0,21480), 'pe':(597,43300,21480)}
rows=dict(rates)
rows.update({k:(F(a,1000),F(b,10**6),F(c,10**6)) for k,(a,b,c) in extra.items()})

def law(cs):
    return distribution(cs,dict.fromkeys(sorted(set(''.join(cs))),z))

def zero(cs,pool):
    return sum(v for s,v in law(cs).items() if s.isdisjoint(pool))

def residual(cs,pool):
    left=[set(c)-pool for c in cs]
    fixed=set.union(set(),*(c for c in left if len(c)==1))
    return {frozenset(c) for c in left if c.isdisjoint(fixed)}

def same(left,cs):
    a=sorted(set().union(*left))
    b=sorted(set(''.join(cs)))
    if len(a)!=len(b):
        return False
    for perm in permutations(a):
        ren=dict(zip(b,perm))
        if {frozenset(ren[x] for x in c) for c in cs}==left:
            return True
    return False

class Lineage(TestCase):
    def test_wedge(self):
        leaf=zero(W,'b')
        self.assertLess(leaf,F(702,1000))
        self.assertLess(1/(1+z),F(81,100))
        for pool in subs('xby'):
            if not pool:
                continue
            q=zero(W,pool)
            if q:
                self.assertFalse(residual(W,pool))
            for mask in (2,8):
                u=q*miss(mask)
                if pool in ({'b'},{'y'}) and mask==2:
                    self.assertGreater(deficit(u)+(1-u)*rows['ua'][2],g)
                    u*=cap
                self.assertLess(u,F(467,1000))
                self.assertGreater(deficit(u),g)

    def test_successors(self):
        for cs in [U,P]:
            for pool in subs(sorted(set(''.join(cs)))):
                if not pool:
                    continue
                prob=zero(cs,pool)
                if not prob:
                    continue
                if cs==P:
                    key,child=('pe',H) if pool in ({'y'},{'Y'}) else ('pi',None)
                elif pool=={'B'}:
                    key,child='ub',P
                elif pool=={'y'}:
                    key,child='uy',K
                elif pool in ({'Y'},{'B','Y'},{'B','y'}):
                    key,child='uh',H
                else:
                    key,child='ua',None
                self.assertLessEqual(prob,rows[key][0],(cs,pool,float(prob)))
                if child:
                    self.assertTrue(same(residual(cs,pool),child),(cs,pool))
                    self.assertEqual(rows[key][1],{P:rows['pi'],H:rates['H'],K:rates['K']}[child][2])

    def test_exception(self):
        v=rows['ub'][1]
        need=g+rows['ub'][2]
        q=zero(U,'B')
        _,y,loss=kernel(self,[e],0,0,F(94,194))
        self.assertGreater(lower(q*y,v)-loss,need)
        self.assertGreater(deficit(q*miss(2))+q*miss(2)*v,need)
        self.assertGreater(lower(q*miss(2)*cap,v),need)
        self.assertGreater(lower(F(1),v+F(17,1000)),need)
        for mask in (6,10,12,14):
            self.assertGreater(lower(q*miss(mask),v),need)

    def test_mixed(self):
        for n in range(1,5):
            for keys in combinations_with_replacement(rows,n):
                if not set(keys).intersection(extra) or keys==('M','ub'):
                    continue
                u=prod(rows[c][0] for c in keys)
                v=sum(rows[c][1] for c in keys)
                self.assertGreater(lower(u,v),sum(rows[c][2] for c in keys),keys)
        bounds=[(F(585,1000),F(85788,10**6)),(F(610,1000),F(5,100)),(F(776,1000),F(174,10000))]
        for u,v,t in rows.values():
            self.assertTrue(any(u<=x and t<=y for x,y in bounds))
        for n in range(5,8):
            for terms in combinations_with_replacement(bounds,n):
                self.assertGreater(lower(prod(x for x,y in terms),-1 if n==7 else 0),
                                   sum(y for x,y in terms))

    def test_bulk(self):
        for k in range(5,11):
            for i in range(k//2+1):
                u=F(702,1000)**i*F(81,100)**(k-2*i)
                if k>=9:
                    self.assertGreater(lower(u,-1),k*price)
                else:
                    self.assertLess(u,F(4,10))
                    self.assertGreater(lower(u,k*price),k*price)
        for n in range(1,7):
            for i in range(n+1):
                u=F(4,10)*F(585,1000)**i*F(776,1000)**(n-i)
                target=F(111,1000)*i+F(51,1000)*(n-i)
                self.assertGreater(lower(u,8*price),8*price+target)
