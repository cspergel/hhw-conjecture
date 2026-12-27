"""Recompute both endpoint prices from scratch on small and random graphs."""
from itertools import combinations
from random import Random
from unittest import TestCase
from collections import Counter

def prices(edges):
    # Units of 1/280. Pair components counted using actual label incidence.
    pair=[e for e in edges if len(e)==2]
    triples=[e for e in edges if len(e)==3]
    assert len(pair)+len(triples)==len(edges)
    deg=Counter(v for e in edges for v in e)
    assert max(deg.values(),default=0)<=2
    short=long=loops=0
    while pair:
        group=[pair.pop()]
        nodes=set(group[0])
        for e in group:
            for f in pair.copy():
                if f&e:
                    pair.remove(f)
                    nodes.update(f)
                    group.append(f)
        if len(group)==1:short+=sum(deg[v]==1 for v in nodes)
        else:long+=sum(deg[v]==1 for v in nodes)
        if len(group)==2:
            ends=group[0]^group[1]
            if ends and any(ends<=t for t in triples):loops+=1
    return tuple(len(edges)*280+r*short+(r-e)*long+e*loops
                 for r,e in ((60,20),(56,21)))

def moves(edges,query):
    # Each candidate is (new constraints, goods, defectives, move).
    def hit(x):
        return [e for e in edges if x not in e],set(),{x},'hit'
    def miss(es):
        d=set()
        for e in es:
            if len(e-query)==1:d.update(e-query)
        return [e-query for e in es if not e&d],query,d,'miss'
    for e in edges:
        if len(e)==3 and len(e&query)==2:
            yield [f for f in edges if f!=e]+[e&query],set(),set(),'inside'
            return
    for x in query:
        if sum(x in e for e in edges)==2:yield hit(x)
    sel=set(sorted(query)[:3])
    es=edges.copy()
    prepared=set()
    for x in sel:
        inc=[e for e in es if x in e]
        if len(inc)<2:continue
        options=[e for e in inc if len(e)==3 and
                 all(any(len(f)==2 and y in f for f in es) for y in e-{x})]
        if not options:return
        t=options[0]
        es.remove(t)
        es.append(t-{x})
        if any(len(e)==2 for e in inc):prepared.add(x)
    if len(sel)==3:
        for x,y in combinations(sel,2):
            if {x,y}<=prepared and any(len(e)==len(f)==2 and x in e and y in f
                    and e&f for e in es for f in es):
                # Recompute on just these positions.
                for ne,g,d,k in moves(edges,frozenset((x,y))):
                    if not g:yield ne,g,d,'close'
                return
        yield es+[frozenset(sel)],set(),set(),'triple'
        return
    deg=Counter(v for e in es for v in e)
    ends={v for e in es if len(e)==2 for v in e if deg[v]==1}
    if len(sel)==2 and (all(deg[x] for x in sel) or (ends&sel and not prepared)):
        yield es+[frozenset(sel)],set(),set(),'pair'
    else:yield miss(es)

def check(edges,q,stats):
    if any(e<=q for e in edges):return
    old=prices(edges)
    if any(len(e)==2 and all(sum(x in f for f in edges)==1 for x in e) for e in edges):return
    for es,g,d,case in moves(edges,q):
        new=prices(es)
        if any(n+(840-2*b)*len(d)+b*len(g)>o+280 for b,o,n in zip((80,84),old,new)):continue
        # Implication of each positive follows by a subclause or fixed hit.
        assert not g&d and not any(e&(g|d) for e in es)
        assert all(e&d or any(f<=e for f in es) for e in edges)
        assert q<=g or q&d or any(f<=q for f in es)
        assert len(g)<=2
        stats[case]+=1
        return
    raise AssertionError((edges,q,old))

def families(n):
    pools=[frozenset(p) for k in (2,3) for p in combinations(range(n),k)]
    def gen(edges,rest):
        yield edges
        for i,e in enumerate(rest):
            if all(sum(x in f for f in edges)<2 for x in e):
                yield from gen(edges+[e],rest[i:])
    yield from gen([],pools)

class ChainCheck(TestCase):
    def test_small(self):
        stats=Counter()
        for es in families(4):
            for k in range(1,5):
                for q in combinations(range(4),k):check(es,frozenset(q),stats)
        print('small simultaneous price checks',dict(stats))

    def test_stress(self):
        rng=Random(7921)
        stats=Counter()
        # Explicit high exposure, return, and double preparation.
        for es in ([[0,1,2],[0,3],[3,1],[2,4]],
                   [[0,1,2],[0,3],[3,4],[1,5],[2,6]],
                   [[0,1,2],[0,3],[3,4],[1,5],[2,6],[4,7,8],[7,9],[8,10]]):
            for q in ((0,),(0,11),(0,4,11),(0,4),(0,1)):
                check(list(map(frozenset,es)),frozenset(q),stats)
        for _ in range(6000):
            es=[]
            n=rng.randrange(6,19)
            slots=list(range(n))*2
            rng.shuffle(slots)
            while len(slots)>=3:
                e=frozenset(slots.pop() for _ in range(rng.choice((2,2,3))))
                if len(e)>1:es.append(e)
            check(es,frozenset(rng.sample(range(n+2),rng.randrange(1,6))),stats)
        print('stress simultaneous price checks',dict(stats))
