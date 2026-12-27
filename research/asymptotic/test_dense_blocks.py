"""Exact interval checks for DENSE_BLOCKS."""
from unittest import TestCase
from itertools import combinations
from test_universal_graphs import Q,s,R,r,plans,prob,shapes,size,edges,fifth_weight
from test_cycle_slots import shapes as extensions,mass,edges as num_edges

S=Q('.485')
Z=(1-S)/S
def F(p):return p+(1-p)*p*p

def compare():
    old=shapes()
    new=[t for t in extensions() if 'None' in repr(t)]
    count=0
    for base,lo,hi in ((S,1166,1268),(s,1254,1842)):
        z=(1-base)/base
        for j in range(lo,hi):
            p=Q(j,10000)
            h=p+Q(1,10000)
            y=F(p)/z**2
            rate=r if j>=1840 else z
            def check(A,m,choices):
                nonlocal count
                bound=rate**(5*m)*max(fifth_weight(y,*plan,base) for plan in choices)
                if A**5>bound:raise AssertionError((j,m,choices,float(A**5/bound)))
                count+=1
            if base==S:
                if h**5>z**5*y**4*base**3:raise AssertionError(j)
                for t in old:
                    if size(t)>1 and plans(t)!={(0,0,1)}:
                        check(prob(t,h),edges(t),plans(t))
                for t in new:
                    fixed=0 if t is None else (2 if t==((None,),) else 1)
                    check(mass(t,h),num_edges(t),[(fixed+1,1,0)])
            for n,L in ((5,3),(6,5)):
                A=h**(n-2)*(h**2+n*h*(1-h)+L*(1-h)**2)
                check(A,n*(n-1)//2-L,[(0,n-1,0)])
    return count

def accepts(V,E):
    if len(V)<4:return True
    S={min(V)}
    while True:
        k=len(S)
        for x,y in E:
            if {x,y}<=V and (x in S or y in S):S.update((x,y))
        if k==len(S):break
    if S!=V:return accepts(S,E) and accepts(V-S,E)
    for x in V:
        if sum(x in e and set(e)<=V for e in E)==len(V)-1:
            return accepts(V-{x},E)
    # Complement must be a disjoint union of nontrivial complete bipartite graphs.
    if len(V)<4:return False
    missing={tuple(sorted(e)) for e in combinations(V,2)}-E
    todo=V.copy()
    while todo:
        x=min(todo)
        B={y for y in todo if tuple(sorted((x,y))) in missing}
        if not B:return False
        y=min(B)
        A={z for z in todo if tuple(sorted((y,z))) in missing}
        if A&B:return False
        for v in A|B:
            if {w for w in V if tuple(sorted((v,w))) in missing}!=(B if v in A else A):
                return False
        todo-=A|B
    return True

class Dense(TestCase):
    def test_no_retuning(self):
        w=Q('.49')
        p=Q('.1843')
        self.assertLess(w**357,(1-p)**1250)
        self.assertLess((1-w)**7*w**10,p**7)
        self.assertGreater((p*p+p**3-p**5)**7*w**8,(1-w)**42)
    def test_graphs(self):
        V=set(range(6))
        pairs=list(combinations(range(6),2))
        for mask in range(1<<15):
            E={e for i,e in enumerate(pairs) if mask>>i&1}
            forbidden=False
            for k in (4,5):
                for S in combinations(range(6),k):
                    deg=sorted(sum(x in e and set(e)<=set(S) for e in E) for x in S)
                    if deg==[1,1,2,2]:forbidden=True
                    if deg==[2,2,2,3,3]:
                        high=tuple(x for x in S if sum(x in e and set(e)<=set(S) for e in E)==3)
                        if high not in E:forbidden=True
            self.assertEqual(accepts(V,E),not forbidden,E)
    def test_prices(self):
        print('dense block comparisons',compare())
    def test_ranges(self):
        self.assertLess(F(Q('.1166')),Z**2*S**3)
        self.assertGreater(F(Q('.1268'))**8,Z**16*S**23)
        self.assertLess(F(Q('.1254'))**8,R**16*s**23)
        self.assertLess(Q('.884')**20,S)
        self.assertGreater(Z**5,Q('1.151'))
        self.assertGreater(r**5,R*(1+Q('.185')/(3*Q('.815'))))
        self.assertLess(Q('1.6')*max(1-S,1-s),1)

