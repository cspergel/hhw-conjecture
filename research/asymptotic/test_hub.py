"""Exact interval search for helpers sharing one common position."""
from functools import cache
from heapq import heappop,heappush
from unittest import TestCase
from test_helper_charges import canonical,D,S,Z
from test_live_padding import masses,edges
from itertools import product

def evaluator(lo,hi):
    @cache
    def side(s,p,hub):
        # X and k private bits included for each coordinate other than -1,-2.
        for i,t in enumerate(s):
            if t<0:continue
            j,k=divmod(t,10)
            a=p*D**k
            b=(D-p)*(D**k if hub or not k else D**k-(D-p)**k)
            def tail(y):return side(s[:i]+(y,)+s[i+1:],p,hub)
            if j==0 and k:return (a+b)*tail(-1)
            if j==2:return (b//(D-p))*tail(-2)
            return a*tail(-1)+b*tail(-2)
        return tables[p][sum(1<<i for i,t in enumerate(s) if t==-2)]
    tables={p:masses(p) for p in (lo,hi)}
    @cache
    def mass(s):
        return tuple(p*side(s,p,True)+(D-p)*side(s,p,False) for p in (lo,hi))
    return mass,side

def check(lo,hi,cut,trace=False):
    mass,side=evaluator(lo,hi)
    costs={}
    prev={}
    queue=[]
    def offer(s,c,parent):
        if c>=cut:return
        key=canonical(s)
        if c<costs.get(key,cut):
            costs[key]=c
            if trace:prev[key]=parent
            heappush(queue,(c,key))
    for m in [0,3,9]:
        offer(tuple(-2 if m>>i&1 else -1 for i in range(6)),0,None)
    while queue:
        paid,s=heappop(queue)
        if paid!=costs[s]:continue
        if all(x==-2 or x>=20 for x in s):
            if trace:
                while s is not None:
                    print(s,costs[s])
                    s=prev[s]
            return False,paid
        l,h=mass(s)
        for i,t in enumerate(s):
            if t==-2 or t>=20:continue
            def change(y):return s[:i]+(y,)+s[i+1:]
            def hit(y,added):
                a,b=mass(change(y))
                L,H=l*D**added,h*D**added
                loss=max(0,a*S//H-Z,Z-(b*S+L-1)//L)**2
                offer(change(y),paid+loss,s)
            if t==-1:
                hit(-2,0)
                hit(0,1)
                for k in range(1,4):hit(k,k+1)
            elif 0<t<10:hit(10+t,0)
            else:
                if t==0:
                    for k in range(1,4):hit(10+k,k)
                k=t%10
                x=lo*D**k*mass(change(-1))[0]*S//h
                offer(change(-2 if not k else 20+k),paid+min(6*10**9,max(0,x-Z)**2),s)
    n=len(costs)
    side.cache_clear()
    mass.cache_clear()
    return True,n

class Hub(TestCase):
    def test_intervals(self):
        total=0
        for start,end,step,cut in [(1640,1690,10,400000000),
                (1690,1740,10,3000000000),(1740,1760,10,3700000000),
                (1760,1840,10,6700000000),(1840,1842,2,15000000000)]:
            for lo in range(start,end,step):
                ok,n=check(lo,lo+step,cut)
                self.assertTrue(ok,(lo,n))
                total+=n
        print('common hub interval states',total)

    def test_direct(self):
        # A cleared pad is not sampled. Its helper remains a positive clause.
        ps=(1640,1842)
        mass,side=evaluator(*ps)
        count=0
        for t,u in product((-2,-1,0,1,2,11,12,21,22),repeat=2):
            state=(t,-2,-1,u,-1,-2)
            pools=[]
            n=6
            for code,e in zip(state,edges):
                if code==-1:continue
                if code==-2:
                    pools.append(e)
                    continue
                pad=0 if code>=20 else 1<<n
                n+=int(bool(pad))
                k=code%10
                if k:
                    pools.append(pad|32|(((1<<k)-1)<<n))
                    n+=k
                if code==0 or code>=10:pools.append(e|pad)
            hist=[0]*(n+1)
            for g in range(1<<n):
                if all(g&pool for pool in pools):hist[g.bit_count()]+=1
            exact=tuple(sum(a*p**d*(D-p)**(n-d) for d,a in enumerate(hist)) for p in ps)
            self.assertEqual(mass(state),exact,state)
            count+=1
        print('common hub direct mass checks',count)
        mass.cache_clear()
        side.cache_clear()

