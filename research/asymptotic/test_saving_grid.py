"""Exact finite checks for SAVING_GRID.md, using only the standard library."""
from functools import lru_cache
from itertools import product
from math import comb
from unittest import TestCase


def base(d,n):
    if not d or d==n:
        return 0
    if d==1:
        return (n-1).bit_length()
    return min(n-1, 2*d+(n-d)//2-1)


def model(d,n):
    if not d or d==n:
        return 0
    g=n-d
    return min(base(d,n),2*d+g-1-(51*g//100)+1)


def saving(M,d,c):
    n=3*d-c
    return n-1-M(d,n) if n>d else 0


def tile(M,d,c):
    n=3*d-c
    if d<2 or n<d+3:
        return False
    t=M(d,n)
    return all(M(d,n-i)==t and M(d-1,n-i-1)==t-2 for i in range(3))


def solve(n,d):
    # Fresh decision search on all assignments, with pools as bit masks.
    inputs=[x for x in range(1<<n) if x.bit_count()==d]
    hits=[sum(1<<i for i,x in enumerate(inputs) if x&q) for q in range(1<<n)]
    @lru_cache(None)
    def ok(F,b):
        if F.bit_count()<=1:
            return True
        if F.bit_count()>1<<b:
            return False
        for h in hits:
            a=F&h
            if a and a!=F and ok(a,b-1) and ok(F^a,b-1):
                return True
        return False
    full=(1<<len(inputs))-1
    depth=next(b for b in range(n) if ok(full,b))
    roots=[q for q,h in enumerate(hits) if ok(h,depth-1) and ok(full^h,depth-1)]
    return depth,roots


class Grid(TestCase):
    def test_local(self):
        seen=0
        for a,b,c,x,y,z in product(range(7),repeat=6):
            if b>a+1 or c>b+1 or y>x+1 or z>y+1:
                continue
            if (a and x<=a) or (c and z<=c):
                continue
            change=max(0,c-1)-max(0,x-1)
            self.assertLessEqual(change,1)
            self.assertEqual(change==1, b==a+1 and c==b+1 and
                             (x,y,z)==(a+1,b+1,c+1))
            seen+=change==1
        self.assertGreater(seen,0)

    def test_exact_small(self):
        data={}
        for n in range(2,8):
            for d in range(1,n):
                t,roots=solve(n,d)
                data[d,n]=t
                self.assertEqual(t,model(d,n))
                self.assertTrue(roots)
                if n>=d+3:
                    self.assertEqual(all(q.bit_count()>=3 for q in roots),
                                     t==data[d,n-2])

    def test_graft(self):
        self.assertLess(4**100,3**100*2**49)
        for d in range(1,321):
            for g in range(1,2*d+8):
                n=g+d
                t=model(d,n)
                self.assertTrue(0<=t<=n-1)
                self.assertLessEqual(comb(n,d),1<<t)
                self.assertIn(model(d,n+1)-t,(0,1))
                if g>1:
                    self.assertLessEqual(t,model(d+1,n))
                    self.assertLessEqual(t,max(1+model(d,n-2),2+model(d-1,n-1)))
                if t<n-1:
                    self.assertLessEqual(model(d-1,n-1),t-2)
                    self.assertLessEqual(model(d,n+2),t+1)
                self.assertEqual(model(d+1,n+1)<=n-1,t<=n-3)
                if n>3*d:
                    self.assertLess(t,n-1)

    def test_area(self):
        total=0
        drops=0
        for d in range(1,321):
            a=0
            area=0
            for c in range(2*d):
                s=saving(model,d,c)
                h=max(s-1,0)
                delta=h-max(saving(model,d-1,c)-1,0)
                marked=tile(model,d,c)
                self.assertEqual(delta==1,marked)
                self.assertLessEqual(delta,1)
                total+=marked
                drops+=max(-delta,0)
                area+=h
                a+=s>0
            self.assertEqual(total,area+drops)
            self.assertGreaterEqual(area,max(a-1,0)**2//4)
            self.assertLessEqual(total,d*a)
        self.assertGreater(total,0)
        print("artificial grid, D=320: tiles",total,"final shortfall",a)

    def test_ternary(self):
        # Uniform one-hot exterior with or without a separate ternary.
        for n in range(1,7):
            labels = range(n+3)
            data = [(1<<i)|(1<<j) for i in range(n) for j in range(n,n+3)]
            hit = [sum(1<<i for i,x in enumerate(data) if x&q)
                   for q in range(1,1<<len(labels))]
            @lru_cache(None)
            def ok(F,b):
                if F.bit_count()<=1:
                    return True
                if F.bit_count()>1<<b:
                    return False
                for h in hit:
                    a=F&h
                    if a and a!=F and ok(a,b-1) and ok(F^a,b-1):
                        return True
                return False
            cap=(n-1).bit_length()+1
            self.assertEqual(ok((1<<len(data))-1,cap),n==5)
