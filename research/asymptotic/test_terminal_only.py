"""Independent labeled checks of the unit triple policy."""
from collections import defaultdict
from itertools import combinations
from random import Random
from unittest import TestCase

# Scaled endpoint bounds. Both r and a are derived from the same B.
ONE = 200000


def owners(state):
    m = defaultdict(list)
    for i,(c,light) in enumerate(state):
        assert len(c) in (2,3,4) and (not light or len(c)==2)
        for x in c:
            m[x].append(i)
    for js in m.values():
        assert len(js)<=2 and sum(state[i][1] for i in js)<=1
        assert {len(state[i][0]) for i in js}!={2,4}
    return m


def price(state,r):
    m = owners(state)
    ends = sum(len(js)==1 and len(state[js[0]][0])==2 for js in m.values())
    return ONE*len(state)+ends*r,ONE*sum(not light for c,light in state)


def answers(state,query):
    """Generate the menu on actual sets. No coloring of isolated triples."""
    if any(c<=query for c,_ in state):
        return
    m = owners(state)
    def fix(x):
        return [(c,l) for c,l in state if x not in c]
    shared = [x for x in sorted(query) if len(m[x])==2]
    for x in shared:
        yield fix(x),{x},set(),[]
    if shared:
        out = list(state)
        for x in shared[:2]:
            if not all(len(state[j][0])==3 and all(
                    any(len(state[k][0])==2 for k in m[y])
                    for y in state[j][0]-{x}) for j in m[x]):
                return
            j = m[x][0]
            out[j] = (out[j][0]-{x},False)
        if len(shared)>1:
            yield out+[(set(shared[:2]),False)],set(),set(),[]
        else:
            yield from answers(out,query)
        return
    if len(query)>=3:
        yield state+[(set(sorted(query)[:3]),False)],set(),set(),[]
        return
    free = {x for x in query if not m[x]}
    active = query-free
    if not active:
        yield state,set(),query,[]
        if len(query)==2:
            yield state,set(),set(),[query]
        return
    x = min(active)
    j = m[x][0]
    c = state[j][0]
    if len(query)==2 and query<=c:
        yield fix(x),set(),set(),[query]
        return
    if len(query)==2 and not free:
        out = []
        for d,l in state:
            if len(d)==4 and d&query:
                d = d-{min(d-query)}
            out.append((d,l))
        yield out+[(query,False)],set(),set(),[]
        return
    if len(c)==2:
        if free:
            yield state+[(query,False)],set(),set(),[]
        else:
            y, = c-{x}
            yield fix(y),{y},query,[]
        return
    if len(c)==4:
        if free:
            yield fix(x),{x},set(),[]
        yield fix(x)+[(c-{x},False)],set(),query,[]
        return
    if free:
        yield state+[(query,True)],set(),set(),[]
    residual = c-{x}
    out = []
    for d,l in fix(x):
        if len(d)==4 and d&residual:
            d = d-{min(d-residual)}
        out.append((d,l))
    yield out+[(residual,False)],set(),query,[]


def check(state,query):
    if any(c<=query for c,_ in state):
        return
    menu = []
    for out,fixed,good,books in answers(state,query):
        m = owners(out)
        live = []
        for c,l in out:
            if len(c)==2 and all(len(m[x])==1 for x in c):
                books = books+[c]
            else:
                live.append((c,l))
        occupied = set().union(*(c for c,l in live))
        for pair in books:
            assert len(pair)==2 and pair.isdisjoint(occupied)
            occupied.update(pair)
        assert fixed.isdisjoint(good) and not occupied & (fixed|good)
        def positive(c):
            return bool(fixed&c) or any(a<=c for a,l in live) or any(a<=c for a in books)
        assert all(positive(c) for c,l in state)
        assert (good==query) if good else positive(query)
        menu.append((live,len(fixed)+len(books),len(good),len(books)))
    for b in (61150,61152):
        r = ONE//2-b
        h,l = price(state,r)
        lines = []
        for live,d,g,p in menu:
            H,L = price(live,r)
            lines.append(((3*ONE-2*b)*d+b*g-ONE*(1+p)+H-h,
                          ONE*(d+g-p-1)+L-l))
        # Change endpoints to z=1.005 and z=0, including bookings.
        lines = [(201*h-ell,200*ell) for h,ell in lines]
        if not any(max(x,y)<=0 for x,y in lines):
            assert any(x<=0 and y>0 and u>0 and v<0 and u*y<=x*v
                       for x,y in lines for u,v in lines),(state,query,lines)


class TerminalOnly(TestCase):
    def test_networks(self):
        from test_joint_preparation import network
        rng = Random(3247)
        count = 0
        for _ in range(55):
            clauses,marks = network(rng)
            state = [(c,len(c)==2 and i in marks) for i,c in enumerate(clauses)]
            labels = sorted(owners(state))+[-1,-2,-3]
            for query in [[x] for x in labels]+[rng.sample(labels,n)
                          for n in (2,3,5) for _ in range(10)]:
                check(state,set(query))
                count += 1
        print('Generated unit-price queries',count)

    def test_shortening(self):
        from test_light_pairs import components
        for cs in components():
            for pair in [None]+[i for i,c in enumerate(cs) if len(c)==2]:
                state = [(c,i==pair) for i,c in enumerate(cs)]
                check(state,{0})
                check(state,{0,-1})

    def test_special(self):
        for cs in [
            [{0,1,2}],
            [{0,1,2,3}],
            [{0,1,2},{0,3,4},{1,3},{2,4}],
            [{0,1,2},{0,3,4},{1,6},{2,7},{3,8},{4,9},
             {6,7,10},{8,9,11}],
            [{0,1,2},{0,3,4},{1,3},{2,4},
             {5,6,7},{5,8,9},{6,8},{7,9}],
            [{0,1},{1,2},{2,3}],
        ]:
            state = [(c,False) for c in cs]
            labels = sorted(owners(state))+[-1,-2,-3]
            for n in (1,2,3):
                for query in combinations(labels,n):
                    check(state,set(query))
