"""Checks for TRIPLE_MISSES.md."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from unittest import TestCase
from test_capped_misses import first

def vec(x):
    while x:
        yield first(x)
        x ^= first(x)

def take(x,n):
    return sum(list(vec(x))[:n])

class Triples(TestCase):
    def test_variance(self):
        cases=0
        for size in range(1,9):
            for rows in combinations(range(1,16),size):
                if any(sum(bool(r&b) for r in rows)>2 for b in (1,2,4,8)):
                    continue
                cases+=1
                for p,q in [(1,5),(1,1),(3,1)]:
                    def moments(system):
                        c=[0]*5
                        for x in range(16):
                            if all(x&r for r in system):
                                c[x.bit_count()]+=1
                        w=[h*p**i*q**(4-i) for i,h in enumerate(c)]
                        return (F(sum(i*a for i,a in enumerate(w)),sum(w)),
                                F(sum(i*i*a for i,a in enumerate(w)),sum(w)),c)
                    before=moments(rows[:-1])[0]
                    after,second,c=moments(rows)
                    self.assertTrue(0<=after-before<=1)
                    self.assertLessEqual(second-after**2,1)
                    for j in range(size+1,5):
                        self.assertLessEqual((j-size)*c[j],(5-j)*c[j-1])
        self.assertGreater(cases,100)

    def test_prices(self):
        b=F(94,25)
        x=F(3,10)
        self.assertLess(6*x,b)
        self.assertGreater(1-b*x+3*x*x,0)
        self.assertLess(b*b,4*(3+2*x))
        self.assertGreater(F(12,5)**4,2**5)
        self.assertGreater(3**2,2**3)

    def test_three_blocks(self):
        codes=set()
        for a,b,c in product(range(3),repeat=3):
            if a!=0 and b!=0:
                code=(False,a==1,b==1,c==0,c==1)
            elif a!=1 and c!=0:
                split=b!=0
                code=(True,False,split,b==1 if split else a==0,c==1)
            elif a==0:
                code=(True,True,True,b==0,b==1)
            else:
                split=c!=0
                code=(True,True,False,split,c==1 if split else a==1)
            codes.add(code)
        self.assertEqual(len(codes),27)

    def test_responses(self):
        rng=Random(457)
        seen=set()
        for d in (4,8,16,32,64):
            for trial in range(240):
                rows=[]
                i=z=L=m=0
                live=(1<<(3*d))-1
                while True:
                    A=3*i+2*len(rows)-L
                    H2=2*(i+z-L)-m
                    self.assertLessEqual(H2,4)
                    self.assertLessEqual(2*A+H2,m)
                    self.assertLessEqual(i+len(rows),d)
                    self.assertEqual(live.bit_count(),3*d-i-z)
                    seenbits=shared=0
                    for r in rows:
                        self.assertTrue(2<=r.bit_count()<=4 and r&live==r)
                        self.assertFalse(shared&r)
                        shared|=seenbits&r
                        seenbits|=r
                    if 2*d-z<=3:
                        seen.add('goods')
                        break
                    if i+len(rows)==d:
                        y=next((first(r&shared) for r in rows if r.bit_count()==2 and r&shared),0)
                        if not y:
                            seen.add('full')
                            self.assertLessEqual(2*A,sum(r.bit_count()-2 for r in rows)+m)
                            break
                        seen.add('repair')
                        self.assertLessEqual(H2,2)
                        rows=[r for r in rows if not r&y]
                        live^=y
                        i+=1
                        continue
                    labels=list(vec(live))
                    width=min(len(labels),rng.choice([1,2,3,4,4,5,7]))
                    pool=sum(rng.sample(labels,width))
                    if trial%4==0 and (live&~seenbits).bit_count()>=4:
                        pool=take(live&~seenbits,4)
                    L+=1
                    y=first(pool&shared)
                    if not y:
                        y=next((first(pool&r) for r in rows if r.bit_count()==2 and r&pool),0)
                    if y:
                        seen.add('shared' if y&shared else 'pair')
                        rows=[r for r in rows if not r&y]
                        live^=y
                        i+=1
                        continue
                    j=next((j for j,r in enumerate(rows) if (pool&r).bit_count()>=2),None)
                    if j is not None:
                        seen.add('shrink')
                        rows[j]=take(rows[j]&pool,2)
                    elif pool.bit_count()>=4:
                        seen.add('open')
                        rows.append(take(pool,4))
                    elif pool.bit_count()>=2 and H2>=2:
                        seen.add('clock')
                        pair=take(pool,2)
                        rows=[r&~pair for r in rows]+[pair]
                    else:
                        seen.add('miss')
                        rows=[r&~pool for r in rows]
                        live^=pool
                        z+=pool.bit_count()
                        m+=int(pool.bit_count()==3)
        self.assertEqual(seen,{'goods','full','repair','pair','shared','shrink','open','clock','miss'})
