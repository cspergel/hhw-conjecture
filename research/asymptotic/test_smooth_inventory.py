"""Exact arithmetic and local transitions for SMOOTH_INVENTORY.md.

Prices are in thousandths of a test. Each query gives one test.
The coefficient of B is retained until the end to preserve exact ties.
"""
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, permutations
from unittest import TestCase

# tag -> (high, low)
PRICE = dict(T=(1041,0), Q=(1000,1000), Y=(2000,1400), A=(3000,1000),
             Z=(3330,1000), D1=(2047,850), D2=(3067,1190), D3=(4067,2190),
             D4=(5067,3190), P2=(2182,590), P3=(3389,1440),
             P4=(4307,2440), P5=(5389,3440))
SHAPE = dict(T=(7,), Q=(15,), Y=(7,25), A=(7,56,12), Z=(7,9,18))
for j in range(2,6):
    SHAPE['P'+str(j)] = tuple(3<<i for i in range(j))
for j in range(1,5):
    SHAPE['D'+str(j)] = (7,)+tuple(12<<i for i in range(j))
SHAPE.update(X=(1,), P1=(3,))
BOUNDS = (Q(30575,100), Q(30576,100))  # 1000 B

def bits(m):
    return [1<<i for i in range(m.bit_length()) if m>>i&1]

def union(edges):
    m = 0
    for e in edges:
        m |= e
    return m

def minimal(edges):
    return tuple(sorted({e for e in edges if not any(a!=e and a&e==a for a in edges)}))

@lru_cache(None)
def classify(edges):
    if not edges:
        return ()
    if not edges[0]:
        return None
    group = edges[0]
    while True:
        new = union(e for e in edges if e&group)
        if new==group:
            break
        group = new
    rest = classify(tuple(e for e in edges if not group&e))
    if rest is None:
        return None
    component = {e for e in edges if group&e}
    for name, pattern in SHAPE.items():
        if len(pattern)!=len(component) or union(pattern).bit_count()!=group.bit_count():
            continue
        if sorted(a.bit_count() for a in pattern)!=sorted(a.bit_count() for a in component):
            continue
        for rename in permutations(bits(group)):
            if all(sum(rename[i] for i in range(len(rename)) if a>>i&1) in component
                   for a in pattern):
                return tuple(sorted((name,)+rest))
    return None

def actions(edges,query,miss=True):
    # Each hit uses a nonempty subset of the actual pool.
    for size in range(1,min(4,query.bit_count())+1):
        for sub in combinations(bits(query),size):
            after = classify(minimal(edges+(sum(sub),)))
            if after is not None:
                yield 0,after
    if miss:
        after = classify(minimal(tuple(e&~query for e in edges)))
        if after is not None:
            yield query.bit_count(),after

def line(before,move,bounds=BOUNDS):
    goods,after = move
    def difference(B):
        price = dict(PRICE, X=(3000-2*B,1000), P1=(2000-2*B,0))
        return (goods*B-1000+sum(price[k][0] for k in after)
                -sum(price[k][0] for k in before))
    low = (goods*1000-1000+sum(PRICE.get(k,(0,1000 if k=='X' else 0))[1] for k in after)
           -sum(PRICE[k][1] for k in before))
    return low,max(map(difference,bounds))

def covered(before,options):
    # For all z in [0,1], at least one line is nonpositive.
    left,right = Q(0),Q(1)
    for option in options:
        low,high = line(before,option)
        if max(low,high)<=0:
            return True
        if low<=0:
            left = max(left,Q(-low,high-low))
        if high<=0:
            right = min(right,Q(low,low-high))
    return left>=right

class Inventory(TestCase):
    def test_terminal(self):
        p = Q(190983,10**6)
        # (3-sqrt(5))/4 lies between p and p+.000001.
        self.assertGreater((3-4*p)**2,5)
        self.assertLess((3-4*(p+Q(1,10**6)))**2,5)
        self.assertLess((1-p)**4000*2**1223,1)
        self.assertGreater((1-p-Q(1,10**6))**12500*2**3822,1)
        for name,(high,low) in PRICE.items():
            e=SHAPE[name]
            n=union(e).bit_count()
            self.assertTrue(0<=low<=high<=1000*n)
            self.assertEqual(classify(minimal(e)),(name,))
            if name=='T':
                mu=Q(1270715,10**6)
                self.assertGreater(2*mu,(3-2*BOUNDS[0]/1000)*mu+
                                   BOUNDS[0]/1000*(3-mu)-Q(high,1000))
                continue
            mass=sum(p**a.bit_count()*(1-p)**(n-a.bit_count()) for a in range(1<<n)
                     if all(a&mask for mask in e))
            self.assertGreater(2**high*mass**1000,1,name)

    def test_free(self):
        for width in (1,3,4):
            self.assertTrue(covered((),actions((),(1<<width)-1,width<4)))
        # Pair miss and pair hit cost opposite affine lines.
        # Using separate upper bounds would lose their common root.
        for B in BOUNDS:
            miss=line((),(2,()),(B,))
            hit=line((),(0,('P1',)),(B,))
            self.assertEqual(miss,tuple(-x for x in hit))

    def test_singletons_and_fallback(self):
        hit_count=shared=0
        for name in PRICE:
            edges=SHAPE[name]
            for x in bits(union(edges)):
                self.assertTrue(covered((name,),actions(edges,x)),(name,x))
                hit,=actions(edges,x,False)
                low,high=line((name,),hit)
                self.assertLessEqual(low,0)
                self.assertLessEqual(high,836)
                hit_count+=1
                if sum(bool(x&e) for e in edges)==2:
                    self.assertLessEqual(high,0)
                    shared+=1
        print('singleton positions, shared positions',hit_count,shared)

    def test_fresh_contacts(self):
        for name in ('T','Q'):
            e=SHAPE[name]
            fresh=1<<union(e).bit_length()
            self.assertTrue(covered((name,),actions(e,1|fresh)))
            self.assertTrue(covered((name,),actions(e,3,False)))
            # For Q, strengthen to T containing the tested position.
            self.assertTrue(covered((name,),actions((7,),1|fresh|(fresh<<1),False)))
            for other in ('T','Q'):
                self.assertTrue(covered((name,other),[(0,('A',))]))

    def test_return(self):
        for name,positions in dict(Y=[2],D1=[1,8],D2=[16],D3=[32],D4=[64],
                                   P3=[1],P4=[1]).items():
            e=SHAPE[name]
            for pos in positions:
                q=pos|(1<<union(e).bit_length())
                self.assertTrue(covered((name,),actions(e,q)),(name,pos))

    def test_missing_case(self):
        # P2 leaf with a free label, compared only to this move list.
        opts=list(actions(SHAPE['P2'],9))
        self.assertFalse(covered(('P2',),opts))
        # z=3/4. Check positivity at both endpoints.
        for move in opts:
            for B in BOUNDS:
                lo,hi=line(('P2',),move,(B,))
                self.assertGreater(lo+3*hi,0)
