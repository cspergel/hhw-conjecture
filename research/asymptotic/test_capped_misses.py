"""Local enumeration for CAPPED_MISSES.md."""
from itertools import combinations
from unittest import TestCase
from test_layer_replay import subsets


def first(x):
    return x & -x


def step(rows, pool, W, next_hit):
    shared=0
    seen=0
    for r in rows:
        shared |= r & seen
        seen |= r
    fixed=goods=loss=cleanup=aged=0
    rows=list(rows)
    if shared & pool:
        fixed=first(shared & pool)
        rows=[r for r in rows if not r&fixed]
        kind='shared'
    elif any(r&pool and r.bit_count()<=3 for r in rows):
        r=next(r for r in rows if r&pool and r.bit_count()<=3)
        fixed=first(r&pool)
        rows.remove(r)
        kind='small'
    elif any((r&pool).bit_count()>=2 for r in rows):
        r=next(r for r in rows if (r&pool).bit_count()>=2)
        x=first(r&pool)
        rows[rows.index(r)]=x|first((r&pool)^x)
        kind='shrink'
    elif pool.bit_count()>W:
        new=0
        for _ in range(W+1):
            new |= first(pool^new)
        rows.append(new)
        kind='large'
    else:
        pair=pool.bit_count()==2 and next_hit
        kind='pair' if pair else 'miss'
        goods=0 if pair else pool
        loss=sum((r&pool).bit_count() for r in rows)
        rows=[r&~pool for r in rows]+([pool] if pair else [])
        # Only size-three rows that intersect another row need repair.
        while True:
            edge=next(((a,b) for a in rows for b in rows if a!=b and
                       a.bit_count()==3 and a&b),None)
            if not edge:
                break
            a,b=edge
            fixed |= first(a&b)
            rows.remove(a)
            rows.remove(b)
            cleanup+=1
    return kind,tuple(rows),fixed,goods,loss,cleanup


class Capped(TestCase):
    def test_branches(self):
        # Small W exercises local transitions, including simultaneous repair.
        seen=set()
        for n,rows in [(7,()),(7,(15,)),(7,(7,24)),(7,(15,120)),
                       (8,(15,60)),(9,(15,120,384)),(9,(15,30,480))]:
            mask=(1<<n)-1
            for pool in range(1,mask+1):
                for hit in range(1+(pool.bit_count()==2)):
                    kind,R,f,g,w,c=step(rows,pool,4,hit)
                    seen.add(kind)
                    self.assertLessEqual(w,pool.bit_count())
                    self.assertFalse(f&g)
                    for r in R:
                        self.assertFalse(r&(f|g))
                        self.assertGreaterEqual(r.bit_count(),2)
                        if r.bit_count()<=3:
                            self.assertTrue(all(r==s or not r&s for s in R))
                    for i in range(n):
                        self.assertLessEqual(sum(bool(r&(1<<i)) for r in R),2)
                    for a in subsets(mask&~(g|f)):
                        x=a|f
                        if all(x&r for r in R):
                            self.assertTrue(all(x&r for r in rows))
                            self.assertEqual(bool(x&pool),not g)
                    da=3*f.bit_count()+2*(len(R)-len(rows))-1
                    db=f.bit_count()+g.bit_count()-1
                    self.assertEqual(da,dict(shared=-2,small=0,shrink=-1,
                                          large=1,pair=1,miss=-1)[kind]-c)
                    self.assertEqual(db,dict(shared=0,small=0,shrink=-1,
                                          large=-1,pair=-1,miss=g.bit_count()-1)[kind]+c)
        self.assertEqual(seen,{'shared','small','shrink','large','pair','miss'})

    def test_slots(self):
        # Distinct two/four choices through Hall's inequalities for
        # intersecting large sets plus an isolated pair.
        rows=(255,4080,61455,196608)
        for k in range(1,len(rows)+1):
            for sub in combinations(rows,k):
                union=0
                for x in sub:
                    union |= x
                self.assertGreaterEqual(union.bit_count(),
                                        sum(4 if x.bit_count()>=8 else 2 for x in sub))

    def test_multiple_repairs(self):
        out=step((15,240,3841,61456),2|32,7,True)
        self.assertEqual(out[-1],2)

    def test_terminal_estimate(self):
        for W in range(7,25):
            for d in range(1,80):
                for pair_misses in range(d+1):
                    pair_hits=pair_misses
                    self.assertLessEqual(2*pair_hits+2*d,4*d)
                    self.assertLessEqual((4*d)//(W-6)*(W-6),4*d)

    def test_delayed_path(self):
        from math import comb
        for d in (20,40,100,200,400):
            budget=3*d-1-d//20
            n=3*d
            for j in range(0,d,2):
                k=d-j
                N=3*k+j
                # Each list is the live positive pools after a move,
                # after deleting fixed goods and fixed defectives.
                family=comb(N,k)
                for index,(rows,deleted,defects) in enumerate([
                        ((3,),0,0),((3,3),0,0),((2,2),2,0),
                        ((2,),3,1),((),4,2)],1):
                    at=j+(1 if index==1 else 2)
                    self.assertLessEqual(j//2+(index>=3),at-(at+19)//20)
                    coef=[1]
                    for size in rows:
                        out=[0]*(len(coef)+size)
                        for i,x in enumerate(coef):
                            for b in range(1,size+1):
                                out[i+b]+=x*comb(size,b)
                        coef=out
                    remain=N-deleted-sum(rows)
                    count=sum(x*comb(remain,k-defects-i)
                              for i,x in enumerate(coef) if i<=k-defects)
                    self.assertTrue(0<count<family)
                    self.assertLessEqual(max(count,family-count),2**(budget-5*(j//2)-index))
                    family=count
                self.assertEqual(family,comb(N-4,k-2))
