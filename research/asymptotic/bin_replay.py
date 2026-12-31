"""Construct and replay searches for one or two occupied bins."""
from itertools import combinations, chain
from functools import lru_cache
from test_two_base import clean

@lru_cache(1000)
def splits(d,P):
    sig=[s for s,n in P for _ in range(n)]
    want=(1<<max(sig).bit_length())-1
    masks=[0]*len(sig)
    z=0
    for combo in chain(combinations(range(len(sig)),d),combinations(range(len(sig)),d-1)):
        u=0
        for x in combo:u|=sig[x]
        if u!=want:continue
        for x in combo:masks[x]|=1<<z
        z+=1
    pos=0
    cuts={0:()}
    for s,n in P:
        prev=cuts
        cuts={}
        col=0
        for i in range(n+1):
            if i:col|=masks[pos+i-1]
            for a,q in prev.items():
                cuts.setdefault(a|col,q+(i,))
        pos+=n
    return z,sorted((abs(z-2*v.bit_count()),z-v.bit_count(),q) for v,q in cuts.items() if v and v.bit_count()!=z)

@lru_cache(60000)
def can(d,P,b):
    if not d or sum(n for s,n in P)<=b:return True
    if can.cache_info().misses>100000:raise RuntimeError
    if not P:return True
    z,options=splits(d,P)
    if z>1<<b:return False
    if z<=1:return True
    r=max(s for s,n in P).bit_length()
    for _,a,Q in options:
        if max(a,z-a)>1<<(b-1):break
        miss=tuple((s,n-v) for (s,n),v in zip(P,Q) if v<n)
        if a*2>=z and not can(*clean(d,miss,r),b-1):continue
        hit=miss+tuple((s|(1<<r),x) for (s,n),x in zip(P,Q) if x)
        if not can(*clean(d,hit,r+1),b-1):continue
        if a*2>=z or can(*clean(d,miss,r),b-1):return Q
    return False


def verify(n,b):
    def replay(words,groups,h):
        if len(words)<=1:return
        assert h>0
        # Reconstruct the antichain on the original labels.
        rows=[]
        for R in sorted(groups,key=len):
            if not any(A<=R for A in rows):rows.append(R)
        fixed=set.union(set(),*(R for R in rows if len(R)==1))
        rows=[R for R in rows if len(R)>1]
        live=set.union(set(),*words)-fixed
        cells={}
        for i in sorted(live):
            sig=sum(1<<j for j,R in enumerate(rows) if i in R)
            cells.setdefault(sig,[]).append(i)
        P=tuple(sorted((sig,len(C)) for sig,C in cells.items()))
        if len(live)<=h:
            assert len({frozenset(w & live) for w in words})==len(words)
            return
        Q=can(2-len(fixed),P,h)
        assert isinstance(Q,tuple)
        pool={i for (sig,_),v in zip(P,Q) for i in cells[sig][:v]}
        yes=[w for w in words if w & pool]
        no=[w for w in words if not w & pool]
        assert yes and no
        replay(yes,rows+[pool]+[{i} for i in fixed],h-1)
        replay(no,[R-pool for R in groups],h-1)
    words=[set(c) for k in (1,2) for c in combinations(range(n),k)]
    replay(words,[],b)
    return len(words)
