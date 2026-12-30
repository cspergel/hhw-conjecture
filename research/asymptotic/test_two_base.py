"""Finite checks for TWO_BASE.md. Run python -B -m unittest test_two_base."""
from itertools import combinations
from functools import lru_cache
from math import comb
from unittest import TestCase


def direct(n,B,b,levels):
    groups=[]
    t=0
    for w in B:
        groups.append(tuple(range(t,t+w)))
        t+=w
    groups.append(tuple(range(t,n+len(B))))
    words=[c for c in combinations(range(n+len(B)),2+len(B))
           if all(set(c).intersection(p) for p in groups[:-1])]
    masks=[sum(1<<i for i,c in enumerate(words) if v in c) for v in range(n+len(B))]
    memo={}
    def dfs(f,h,l,G):
        z=f.bit_count()
        if z>1<<h:return False
        if z<=1 or l==0:return True
        if (f,h) in memo:return memo[f,h]
        m=1<<(h-1)
        cuts={0:()}
        for group in G:
            prev=cuts
            cuts={}
            a=0
            for i in range(len(group)+1):
                if i:a|=f&masks[group[i-1]]
                if a.bit_count()>m:break
                for s,R in prev.items():
                    if (s|a).bit_count()<=m:cuts.setdefault(s|a,R+tuple(g for g in (group[:i],group[i:]) if g))
        for yes in sorted(cuts,key=lambda y:abs(2*y.bit_count()-z)):
            no=f^yes
            if not yes or not no or no.bit_count()>m:continue
            G2=cuts[yes]
            if yes.bit_count()<no.bit_count():yes,no=no,yes
            if dfs(yes,h-1,l-1,G2) and dfs(no,h-1,l-1,G2):
                memo[f,h]=True
                return True
        memo[f,h]=False
        return False
    out=dfs((1<<len(words))-1,b,levels,[g for g in groups if g])
    return out

@lru_cache(200000)
def count(d,P):
    # P is histogram of membership patterns incl zero
    x=max((s for s,n in P),default=0).bit_length()
    return sum((-1)**j.bit_count()*comb(sum(n for s,n in P if not s&j),d)
               for j in range(1<<x))

def clean(d,P,r):
    # assemble antichain from signatures
    rows=[(sum(1<<i for i,(s,_) in enumerate(P) if s>>j&1),j) for j in range(r)]
    if any(not v for v,j in rows):raise ValueError("infeasible branch")
    R=[]
    for v,j in sorted(rows,key=lambda t:(t[0].bit_count(),t[0])):
        if any(w&v==w for w,i in R):continue
        R.append((v,j))
    fixed={v.bit_length()-1 for v,j in R if v.bit_count()==1 and P[v.bit_length()-1][1]==1}
    R=[(v,j) for v,j in R if not any(v>>i&1 for i in fixed)]
    R.sort(key=lambda t:(sum(n for s,n in P if s>>t[1]&1),t[1]))
    G={}
    for i,(s,n) in enumerate(P):
        if i in fixed:continue
        a=sum(1<<k for k,(v,j) in enumerate(R) if s>>j&1)
        G[a]=G.get(a,0)+n
    return d-len(fixed),tuple(sorted(G.items()))

@lru_cache(10000)
def splits(d,P):
    sig=[s for s,n in P for _ in range(n)]
    want=(1<<max(sig).bit_length())-1
    masks=[0]*len(sig)
    z=0
    for combo in combinations(range(len(sig)),d):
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
def can(d,P,b,l):
    if sum(n for s,n in P)-1<=b:return True
    if l==0:return count(d,P)<=1<<b
    z,options=splits(d,P)
    if z>1<<b:return False
    if z<=1:return True
    r=max(s for s,n in P).bit_length()
    for _,a,Q in options:
        if max(a,z-a)>1<<(b-1):break
        miss=tuple((s,n-v) for (s,n),v in zip(P,Q) if v<n)
        if a*2>=z and not can(*clean(d,miss,r),b-1,l-1):continue
        hit=miss+tuple((s|(1<<r),x) for (s,n),x in zip(P,Q) if x)
        if not can(*clean(d,hit,r+1),b-1,l-1):continue
        if a*2>=z or can(*clean(d,miss,r),b-1,l-1):return True
    return False

def start(n,B):
    f=n+len(B)-sum(B)
    return 2+len(B),tuple([(0,f)]*bool(f)+[(1<<i,x) for i,x in enumerate(B)])

# Rows are (ordinary population, initial pools, prefix depth).
# The proposed height is the ordinary upper bound plus the pool count.
NEGATIVE=[
 (7,(5,),1),(7,(4,3),4),(7,(3,3,3),7),
 (8,(7,),6),(8,(5,3),7),(8,(4,4),5),(8,(3,3,3),8),
 (9,(5,),4),(9,(4,3),5),(9,(3,3,3),3),
 (11,(7,),5),(11,(5,3),6),(11,(4,4),6),(11,(3,3,3),9),
 (12,(5,),5),(12,(4,3),1),(12,(3,3,3),1),
 (16,(5,),6),(16,(4,3),1),(22,(5,),7),(31,(5,),1)]
CAP=[2,2,3,4,5,7,10,15,21,30,42]


def upper(n):
    return next(i for i,x in enumerate(CAP) if n<=x)


class Checks(TestCase):
    def check_both(self,n,B,b,l,expected):
        self.assertEqual(can(*start(n,B),b,l),expected,(n,B,b,l))
        self.assertEqual(direct(n,B,b,l),expected,(n,B,b,l))

    def test_witnesses(self):
        for n,B in [(15,()),(21,()),(8,(6,)),(8,(4,3)),(11,(6,)),(11,(4,3))]:
            b=upper(n)+len(B)
            self.check_both(n,B,b,b,True)
        for n,l in [(6,1),(8,2),(11,3)]:
            self.check_both(n,(),upper(n)-1,l,False)

    def test_exclusions(self):
        need=set()
        for n in range(7,43):
            bad=[(5,),(4,3),(3,3,3)]
            if n in (8,11):
                bad=[(7,),(5,3),(4,4),(3,3,3)]
            for B in bad:
                if count(*start(n,B))<=1<<(upper(n)+len(B)):
                    need.add((n,B))
        self.assertEqual(need,{(n,B) for n,B,l in NEGATIVE})
        for n,B,l in NEGATIVE:
            self.check_both(n,B,upper(n)+len(B),l,False)

    def test_polynomials(self):
        for n in range(6,100):
            for b,base,first,second in [((5,),35,20,5),((4,3),64,42,12),
                                         ((3,3,3),108,81,27)]:
                self.assertEqual(count(*start(n,b)),base+first*(n-6)+second*comb(n-6,2))
        for n in range(2,43):
            self.assertLessEqual(55*(1<<upper(n)),128*comb(n,2))

    def test_products(self):
        # A miss is exactly membership in an arbitrary rectangle.
        def rectangle(S,b,I,J):
            inside={(i,j) for i,j in S if i in I and j in J}
            outside=S-inside
            self.assertLessEqual(max(len(inside),len(outside)),1<<(b-1))
            return inside,outside

        def power(S,b):
            if len(S)<=1:
                return
            X=sorted({i for i,j in S})
            Y=sorted({j for i,j in S})
            if len(X)>1:
                X=X[:len(X)//2]
            else:
                Y=Y[:len(Y)//2]
            for child in rectangle(S,b,X,Y):
                power(child,b-1)

        grid={(i,j) for i in range(9) for j in range(7)}
        A,B=rectangle(grid,6,range(8),range(3,7))
        power(A,5)
        C,D=rectangle(B,5,[0,1,2,3,8],range(4))
        for S,I in [(C,range(4)),(D,range(4,8))]:
            X,Y=rectangle(S,4,I,range(2))
            power(X,3)
            for Z in rectangle(Y,3,I,range(7)):
                power(Z,2)

        def triple(rows,b):
            if not rows:
                return
            if b==2:
                self.assertEqual(len(rows),1)
                return
            L=1<<(b-2)
            A=rows[:L]
            B=rows[L:]
            S={(i,j) for i in rows for j in range(3)}
            U,V=rectangle(S,b,A,[0,1])
            power(U,b-1)
            X,Y=rectangle(V,b-1,A,[0,1,2])
            power(X,b-2)
            self.assertEqual(Y,{(i,j) for i in B for j in range(3)})
            triple(B,b-2)
        triple(list(range(21)),6)
        triple(list(range(9)),5)

    def test_scaling(self):
        # Check both chunk schedules and the recursive budgets.
        C=CAP[:9]
        for i in range(12):
            s=1<<i
            for h,r,x,y,n in [(9+2*i,9*s,14*s,7*s,30*s),
                               (10+2*i,12*s,21*s,9*s,42*s)]:
                self.assertEqual(h,len(C))
                self.assertEqual(r+x+y,n)
                self.assertEqual(x+y,C[h-1])
                self.assertLessEqual(r,C[h-3])
                C.append(n)
