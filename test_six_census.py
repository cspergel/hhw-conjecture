"""Research tests for SIX_CENSUS.md."""
from itertools import combinations, permutations, product
from collections import defaultdict
from unittest import TestCase
from test_pair_six import forest
from test_sixth import shape
from test_forest_prefix import count, excluded, reduce_state


def key(n,edges,pairs):
    # Map pair vertices to the first labels.
    r = len(pairs)
    old = tuple(sorted(pairs))+tuple(sorted(set(range(n))-set(pairs)))
    def images():
        for a,b in product(permutations(range(r)),permutations(range(r,n))):
            p = dict(zip(old,a+b))
            yield tuple(sorted(tuple(sorted((p[i],p[j]))) for i,j in edges))
    return r,min(images())


def prefixes(overlap):
    for length in range(5):
        for e in combinations(list(combinations(range(5),2)),length):
            if ((0,1) in e)!=overlap or not forest(e):
                continue
            old = [x for x in e if 4 not in x]
            touch = {i for i,j in e if j==4}
            for early in [None,2,3]:
                if early is not None and sum(early in x and max(x)<=early for x in old)!=2:
                    continue
                for fifth in (False,True):
                    pairs = {early} if early is not None else set()
                    if fifth:
                        if not touch or any(touch|pairs <= set(x) for x in old):
                            continue
                        pairs.add(4)
                    if any(sum(i in x for x in e)>2 for i in pairs):
                        continue
                    yield key(5,e,pairs)


def roots(overlap):
    possible = defaultdict(set)
    for r,e in set(prefixes(overlap)):
        # The sixth test cannot take a private position from a saturated pair.
        available = [i for i in range(5) if i>=r or sum(i in x for x in e)<2]
        for width in range(len(available)+1):
            for touch in combinations(available,width):
                for pair in (False,True):
                    if pair and width>2:
                        continue
                    if not pair and not r:
                        continue
                    pairs = list(range(r))+([5] if pair else [])
                    graph = e+tuple((i,5) for i in touch)
                    hit = key(6,graph,pairs)
                    miss = None
                    if pair:
                        p = list(shape(5,e,set(range(r))|set(touch)))
                        for i in touch:
                            if i<r:
                                # Only the edge bit survives if there is a neighbor.
                                p[i] &= -p[i]
                        miss = reduce_state(tuple(p))
                    possible[hit].add(miss)
    return possible


def fails(n,p,d):
    answer = excluded(8,n,p,17,d)
    count.cache_clear()
    excluded.cache_clear()
    return answer


def sieve(depths):
    cores = [roots(False),roots(True)]
    for core in cores:
        for k in list(core):
            core[k] = {p for p in core[k] if not bad_path(p)}
            if not core[k] or cycle_cut(*k):
                del core[k]
    for d in depths:
        hits,misses = {},{}
        for core in cores:
            for k in list(core):
                r,e = k
                if k not in hits:
                    hits[k] = fails(26,shape(6,e,range(r)),d)
                if not hits[k]:
                    for p in core[k]:
                        if p is None:
                            break
                        if p not in misses:
                            misses[p] = fails(24,p,7 if d==6 else d)
                        if not misses[p]:
                            break
                    else:
                        del core[k]
                else:
                    del core[k]
        yield d,cores

def cycle_cut(r,e):
    # Two distinct perfect matchings or a 3/4/5-cycle containing all pairs.
    if sum(len(set().union(*matching))==6 for matching in combinations(e,3))>=2:
        return True
    for length in (3,4,5):
        for edges in combinations(e,length):
            vertices = set().union(*edges)
            if (set(range(r))<=vertices and len(vertices)==length
                and all(sum(v in edge for edge in edges)==2 for v in vertices)):
                return True
    return False


def bad_path(p):
    if p is None or sorted(x.bit_count() for x in p)!=[2,2,2,3,3]:
        return False
    edges = [(i,j) for i,j in combinations(range(5),2) if p[i]&p[j]]
    pairs = [i for i,x in enumerate(p) if x.bit_count()==2]
    return key(5,edges,pairs)==key(5,[(0,1),(1,2),(2,3),(3,4)],[0,1,4])



def totals(cores):
    return [tuple(sum(r==i for r,e in a) for i in (1,2,3))
            for a in cores+[set(cores[0])|set(cores[1])]]


def table():
    for d,cores in sieve([0,4,6]):
        print(d,totals(cores),flush=True)
    for r,e in sorted(set(cores[0])|set(cores[1])):
        print(r,''.join(str(i)+str(j) for i,j in e),'+' if (r,e) in cores[1] else '-')


class Census(TestCase):
    def test_generation(self):
        cores = [roots(False),roots(True)]
        self.assertEqual(totals(cores),[(114,83,23),(111,68,11),(114,83,23)])
        self.assertTrue(set(cores[1])<=set(cores[0]))
        _,cores = next(sieve([0]))
        self.assertEqual(totals(cores),[(43,57,16),(40,47,7),(43,57,16)])

    def test_restrictions(self):
        self.assertTrue(bad_path((17,3,38,76,136)))
        self.assertFalse(bad_path((17,3,38,76,392)))
        triangle = ((0,1),(1,2),(0,2))
        self.assertTrue(cycle_cut(3,triangle))
        self.assertFalse(cycle_cut(1,((1,2),(2,3),(1,3))))
        self.assertTrue(cycle_cut(2,((0,1),(1,2),(2,3),(3,4),(0,4))))
        self.assertTrue(cycle_cut(1,((0,1),(2,3),(3,4),(4,5),(2,5))))


if __name__ == '__main__':
    table()
