# Exact M(d,n) by exhaustive search over all pools (memo up to item permutation), then every inequality in Section 5 of the paper.
import sys, itertools
sys.setrecursionlimit(10**6)
def canon(f, n):
    # cheap sound canonical form: refine items by degree signature, relabel; ties broken arbitrarily (only costs memo hits)
    deg=[sum(x>>i&1 for x in f) for i in range(n)]
    sig=[(deg[i],tuple(sorted(sum(1 for x in f if x>>i&1 and x>>j&1)*1000+deg[j] for j in range(n) if j!=i))) for i in range(n)]
    p=sorted(range(n),key=lambda i:sig[i],reverse=True)
    return tuple(sorted(sum(1<<k for k,i in enumerate(p) if x>>i&1) for x in f))
memo={}
def ok(f,h,n):
    if len(f)<=1: return True
    if h<=0 or len(f)>1<<h: return False
    lo,hi=memo.get(f,(0,99))
    if h>=hi: return True
    if h<lo: return False
    seen=set(); r=False; cap=1<<(h-1)
    for q in range(1,1<<n):
        a=[x for x in f if x&q]
        if not a or len(a)==len(f) or len(a)>cap or len(f)-len(a)>cap: continue
        t=tuple(a)
        if t in seen: continue
        seen.add(t); b=[x for x in f if not x&q]
        ca,cb=canon(a,n),canon(b,n)
        if (ca,cb) in seen: continue
        seen.add((ca,cb))
        if ok(ca,h-1,n) and ok(cb,h-1,n): r=True; break
    lo,hi=memo.get(f,(0,99)); memo[f]=(lo,min(hi,h)) if r else (max(lo,h+1),hi)
    return r
M={}
def solve(d,n):
    f=canon([sum(1<<i for i in c) for c in itertools.combinations(range(n),d)],n); h=0
    while not ok(f,h,n): h+=1
    M[d,n]=h; print(f"M({d},{n})={h} saving={n-1-h}",flush=True)
for n in range(1,14): M[0,n]=0; M[n,n]=0; 
for n in range(2,14): M[1,n]=(n-1).bit_length()
for n in range(3,9): 
    for d in range(2,n): solve(d,n); 
    memo.clear()
for d,n in [(2,9),(3,9),(2,10),(3,10),(2,11),(2,12),(2,13),(4,9),(4,10),(3,11),(4,11),(3,12),(4,12),(3,13),(4,13)]: solve(d,n)

# Every check below is applied wherever all the values it needs were computed.
from collections import Counter
c=Counter(); s=lambda d,n: n-1-M[d,n]
for (d,n),t in sorted(M.items()):
    if not 0<d<n: continue
    if n>=d+2 and (d,n-2) in M and (d-1,n-1) in M: assert t<=max(1+M[d,n-2],2+M[d-1,n-1]),(d,n); c['pair recurrence']+=1
    if (d,n+1) in M: assert M[d,n+1]<=1+t,(d,n); c['restoration']+=1
    if (d+1,n+1) in M: assert (M[d+1,n+1]<=n-1)==(t<=n-3),(d,n); c['step criterion']+=1
    if t<=n-2:
        if (d-1,n-1) in M: assert M[d-1,n-1]<=t-2,(d,n); c['downward transfer']+=1
        if (d,n+2) in M: assert M[d,n+2]<=t+1,(d,n); c['two more items']+=1
        if (d+1,n+3) in M: assert M[d+1,n+3]<=n+1,(d,n); c['Theorem 3']+=1
    if t<=n-3 and (d+1,n+3) in M: assert M[d+1,n+3]<=n,(d,n); c['Corollary 3']+=1
# N(d): needs every value from n=d+1 through the first failure.
N={}
for d in range(1,5):
    n=d+1
    while M[d,n]==n-1: n+=1
    N[d]=n-1
    assert all(M[d,k]<k-1 for k in range(n,14) if (d,k) in M)
for d in range(1,4):
    m=N[d]
    assert m+2<=N[d+1]<=m+3 and (N[d+1]==m+2)==(M[d,m+2]==m-1); c['cutoff bounds and criterion']+=1
# Endpoints and limits quoted in the paper.
assert M[2,3]==2 and M[2,2]==0 and M[3,5]==4
assert M[1,8]==3 and M[2,11]==7   # a saving of four becomes a saving of three
print('all checks hold',dict(c)); print('N',N)
