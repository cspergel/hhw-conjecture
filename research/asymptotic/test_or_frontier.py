"""OR split tests for OR_FRONTIER.md."""
from functools import lru_cache
from itertools import combinations
from math import comb
from unittest import TestCase

from test_ternary_runs import layer


def prefix(k,g,pools,b,roots=False):
    """First impossible OR prefix length, or None for success."""
    n=k+g+len(pools)
    masks=[((1<<w)-1)<<sum(pools[:i]) for i,w in enumerate(pools)]
    words=[w for w in layer(n,k+len(pools)) if all(w&p for p in masks)]
    yes={sum(1<<i for i,w in enumerate(words) if w&q) for q in range(1,1<<n)}
    @lru_cache(None)
    def ok(f,t,l):
        size=f.bit_count()
        if size>1<<t:
            return False
        if l==0 or size<=1:
            return True
        m=1<<(t-1)
        lo=max(1,size-m)
        cuts={u for x in yes if lo<=(u:=f&x).bit_count()<=m and u!=f}
        for a in sorted(cuts,key=lambda y:abs(2*y.bit_count()-size)):
            z=a^f
            if z.bit_count()>a.bit_count():
                a,z=z,a
            if ok(a,t-1,l-1) and ok(z,t-1,l-1):
                return True
        return False
    f=(1<<len(words))-1
    if roots:
        result=set()
        for q in range(1,1<<n):
            hit=sum(1<<i for i,w in enumerate(words) if w&q)
            if ok(hit,b-1,b-1) and ok(f^hit,b-1,b-1):
                result.add((q.bit_count(),sum(bool(m&q) for m in masks)))
        return result
    # Monotone in l. Check the full depth first.
    if ok(f,b,b):
        return None
    low,high=-1,b
    while high-low>1:
        mid=(low+high)//2
        if ok(f,b,mid):
            low=mid
        else:
            high=mid
    return high


def triple_tree(b):
    """Map each input at maximal g to its list of actual queried pools."""
    B=1<<(b-2)
    y=B//3
    g=B+y
    X={0,1,2}
    Y=set(range(3,3+y))
    Z=list(range(3+y,g+2))
    inputs=[frozenset(w) for w in combinations(range(g+2),2) if X.intersection(w)]
    paths={w:[] for w in inputs}

    def split(F,Q):
        Q=frozenset(Q)
        for w in F:
            paths[w].append(Q)
        return [w for w in F if w&Q],[w for w in F if not w&Q]

    def single(F,labels):
        # Exactly one positive in these labels, rest determined.
        if len(F)<=1:
            return
        assert len(labels)>1
        mid=len(labels)//2
        left,right=split(F,labels[:mid])
        single(left,labels[:mid])
        single(right,labels[mid:])

    if b==2:
        # Each two-subset of three is identified by its missing label.
        a,_=split(inputs,{0})
        split(a,{1})
        return paths

    pos,neg=split(inputs,Y|{0})
    left,right=split(neg,{1})
    single(left,[2]+Z)
    single(right,Z)

    # Each block is indicated by its outside labels, except the last,
    # which holds the two core-only edges.
    blocks=[([a,Z[i]],a) for i,a in enumerate(sorted(Y))]
    rest=Z[y:]
    while len(rest)>2:
        blocks.append((rest[:4],None))
        rest=rest[4:]
    blocks.append((rest,None))
    assert len(blocks)==B//2

    def locate(F,blocks):
        if len(blocks)>1:
            mid=len(blocks)//2
            a,z=split(F,set().union(*(set(v) for v,_ in blocks[:mid])))
            locate(a,blocks[:mid])
            locate(z,blocks[mid:])
            return
        labels,col=blocks[0]
        if col is None:
            single(F,sorted({i for w in F for i in w if i!=0}))
        else:
            a,z=split(F,{1,labels[1]})
            split(a,{1})
            split(z,{2})
    locate(pos,blocks)
    return paths


class OrFrontier(TestCase):
    def test_triple(self):
        for b in range(2,11):
            paths=triple_tree(b)
            self.assertEqual(len(paths),3*((1<<b)//3))
            nodes={}
            for w,path in paths.items():
                self.assertLessEqual(len(path),b)
                hist=()
                for q in path:
                    self.assertEqual(nodes.setdefault(hist,q),q)
                    hist+=(bool(w&q),)
                self.assertNotIn(hist,nodes)
                nodes[hist]=w

    def test_one(self):
        for g in range(1,9):
            h=g.bit_length()
            for r in range(3,min(g+2,6)+1):
                tight=(r==3 and 3*g<=2**(h+1)) or (r==4 and g&(g-1)==0)
                self.assertEqual(prefix(1,g,(r,),h+1) is None,tight)
        self.assertEqual(prefix(1,4,(3,3),5),4)
        self.assertEqual(prefix(1,8,(3,3),6),1)

    def test_two(self):
        for g,levels in [(5,[1,4,7]),(6,[None,None,8])]:
            for pools,level in zip([(5,),(4,3),(3,3,3)],levels):
                self.assertEqual(prefix(2,g,pools,g+len(pools)),level)

    def test_projected(self):
        self.assertEqual(prefix(2,6,(3,3),8,roots=True),{(1,1),(2,0),(2,1)})
        self.assertEqual(prefix(1,6,(3,3,3),7),2)

    def test_barrier(self):
        # 2^(-15/8)+2^(-15/32) < 1 via strict rational bounds.
        self.assertLess(1000**8,2**15*273**8)
        self.assertLess(1000**32,2**15*723**32)
        for D in range(1,65):
            for G in range(1,65):
                self.assertLess(comb(D+G,D)**32,2**(15*(4*D+G)))
