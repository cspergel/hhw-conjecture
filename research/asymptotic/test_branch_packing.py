"""Finite checks for BRANCH_TRIPLES.md and POOL_PACKING.md."""
from fractions import Fraction as F
from math import isqrt
from itertools import product
from random import Random
from unittest import TestCase
from test_triple_misses import vec, take, first


def bracket(i, wide, second, w):
    # Return rational bounds on the 4000th power of the ratio.
    x=F(i,1000000 if second and not w else 100000)
    y=1+x
    u,v,s=(2160,1360,0) if second else (2000,1079,1)
    base=F(2)**(u+v+s+w-12000)*(y**3-1)**u*x**s
    if wide:
        lo=hi=y**4-1
        width=4
    else:
        # (y^2 a)^2 - (y^2-1)(y^2 a) - xy = 0
        disc=(y*y-1)**2+4*x*y
        scale=10**16
        root=isqrt(disc.numerator*scale**2//disc.denominator)
        lo=(y*y-1+F(root,scale))/2
        hi=lo+F(1,2*scale)
        width=2
    remaining=12000-3*w-3*u-width*v-s
    assert remaining>=0
    base*=y**remaining/x**4000
    return base*lo**v,base*hi**v


class BranchPacking(TestCase):
    def test_certificate(self):
        for w,centers in [(0,[18990,22534,178772]),(400,[24455,27858,22326])]:
            for j,i in enumerate(centers):
                with self.subTest(w=w,j=j):
                    left,mid,right=[bracket(i+k,j==0,j==2,w) for k in (-1,0,1)]
                    self.assertTrue(mid[1]<min(left[0],right[0]))
                    self.assertTrue(left[0]*F(i-1,i+1)**4000>1)

    def test_cycle(self):
        for n in range(3,9):
            counts=[0]*(2*n+1)
            for bits in product((0,1),repeat=2*n):
                if all(bits[i] or bits[(i+1)%n] or bits[n+i] for i in range(n)):
                    counts[sum(bits)]+=1
            for x in (F(1,5), F(1,3), F(1,1)):
                y=1+x
                last,cur=2,y*y-1
                for _ in range(1,n):
                    last,cur=cur,(y*y-1)*cur+x*y*last
                self.assertEqual(sum(a*x**j for j,a in enumerate(counts)),cur)

    def test_responses(self):
        rng=Random(457)
        seen=set()
        for d in (4,8,16,32,64):
            for trial in range(240):
                rows=[]
                i=z=L=m=h=tail=chosen=retained=0
                veto=(1<<(d//4))-1 if trial%3==0 else 0
                live=(1<<(3*d))-1
                while True:
                    self.assertLessEqual(m,retained+2*h+veto.bit_count())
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
                            self.assertLessEqual(2*A,sum(r.bit_count()-2 for r in rows)+m+tail)
                            break
                        seen.add('repair')
                        self.assertLessEqual(H2,2)
                        rows=[r for r in rows if not r&y]
                        live^=y
                        i+=1
                        continue
                    labels=list(vec(live))
                    width=min(len(labels),rng.choice([1,2,3,3,3,3,4,4,5,7]))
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
                        tail=0
                        pair=take(pool,2)
                        rows=[r&~pair for r in rows]+[pair]
                    else:
                        if pool.bit_count()==3:
                            if pool&(chosen|veto):
                                seen.add('skip')
                            else:
                                chosen|=pool
                                if rng.randrange(2):
                                    seen.add('select')
                                    rows.append(pool)
                                    h+=1
                                    tail+=1
                                    continue
                                retained+=1
                        seen.add('miss')
                        rows=[r&~pool for r in rows]
                        live^=pool
                        z+=pool.bit_count()
                        m+=int(pool.bit_count()==3)
        self.assertEqual(seen,{'goods','full','repair','pair','shared','shrink','open','clock','miss','skip','select'})
