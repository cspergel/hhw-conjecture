"""Labeled checks for EXPOSED_ARMS.md. Prices scaled by 200000."""
from itertools import combinations
from random import Random
from unittest import TestCase
import test_terminal_only as unit

ONE = unit.ONE


def arms(state):
    m = unit.owners(state)
    short, light = set(), set()
    for c,l in state:
        if len(c)!=2:
            continue
        for x in c:
            if any(len(state[i][0])==3 for i in m[x]):
                if l:
                    light.add(x)
                elif len(m[next(iter(c-{x}))])==1:
                    short.add(frozenset(c))
    return short,light


def price(state,r,debt):
    h,l = unit.price(state,r)
    short,light = arms(state)
    assert debt<=short
    return h+10400*(len(short)+len(light))-9000*len(debt),l


def moves(state,Q):
    m = unit.owners(state)
    shared = sorted(x for x in Q if len(m[x])==2)
    if not shared:
        for move in unit.answers(state,Q):
            yield move,False
            out,fixed,good,books = move
            if len(good)==2 and sum(not m[x] for x in Q)==1 and len(out) and len(out[-1][0])==2:
                marked = out[-1][0]
                if not any(l and c&marked for c,l in out[:-1]):
                    yield (out[:-1]+[(marked,True)],fixed,good,books),False
        return
    def ports(j,x):
        c = state[j][0]
        return len(c)==3 and all(any(len(state[i][0])==2 for i in m[y]) for y in c-{x})
    def fix(x):
        return [(c,l) for c,l in state if x not in c]
    for x in shared:
        yield (fix(x),{x},set(),[]),False
    if any(len(state[i][0])==4 for x in shared for i in m[x]):
        return
    xs = shared[:2]
    if len(xs)==2:
        common = set(m[xs[0]])&set(m[xs[1]])
        if common:
            j = min(common)
            if len(state[j][0])==3 and all(len(state[i][0])!=4 for x in xs for i in m[x]):
                yield (state[:j]+state[j+1:]+[(set(xs),False)],set(),set(),[]),False
            return
    out = list(state)
    for x in xs:
        j = next((j for j in m[x] if ports(j,x)),None)
        if j is None:
            return
        out[j] = (out[j][0]-{x},False)
    if len(xs)==2:
        yield (out+[(set(xs),False)],set(),set(),[]),False
        return
    x, = xs
    if len(Q)==2 and not m[next(iter(Q-{x}))] and any(len(state[i][0])==2 for i in m[x]):
        if unit.price(fix(x),1)[0]-unit.price(state,1)[0]==3-2*ONE:
            yield (fix(x),{x},set(),[]),True
    for move,_ in moves(out,Q):
        yield move,False


def verify(state,Q):
    if any(c<=Q for c,l in state):
        return
    short,_ = arms(state)
    for debt in (set(),short):
        lines = {61150:[],61152:[]}
        for (out,fixed,good,books),exception in moves(state,Q):
            m = unit.owners(out)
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
            assert not occupied & (fixed|good) and not fixed&good
            def hit(c):
                return bool(fixed&c) or any(a<=c for a,l in live) or any(a<=c for a in books)
            assert all(hit(c) for c,l in state)
            assert (Q==good) if good else hit(Q)
            now,_ = arms(live)
            new = (debt&now) | (now-short if exception else set())
            for b,ls in lines.items():
                r = ONE//2-b
                h,l = price(state,r,debt)
                H,L = price(live,r,new)
                p = len(books)
                d,g = len(fixed)+p,len(good)
                hi = (3*ONE-2*b)*d+b*g-ONE*(1+p)+H-h
                lo = ONE*(d+g-p-1)+L-l
                ls.append((1001*hi-lo,1000*lo))
        for ls in lines.values():
            if not any(max(x,y)<=0 for x,y in ls):
                assert any(x<=0 and y>0 and u>0 and v<0 and u*y<=x*v
                           for x,y in ls for u,v in ls),(state,Q,debt,ls)


class Exposure(TestCase):
    def test_random(self):
        from test_joint_preparation import network
        rng = Random(58231)
        count = 0
        for _ in range(80):
            cs,marks = network(rng)
            state = [(c,len(c)==2 and i in marks) for i,c in enumerate(cs)]
            labels = sorted(unit.owners(state))+[-1,-2,-3]
            for Q in [[x] for x in labels]+[rng.sample(labels,n)
                      for n in (2,3,5) for _ in range(10)]:
                verify(state,set(Q))
                count += 1
        print('Exposure queries',count)

    def test_cut(self):
        cs = [{0,1,2},{0,3},{3,4},{1,5},{2,6},{4,7,8},{5,9,10},{6,11,12}]
        for mark in [None,1,2,3,4]:
            state = [(c,i==mark) for i,c in enumerate(cs)]
            for width in [1,2,3]:
                for Q in combinations(range(-1,13),width):
                    verify(state,set(Q))

    def test_history(self):
        from math import sqrt,ceil
        p = (3-sqrt(5))/4
        for scale in [1,10,100]:
            l = 5997000*scale-1
            k = 1999000*scale-1
            h = ceil((k-p*l-1000)/(1.270715-3*p))
            self.assertTrue(1200000*scale<h<1250000*scale)
            self.assertGreater(l-1000*scale,3*h)
            self.assertTrue(999<k-p*l-h*(1.270715-3*p)<=1000)
