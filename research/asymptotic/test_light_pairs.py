"""Local checks for LIGHT_PAIRS.md with enumerated incidence patterns."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase

r,e = F(305,1000),F(23,1000)


def inventory(clauses,light,delta):
    """Recompute path premiums from actual positions, not local bounds."""
    for a,b in combinations(light,2):
        assert not clauses[a] & clauses[b]
    premium = e*sum(len(clauses[j])==3 for j in light)
    for i,c in enumerate(clauses):
        if len(c)==3 and not any(c&d for j,d in enumerate(clauses) if j!=i):
            assert i in light
        if i in light:
            assert len(c)<4
    owners = {}
    for i,c in enumerate(clauses):
        for x in c:
            owners.setdefault(x,[]).append(i)
            assert len(owners[x])<=2
    pairs = {i for i,c in enumerate(clauses) if len(c)==2}
    while pairs:
        seen = set()
        ends = []
        todo = [pairs.pop()]
        while todo:
            i = todo.pop()
            if i in seen:
                continue
            seen.add(i)
            for x in clauses[i]:
                other = [j for j in owners[x] if i!=j]
                if not other:
                    ends.append(None)
                    premium += r
                elif len(clauses[other[0]])==2:
                    todo.extend(other)
                else:
                    assert len(clauses[other[0]])==3
                    ends.extend(other)
        pairs -= seen
        if not ends:
            premium += delta
        else:
            assert len(ends)==2
            if ends[0] is not None and ends[0]==ends[1]:
                premium += r
    return len(clauses)+premium,len(clauses)-len(light)


def components():
    # 0 is private. Each of 1 and 2 can be private, a direct
    # intersection, an outside-leading arm, or an attached arm.
    for a,b in product(range(6),repeat=2):
        if not a+b:
            continue
        c = [{0,1,2}]
        for x,j in ((1,a),(2,b)):
            y = 10*x
            c.extend([[],[{x,y,y+1}],[{x,y,y+1,y+2}],[{x,y}],
                      [{x,y},{y,y+1,y+2}],
                      [{x,y},{y,y+1},{y+1,y+2,y+3}]][j])
        yield c
    for n in range(1,6):
        path = [1]+list(range(10,10+n-1))+[2]
        yield [{0,1,2}]+[{a,b} for a,b in zip(path,path[1:])]
    yield [{0,1,2},{1,2,3}]
    yield [{0,1,2},{1,2,3,4}]
    yield [{0,1,2},{1,3},{2,4},{3,4,5}]
    yield [{0,1,2},{1,3},{3,2,4}]
    yield [{0,1,2},{1,3,4,5},{3,6,7},{4,8,9},{5,10,11}]


def markings(c):
    for bits in product((0,1),repeat=len(c)):
        light = {j for j,x in enumerate(bits) if x}
        if all(len(c[j])<4 for j in light) and not any(
                c[a]&c[b] for a,b in combinations(light,2)):
            yield light


def shorten(c,light):
    result = [a.copy() for a in c]
    result[0].remove(0)
    for j,a in enumerate(result):
        if len(a)==4 and a & {1,2}:
            a.remove(max(a-{1,2}))
    marks = light-{0}
    if not any(result[j]&result[0] for j in marks):
        marks.add(0)
    for j,a in enumerate(result):
        if len(a)==3 and not any(a&b for k,b in enumerate(result) if k!=j):
            marks.add(j)
    return result,marks


class Light(TestCase):
    def test_shorten(self):
        count = 0
        for c in components():
            for light in markings(c):
                result,marks = shorten(c,light)
                for j,a in enumerate(c):
                    self.assertTrue(result[j]<=a)
                    self.assertNotIn(0,result[j])
                for b in (F(30575,100000),F(30576,100000)):
                    delta = 1-2*b
                    h,l = inventory(c,light,delta)
                    H,L = inventory(result,marks,delta)
                    self.assertLessEqual(H-h,r+e)
                    self.assertLessEqual(L,l)
                    self.assertLess(b-1+H-h,0)
                    self.assertLess(-delta+H-h+2*e,0)
                    if 0 in light:
                        self.assertIn(0,marks)
                        self.assertLessEqual(H-h,r)
                    elif 0 in marks:
                        # A released neighbor can also become white.
                        self.assertLessEqual(L,l-1)
                    else:
                        self.assertLessEqual(H-h,r)
                        self.assertLessEqual(1+L-l,1)
                count += 1
        self.assertGreater(count,200)

    def test_mixed_four(self):
        # The three releases all isolate different black triples.
        q = {40,41,42,43}
        leaves = [{j,2*j,2*j+1} for j in (41,42,43)]
        base = [{0,1,2},q]+leaves
        for drop in (41,42,43):
            after = [base[0],q-{drop}]+leaves+[{0,40}]
            h,l = inventory(base,{0},F(389,1000))
            H,L = inventory(after,{0,drop-39},F(389,1000))
            self.assertEqual((H-h-1,L-l-1),(e,-1))
        for bits in product((0,1),repeat=9):
            labels = [41,42,43,82,83,84,85,86,87]
            ones = {x for x,v in zip(labels,bits) if v}
            if all(ones&c for c in [q-{40}]+leaves):
                self.assertTrue(all(ones&c for c in [q]+leaves))

    def test_intervals(self):
        for b in (F(30575,100000),F(30576,100000)):
            delta = 1-2*b
            self.assertLess(r+3*e,delta)
            self.assertLess(r-delta/2,F(111,1000))
            self.assertLess(e,delta-r)
            for s in (0,e,delta-r,delta/2,r,delta,1):
                self.assertLessEqual(min(r-s,s-delta+r),r-delta/2)
                self.assertLessEqual(min(r-s,s-delta+max(e,delta-r)),0)
                self.assertLessEqual(min(e-s,2*s-delta+r+e),0)

    def test_old_repeat(self):
        before = [{0,1,2},{2,3,4,5}]
        after = [{1,2},{2,3,4}]
        h,l = inventory(before,set(),F(389,1000))
        H,L = inventory(after,{0},F(389,1000))
        self.assertEqual((H-h,L-l),(r,-1))
        self.assertEqual(2-1+L-l,0)
        self.assertLess(2*F(30576,100000)-1+H-h,0)

    def test_preparations(self):
        delta = F(389,1000)
        # x=0. The white center can be replaced by a light pair.
        arms = [{1,3},{2,4},{3,5,6},{4,7,8}]
        center = {0,1,2}
        for other in ([{0,9,10},{9,11,12}],
                      [{0,9},{9,10},{10,11,12}],
                      [{0,9},{9,10,11}]):
            before = [center]+arms+other
            after = [{1,2}]+arms+other
            h,l = inventory(before,{0},delta)
            H,L = inventory(after,{0},delta)
            self.assertEqual(L,l)
            self.assertEqual(H-h,(r if len(other[0])==2 else 0)-e)
            if len(other[0])==2:
                miss = [c for c in after if 9 not in c]
                marks = {0,len(miss)-1} if len(other)==3 else {0}
                H,L = inventory(miss,marks,delta)
                self.assertLess(2-F(30575,100000)+H-h,0)
                self.assertLessEqual(1+L-l,0)
                hit = after+[{0,13,14}]
                H,L = inventory(hit,{0},delta)
                self.assertEqual((H-h-1,L-l-1),(-e,0))
        q = {0,9,10,11}
        before = [center]+arms+[q,{9,12,13}]
        after = [center]+arms+[q-{0},{9,12,13}]
        self.assertEqual(inventory(before,set(),delta),inventory(after,set(),delta))
