"""Finite checks for TERNARY_RUNS.md. Standard library only."""
from functools import lru_cache
from itertools import combinations, product
from math import comb
from unittest import TestCase


def layer(n,d):
    return [sum(1<<i for i in w) for w in combinations(range(n),d)]


def profiles(words, n):
    # Return height and best guaranteed miss count at that exact height.
    masks = {sum(1<<i for i,w in enumerate(words) if w&q)
             for q in range(1,1<<n)}
    @lru_cache(None)
    def visit(f):
        if f.bit_count()<=1:
            return 0,0
        best=(n+1,0)
        for hit in {f&m for m in masks}-{0,f}:
            a,i=visit(hit)
            b,j=visit(f^hit)
            v=i if a>b else j+1 if b>a else min(i,j+1)
            best=min(best,(1+max(a,b),-v))
        return best[0],-best[1]
    return visit


def profile(n,d):
    words=layer(n,d)
    return profiles(words,n)((1<<len(words))-1)

def fits(words,n,b):
    """Independent depth feasibility search, including all mixed tests."""
    masks={sum(1<<i for i,w in enumerate(words) if w&q)
           for q in range(1,1<<n)}
    @lru_cache(None)
    def ok(f,b):
        k=f.bit_count()
        if k<=1:
            return True
        if k>1<<b:
            return False
        for a in sorted({m&f for m in masks}-{0,f},
                        key=lambda a: abs(k-2*a.bit_count())):
            if max(a.bit_count(),k-a.bit_count())<=1<<(b-1):
                if ok(a,b-1) and ok(f^a,b-1):
                    return True
        return False
    return ok((1<<len(words))-1,b)


def paths(M,D):
    # Include exterior rows outside the triangle reached by vertical moves.
    best={}
    for d in range(D,1,-1):
        for n in range(d+2,d+2*D+1):
            if (d,n) not in best and n>3*d:
                continue
            q=best.get((d,n),0)
            t=M(d,n)
            if t!=M(d,n-1):
                continue
            if M(d-1,n-1)==t-2:
                dest=d-1,n-1
                best[dest]=max(best.get(dest,0),q)
            if n>=d+3 and M(d,n-2)==t and M(d-1,n-3)==t-2:
                dest=d-1,n-3
                best[dest]=max(best.get(dest,0),q+1)
    return best


def root_sizes(n,d,q,h):
    u=3**q
    for j in range(1,n-d+1):
        a=comb(n-j,d)
        z=comb(n,d)-a
        for p in range(q+1):
            free=2**p * 3**(q-p)
            cap=1<<(h-1+q)
            if max(u*z+(u-free)*a,free*a)<=cap:
                yield j,p


class Runs(TestCase):
    def test_split(self):
        self.assertEqual(list(root_sizes(7,2,1,5)),[])
        self.assertTrue(list(root_sizes(6,2,1,5)))
        self.assertTrue(list(root_sizes(9,3,1,8)))
        self.assertEqual(list(root_sizes(7,2,1,5)),[
            (j,p) for j in range(1,6) for p in range(2)
            if 31<=comb(7-j,2)*(3-p)<=32])

    def test_paths(self):
        from test_saving_grid import model, base
        def burst(d,n):
            g=n-d
            i,j=divmod(g,200)
            f=102*i+min(5,j)+max(0,j-5)//2
            return min(base(d,n),2*d+g-1-f+2)
        for M,expected in [(model,1),(burst,2)]:
            b=paths(M,320)
            self.assertEqual(max(b.values()),expected)
            for (d,n),q in b.items():
                self.assertLessEqual(comb(n,d)*3**q,1<<(M(d,n)+q))

    def test_small_families(self):
        n=3
        info=profiles(list(range(8)),n)
        count=0
        for f in range(1,256):
            h,c=info(f)
            ext=[w for w in range(8) if f>>w&1]
            for r in (3,4,5):
                words=[w|(1<<(n+i)) for w in ext for i in range(r)]
                if fits(words,n+r,h+1):
                    self.assertGreaterEqual(c,r-2)
                    count+=1
        self.assertGreater(count,0)
        print("tight product cases on three exterior labels",count)

    def test_merge(self):
        # For two ternaries take the union of a row and a column.
        star=[(1<<i)|(8<<j) for i,j in product(range(3),repeat=2)
              if i==0 or j==0]
        self.assertEqual(len(star),5)
        for r,s in product(range(2,12),repeat=2):
            self.assertEqual((r+s-1)-2,(r-2)+(s-2)+1)

def build(n,d):
    words=[sum(1<<i for i in c) for c in combinations(range(n),d)]
    probes=[]
    for v in range(n):
        probes.append(sum(1<<i for i,w in enumerate(words) if w>>v&1))
    allbits=(1<<len(words))-1
    @lru_cache(None)
    def solve(f,b):
        k=sum(x.bit_count() for x in f)
        if k<=1:return True
        if k>1<<b:return False
        # Generate all distinct exterior answer masks.
        u=f[0]|f[1]|f[2]
        cols=[x&u for x in probes if x&u and x&u!=u]
        pools={0}
        for x in set(cols):
            pools.update([y|x for y in pools if y|x!=u])
        # Within identical slices, test an initial segment of orientations.
        orient=[i for i in range(8) if not any(f[j]==0 and i>>j&1 for j in range(3)) and not any(f[j]==f[h] and i>>j&1 and not i>>h&1 for j in range(3) for h in range(j))]
        cuts=set()
        for p in pools:
            for a in orient:
                no=tuple(sorted((0 if a>>j&1 else x&~p for j,x in enumerate(f)),reverse=True))
                count=sum(x.bit_count() for x in no)
                if min(count,k-count)<1 or max(count,k-count)>1<<(b-1):continue
                yes=tuple(sorted((x if a>>j&1 else x&p for j,x in enumerate(f)),reverse=True))
                cuts.add((abs(k-2*count),yes,no))
        for _,yes,no in sorted(cuts):
            if solve(yes,b-1) and solve(no,b-1):return True
        return False
    return solve,allbits


class LayerChecks(TestCase):
    def test_examples(self):
        for n,d,h,tight in [(6,2,5,True),(7,2,5,False),(8,2,6,True),(9,3,8,True)]:
            ok,a=build(n,d)
            self.assertTrue(ok((a,0,0),h))
            self.assertFalse(ok((a,0,0),h-1))
            self.assertEqual(ok((a,a,a),h+1),tight)
            ok.cache_clear()
