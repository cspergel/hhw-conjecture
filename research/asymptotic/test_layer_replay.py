"""Finite checks for LAYER_REPLAY.md."""
from itertools import combinations
from math import comb
from random import Random
from unittest import TestCase


def subsets(universe):
    mask = universe
    while True:
        yield mask
        if not mask:
            return
        mask = (mask-1) & universe


def tree(words, mask, rng, nodes, prefix=()):
    if len(words) == 1:
        return [ (words[0], prefix) ]
    # Random splitting tests, including reuse of earlier labels.
    while True:
        q = rng.randrange(1, mask+1)
        yes = [x for x in words if x&q]
        no = [x for x in words if not x&q]
        if yes and no:
            break
    nodes[prefix] = q
    return (tree(no,mask,rng,nodes,prefix+(False,)) +
            tree(yes,mask,rng,nodes,prefix+(True,)))


def trace(word, nodes, force):
    out = ()
    while out in nodes:
        q = nodes[out]
        if len(out) in force:
            word &= ~q
        out += (bool(word&q),)
    return word, out


class Replay(TestCase):
    def test_subsets(self):
        for universe in range(256):
            self.assertEqual(sorted(subsets(universe)),
                             [x for x in range(256) if x & ~universe == 0])

    def test_injection(self):
        rng = Random(31)
        cases = 0
        for n in range(3,9):
            mask = (1<<n)-1
            for k in range(1,n):
                rows = [rng.randrange(1,mask+1) for _ in range(min(2,k))]
                allwords = [x for x in range(mask+1) if all(x&q for q in rows)]
                words = [x for x in allwords if x.bit_count()==k]
                nodes, seen = {}, set()
                for d,path in tree(words,mask,rng,nodes):
                    used = 0
                    fresh = {}
                    for i,hit in enumerate(path):
                        if not hit:
                            q = nodes[path[:i]]
                            fresh[i] = q & ~used
                            used |= q
                    for r in range(1,len(fresh)+1):
                        for idx in combinations(fresh,r):
                            for extra in subsets(sum(fresh[i] for i in idx)):
                                target = d | extra
                                self.assertIn(target,allwords)
                                self.assertNotIn((idx,target),seen)
                                seen.add((idx,target))
                                self.assertEqual(trace(target,nodes,idx),(d,path))
                                cases += 1
        self.assertGreater(cases,1000)

    def test_ratios(self):
        for n in range(2,6):
            for e in range(3):
                for rows in combinations(range(1,1<<n),e):
                    counts = [0]*(n+1)
                    for x in range(1<<n):
                        if all(x&q for q in rows):
                            counts[x.bit_count()] += 1
                    for k in range(e,n):
                        self.assertLessEqual((k+1-e)*counts[k+1],(n-k)*counts[k])

    def test_simultaneous(self):
        rng = Random(128)
        for d in range(1,4):
            n = 3*d
            a = [x for x in range(1<<n) if x.bit_count()==d]
            b = [x for x in range(1<<n) if x.bit_count()==d+1]
            for _ in range(6):
                nodes = {}
                leaves = tree(a,(1<<n)-1,rng,nodes)
                h = max(len(p) for _,p in leaves)
                surviving = 0
                for word,path in leaves:
                    old, other = a,b
                    used, widths = 0,[]
                    for i,hit in enumerate(path):
                        q = nodes[path[:i]]
                        if not hit:
                            widths.append((q&~used).bit_count())
                            used |= q
                        old = [x for x in old if bool(x&q)==hit]
                        other = [x for x in other if bool(x&q)==hit]
                        if len(other)>=2*len(old):
                            break
                        fixed = word
                        for x in old:
                            fixed &= x
                        g = 2*d-used.bit_count()
                        self.assertLessEqual(g,2*(d-fixed.bit_count())+1)
                    else:
                        w = 0
                        for r,value in enumerate(sorted(widths,reverse=True),1):
                            w += value
                            if 3**w >= 2**w*2*(d+1)*h*(2*d+1)*comb(h,r):
                                break
                        else:
                            surviving += 1
                self.assertGreaterEqual(2*(d+1)*surviving,len(a))
