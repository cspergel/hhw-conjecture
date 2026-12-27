"""Recompute both endpoint prices after simultaneous shared answers."""
from collections import Counter, defaultdict
from itertools import combinations
from random import Random
from unittest import TestCase

# Integer units of 1/100000. Round a upward.
U, A, R, E = 100000, 238850, 30500, 2300


def index(state):
    owners = defaultdict(list)
    for j,clause in enumerate(state):
        for x in clause:
            owners[x].append(j)
    return owners


def evaluate(state, light):
    owners = index(state)
    marks = light.copy()
    ends = 0
    for x,js in owners.items():
        assert len(js)<=2
        if any(len(state[j])==2 for j in js):
            assert all(len(state[j])!=4 for j in js)
            ends += len(js)==1
    for i,c in enumerate(state):
        if len(c)==3 and all(len(owners[x])==1 for x in c):
            marks.add(i)
    assert all(len(state[j]) in (2,3) for j in marks)
    assert all(sum(j in marks for j in js)<=1 for js in owners.values())
    live = sum(bool(c) for c in state)
    h = U*live+R*ends+E*sum(len(state[j])==3 for j in marks)
    return h,U*(live-len(marks)),marks


def structural(state, light, x, y):
    """Return new clauses, marks, bookings and the geometric case."""
    owners = index(state)
    common = set(owners[x]) & set(owners[y])
    out = list(state)
    marks = light.copy()
    if any(len(state[j])==3 for j in common):
        j = next(j for j in common if len(state[j])==3)
        out[j] = {x,y}
        marks.discard(j)
        for k in set(owners[x]+owners[y]):
            if len(state[k])==4:
                out[k] = state[k]-{min(state[k]-{x,y})}
        return out,marks,0,'same T'
    if common:
        j, = common
        assert len(state[j])==4
        out[j] = set()
        for z in (x,y):
            k, = set(owners[z])-{j}
            assert len(state[k])==3
            out[k] = state[k]-{z}
        return out,marks,1,'same Q'
    for z in (x,y):
        js = owners[z]
        size = sorted(len(state[j]) for j in js)
        assert size in ([2,3],[3,3],[3,4])
        if 4 in size:
            j = next(j for j in js if len(state[j])==4)
        else:
            choices = [j for j in js if len(state[j])==3 and
                       all(len(owners[w])==2 and
                           all(len(state[t])!=4 for t in owners[w])
                           for w in state[j]-{z})]
            assert choices
            j = max(choices,key=lambda k:sum(len(state[t])==2
                    for w in state[k]-{z} for t in owners[w]))
        out[j] = state[j]-{z}
    return out+[{x,y}],marks,0,'distinct'


def trials(state,initial):
    owners = index(state)
    h,l,light = evaluate(state,initial)
    expensive = []
    for x,js in owners.items():
        if len(js)!=2:
            continue
        post = [c if x not in c else set() for c in state]
        H,L,_ = evaluate(post,light-set(js))
        assert L<=l
        # Ignoring immediate bookings only overestimates direct hit cost.
        if A-2*U+H-h+U>0:
            expensive.append(x)
    for x,y in combinations(expensive,2):
        if {x,y} in state:
            continue
        out,marks,b,kind = structural(state,light,x,y)
        H,L,_ = evaluate(out,marks)
        assert H-h+b*(A-U)<=U and L-l<=U
        witnesses = [c for c in out if c]
        if b:
            witnesses.append({x,y})
        assert all(any(w<=c for w in witnesses) for c in state+[{x,y}])
        if b:
            assert not any(c & {x,y} for c in out)
        yield kind


def network(rng):
    nc = rng.randrange(3,10)
    state = [set(range(3*i,3*i+3)) for i in range(nc)]
    unused = list(range(3*nc))
    rng.shuffle(unused)
    fresh = 3*nc
    while len(unused)>=2:
        x,y = unused.pop(),unused.pop()
        if x//3!=y//3 and rng.random()<.25:
            state[y//3].remove(y)
            state[y//3].add(x)
        elif rng.random()<.15:
            state.append({x,y,fresh,fresh+1})
            fresh += 2
        else:
            for _ in range(rng.randrange(3)):
                state.append({x,fresh})
                x = fresh
                fresh += 1
            state.append({x,y})
    light = set()
    occupied = set()
    for j,c in enumerate(state):
        if len(c)<4 and not occupied&c and rng.random()<.3:
            light.add(j)
            occupied.update(c)
    return state,light


class Joint(TestCase):
    def test_generated(self):
        rng = Random(727)
        total = Counter()
        for _ in range(400):
            total.update(trials(*network(rng)))
        self.assertGreater(total['distinct'],100)
        self.assertGreater(total['same T'],20)
        print('Generated joint cases',dict(total))

    def test_same_support(self):
        state = [{0,1,2,3},{0,4,5},{1,6,7},{2,8,9},{3,10,11},
                 {4,12},{5,13},{6,14},{7,15},{12,13,16},{14,15,17}]
        self.assertIn('same Q',list(trials(state,set())))
        # Suppressing the two triples closes a cycle of length four.
        other = state[:5]+[{4,6},{5,7}]
        self.assertIn('same Q',list(trials(other,set())))

    def test_mixed_exposures(self):
        # Each tested triple meets one arm and one ordinary leaf.
        state = [{0,1,2},{0,3,4},{1,5},{3,6},{2,7,8},{4,9,10},
                 {5,11,12},{6,13,14}]
        second = [{x+20 for x in c} for c in state]
        self.assertIn('distinct',list(trials(state+second,set())))
