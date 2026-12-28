"""Labeled local verification for FULL_PORTS.md. Integer price units."""
from itertools import combinations,product
from random import Random
from unittest import TestCase
from test_terminal_only import owners,ONE
from test_deep_cut import family, color
from test_exposed_arms import price
from test_joint_preparation import network


def costs(S,r):
    h,l=price(S,r,set())
    ports=set().union(*(c for c,t in S if len(c)==2))
    full=sum(len(c)==3 and c<=ports for c,t in S)
    return h+16000*full,l


def answers(S,Q):
    m=owners(S)
    shared=[x for x in sorted(Q) if len(m[x])==2]
    ports=set().union(*(c for c,t in S if len(c)==2))
    def remove(x):
        return [(c,t) for c,t in S if x not in c]
    if shared:
        for x in shared:
            yield remove(x),{x},set()
        selected=shared[:3]
        for a,b in combinations(selected,2):
            common=set(m[a])&set(m[b])
            if common:
                if any(len(S[i][0])==4 for x in selected for i in m[x]):
                    return
                j=min(common)
                if len(S[j][0])==3:
                    yield S[:j]+S[j+1:]+[({a,b},False)],set(),set()
                return
        out=S.copy()
        for x in selected:
            j=next((i for i in m[x] if len(S[i][0])==3 and S[i][0]-{x}<=ports),None)
            if j is None:
                return
            out[j]=(S[j][0]-{x},False)
        # At width >2 or with ignored extra shared positions use a hit.
        if any(len(c)==4 and c&set(selected) for c,t in out):
            return
        if len(Q)>=3:
            three=selected+sorted(Q-set(selected))[:3-len(selected)]
            yield out+[(set(three),False)],set(),set()
            return
        if len(selected)==1 and len(Q)==2 and not m[next(iter(Q-set(selected)))]:
            x,=selected
            pair=next((c for c,t in out if x in c and len(c)==2),None)
            if pair:
                y,=pair-{x}
                if len(m[y])==2 and all(len(S[i][0])==2 for i in m[y]):
                    for light in [False,True]:
                        new=[(c,t) for c,t in out if y not in c]
                        if light:
                            j=next(i for i,(c,t) in enumerate(new) if not t and
                                   len(c)==2 and any(d==c|{x} for d,h in S))
                            c=new[j][0]
                            if any(t and c&d for d,t in new):
                                continue
                            new[j]=(c,True)
                        yield new,{y},Q
        yield from answers(out,Q)
        return
    if len(Q)>=3:
        yield S+[(set(sorted(Q)[:3]),False)],set(),set()
        return
    if any(len(c)==4 and c&Q for c,t in S):
        out=[(c-{min(c-Q)} if len(c)==4 and c&Q else c,t) for c,t in S]
        yield from answers(out,Q)
        return
    if len(Q)==2:
        yield S+[(Q,False)],set(),set()
        if not Q&ports:
            yield S+[(Q,True)],set(),set()
        if any(Q<=c for c,t in S):
            yield [(c,t) for c,t in S if not Q<=c]+[(Q,False)],set(),set()
            return
    outside=Q&ports
    if outside:
        if len(Q)==1:
            x,=outside
            y,=S[m[x][0]][0]-{x}
            yield remove(y),{y},Q
        return
    # All remaining tested positions lie on private triples or are free.
    pairs=[c-Q for c,t in S if c&Q]
    keep=set().union(*pairs)
    other=[(c-{min(c-keep)} if len(c)==4 and c&keep else c,t)
           for c,t in S if not c&Q]
    for lights in product([False,True],repeat=len(pairs)):
        taken=set().union(*(c for c,t in other if t))
        for c,t in zip(pairs,lights):
            if t and taken&c:
                break
            if t:
                taken.update(c)
        else:
            yield other+list(zip(pairs,lights)),set(),Q


def verify(S,Q):
    if any(c<=Q for c,t in S):
        return
    lines={61150:[],61152:[]}
    for out,fixed,good in answers(S,Q):
        m=owners(out)
        assert not (fixed|good)&set(m)
        assert not fixed&good
        def hit(c):
            return fixed&c or any(d<=c for d,t in out)
        assert all(hit(c) for c,t in S)
        assert (good==Q) if good else hit(Q)
        live=[(c,t) for c,t in out if len(c)>2 or any(len(m[x])==2 for x in c)]
        b=len(out)-len(live)
        for B,ls in lines.items():
            r=ONE//2-B
            H,L=costs(live,r)
            h,l=costs(S,r)
            hi=(3*ONE-2*B)*(len(fixed)+b)+B*len(good)+H-h-ONE*(1+b)
            lo=ONE*(len(fixed)+len(good)-1)+L-l
            ls.append((1001*hi-lo,1000*lo))
    for ls in lines.values():
        assert any(max(a,b)<=0 for a,b in ls) or any(
            a<=0 and b>0 and c>0 and d<0 and a*d>=b*c
            for a,b in ls for c,d in ls),(S,Q,ls)


class FullPorts(TestCase):
    def test_special(self):
        # A private pair can create two full centers. Test as well
        # with each tested label shared with another two-port triple.
        for mask in range(4):
            cs=[{0,1,2},{3,4,5},{1,6},{2,7},{4,8},{5,9}]
            for x in [0,3]:
                if mask>>(x//3)&1:
                    y=20+2*x
                    cs.extend([{x,y,y+1},{y,y+2},{y+1,y+3}])
            pairs=[i for i,c in enumerate(cs) if len(c)==2]
            for ls in product([False,True],repeat=len(pairs)):
                marks=dict(zip(pairs,ls))
                S=[(c,marks.get(i,False)) for i,c in enumerate(cs)]
                for Q in [{0,3},{0,3,-1},{0,-1},{0,3,1}]:
                    verify(S,Q)

    def test_deep(self):
        for cs in family():
            for state in color(cs):
                verify(state,{0,-1})

    def test_random(self):
        rng=Random(326802)
        count=0
        for _ in range(80):
            cs,marks=network(rng)
            S=[(c,len(c)==2 and i in marks) for i,c in enumerate(cs) if rng.random()>.14]
            m=owners(S)
            S=[(c,t) for c,t in S if len(c)>2 or any(len(m[x])==2 for x in c)]
            labels=sorted(owners(S))+[-1,-2,-3]
            for Q in [[x] for x in labels]+[rng.sample(labels,n)
                    for n in (2,3,5) for _ in range(9)]:
                verify(S,set(Q))
                count+=1
        print("Full port queries",count)
