"""Checks for VERTICAL_FORESTS.md. Run without Python -O."""
from unittest import TestCase
from itertools import combinations
from test_ternary_runs import profiles, layer
from test_saving_grid import base, tile
from test_ternary_runs import paths


def model(d,n,C=1):
    if not d or n==d:
        return 0
    f,u=divmod(51*(n-d)-101*d,100)
    s=f-C
    if s==0 and u==99:
        s=1
    return min(base(d,n),n-1-s)

def check(D):
    if not __debug__:
        raise RuntimeError("Assertions required")
    count=0
    for d in range(1,D+1):
        for n in range(d+1,d+2*D+1):
            h=model(d,n)
            assert model(d,n+1)-h in (0,1),(d,n,0)
            if d+1<n:
                assert h<=model(d+1,n),(d,n,1)
                assert h<=max(1+model(d,n-2),2+model(d-1,n-1)),(d,n,2)
            if h<n-1:
                assert model(d-1,n-1)<=h-2,(d,n,3)
                assert model(d,n+2)<=h+1,(d,n,4)
            if n<=3*d and tile(model,d,3*d-n):
                count+=1
                assert not tile(model,d-1,3*d-n-2),(d,n,5)
    return count,max(paths(model,D).values())


def depth(n,d,pools):
    words=[w for w in layer(n,d) if all(w&p for p in pools)]
    assert words
    return profiles(words,n)((1<<len(words))-1)[0]


class Vertical(TestCase):
    def test_drift(self):
        self.assertEqual(check(520),(9,1))

    def test_contraction(self):
        # Cycle of length 2 means the same positive pair twice.
        # May include another positive clause on the outside.
        count=0
        for n in range(2,7):
            for m in range(2,n+1):
                c=(m+1)//2
                edges=[(1<<i)|(1<<((i+1)%m)) for i in range(m)]
                for j in range(n-m+1):
                    outside=[((1<<j)-1)<<m] if j else []
                    for d in range(c+bool(j),n):
                        lhs=depth(n,d,edges+outside)
                        rhs=depth(n-c,d-c,[p>>c for p in outside])
                        self.assertGreaterEqual(lhs,rhs+1+m%2)
                        count+=1
        print("cycle comparisons",count)

    def test_forest_choices(self):
        # All labeled triples on up to 8 labels, at most three tests.
        # Check that two distinct contacts in a component close a
        # cycle and that a miss with one per component leaves room
        # for disjoint positive pairs.
        n=8
        def forest(edges):
            comps=[{i} for i in range(n)]
            for e in edges:
                touched=[a for a in comps if a&e]
                if len(touched)!=len(e):
                    return None
                comps=[a for a in comps if not a&e]+[set.union(*touched)]
            return comps

        def can_pick(edges,used):
            if not edges:
                return True
            return any(can_pick(edges[1:],used|set(p))
                       for p in combinations(edges[0]-used,2))

        triples=[set(t) for t in combinations(range(n),3)]
        checked=0
        for edges in combinations(triples,3):
            comps=forest(edges)
            if not comps:
                continue
            for pair in combinations(range(n),2):
                q=set(pair)
                separated=all(len(q&a)<=1 for a in comps)
                self.assertEqual(forest(edges+(q,)) is not None,separated)
                if separated:
                    self.assertTrue(can_pick(edges,q))
                    checked+=1
        self.assertGreater(checked,0)
        print("disjoint pair selections",checked)
