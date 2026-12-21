"""Local generating polynomials, no decision-tree search. Python 3.10+."""
from itertools import product, combinations, combinations_with_replacement
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase

# For rational x>0 enclose log2(x) using 1 <= x/2**e < 2.
def ln_series(x):
    t=(x-1)/(x+1)
    return 2*sum(t**i/i for i in range(1,40,2))

eps=F(1,10**16)
ln2low=ln_series(F(2))

@lru_cache(None)
def log2(x):
    """Lower endpoint. Tail in ln series < 10^-20, truncation < 2^-64."""
    x=F(x)
    e=x.numerator.bit_length()-x.denominator.bit_length()
    if x<F(2)**e:
        e-=1
    z=x/F(2)**e
    y=F((z.numerator<<64)//z.denominator,1<<64)
    assert 1<=y<2
    # Round the lower endpoint down to avoid enormous rational sums.
    return e+F((ln_series(y)/(ln2low+F(1,10**20))*(1<<64))//1,1<<64)



def entropy(p):
    return -sum(x*log2(x) for x in p if x)

def div(p,q):
    return sum(x*(log2(x/y)+eps) for x,y in zip(p,q) if x)

def deficit(x):
    return 1-entropy([x,1-x])

def bonus(x):
    # log cosh(t) <= t^2 / 2 and ln 2 < F(694,1000)
    assert 0<x<1
    return x/2-F(694,1000)*x*x/8

def conv(a,b):
    c=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j]+=x*y
    return c

def normalize(a):
    return [x/sum(a) for x in a]

def weighted(count):
    return [x*F(1,4)**i for i,x in enumerate(count)]

# Parent of vertices 1,... in each tree. Work with excess weight
# (number of double links), which adds exactly across a leaf miss.
trees={'P1':(), 'P2':(0,), 'P3':(0,1), 'P4':(0,1,2),
       'S4':(0,0,0), 'P5':(0,1,2,3), 'S5':(0,0,0,1)}
gains=[F(x,1000) for x in [0,126,118,100,80,70]]

def component(adj,i,parent):
    if i is None:
        return 'pair'
    def visit(v,p):
        return [len(adj[v])-(parent in adj[v])]+[
            d for u in adj[v] if u!=p for d in visit(u,v)]
    degrees=visit(i,parent)
    return ('S' if max(degrees)==3 else 'P')+str(len(degrees))

def make(name,parents,table):
    v=len(parents)+1
    adj=[[] for _ in range(v)]
    edges=[]
    for i,p in enumerate(parents,1):
        adj[i].append(p)
        adj[p].append(i)
        edges.append((i,p))
    for i in range(v):
        edges.extend([(i,None)]*(3-len(adj[i])))
    m=len(edges)
    centers=[2*i+k for i,e in enumerate(edges) for k,j in enumerate(e) if j is not None]
    leaves=[2*i+1 for i,e in enumerate(edges) if e[1] is None]
    ports=[sum(1<<(2*i+k) for i,e in enumerate(edges)
               for k,j in enumerate(e) if j==a) for a in range(v)]
    counts=[0]*(m+1)
    present={c:counts.copy() for c in centers+leaves}
    both={(a,b):counts.copy() for a,b in combinations(leaves,2)}
    for state in product((1,2,3), repeat=m):
        x=sum(z<<(2*i) for i,z in enumerate(state))
        if not all(x&mask for mask in ports):
            continue
        r=x.bit_count()-m
        counts[r]+=1
        for c,arr in present.items():
            arr[r]+=(x>>c)&1
        for (a,b),arr in both.items():
            arr[r]+=int(not x&((1<<a)|(1<<b)))
    mass=sum(weighted(counts))
    G=normalize(weighted(counts))
    modes=[]
    for a in leaves:
        root=edges[a//2][0]
        sub=[component(adj,i,root) for i in adj[root]]
        sub+=['pair']*(2-len(sub))
        left,right=(table[i] for i in sub)
        miss=conv(left['q'],right['q'])+[0]
        hit=weighted(present[a])
        s=1-sum(hit)/mass
        modes.append((s,miss,normalize(hit),left,right))
    q=G
    d=div(q,G)
    def prob(arr):
        return sum(x*F(a,b) for x,a,b in zip(q,arr,counts))
    center=min(1-d+sum(x*log2(F(a,b)) for x,a,b in zip(q,present[c],counts))
               for c in centers)
    singles=[]
    for s,m0,h,left,right in modes:
        hp=[(x-s*y)/(1-s) for x,y in zip(q,m0)]
        assert min(hp)>=0 and sum(hp)==1
        debt=left['d']+right['d']
        V=left['g']+right['g']+debt
        C=s*debt+(1-s)*div(hp,h)
        singles.append((s,V,C,gains[v]))
    surplus=3*v+1-F(2*m,3)+F(v+2,6)+log2(mass)-2*m+gains[v]
    return dict(q=q,d=d,g=gains[v],center=center,modes=singles,
                one=max(1-prob(present[a]) for a in leaves),
                two=max(map(prob,both.values())),surplus=surplus,
                mean=m+sum(i*x for i,x in enumerate(q)))

def build():
    pair_d=div([F(846,1000),F(154,1000)],[F(8,9),F(1,9)])
    t={'pair':dict(q=[F(846,1000),F(154,1000)],d=pair_d,g=F(154,1000)-pair_d)}
    for name,parents in trees.items():
        t[name]=make(name,parents,t)
    return t

class Packets(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.t=build()
    def test_tree(self):
        for name in trees:
            row=self.t[name]
            self.assertGreater(row['surplus'],F(3,1000))
            self.assertGreater(row['center'],row['g'])
            self.assertLess(row['one'],F(5,10))
            self.assertLess(row['two'],F(27,100))
            self.assertLess(row['d']+row['g'],F(15131,100000))
            for s,V,C,g in row['modes']:
                self.assertGreater(bonus(V)-C,g)
    def test_two(self):
        modes=[(F(585,1000),F(179,1000),0,F(86726,1000000)),
               (F(36,61),F(1,9),0,F(54,1000))]
        for name in trees:
            modes+=self.t[name]['modes']
        for a,b in combinations_with_replacement(modes,2):
            y=a[0]*b[0]
            w=a[1]+b[1]
            self.assertLess(log2(y/(1-y))+eps+w,0)
            self.assertGreater(deficit(y)+w*y-a[2]-b[2],a[3]+b[3])
    def test_multiple(self):
        for k in range(1,6):
            for a in range(k+1):
                bound=F(15131,100000)*a+F(86726,1000000)*(k-a)
                y=F(5,10)**a*F(585,1000)**(k-a)
                if k>=3:
                    for c in range(k-a+1):
                        p=y*(F(36,61)/F(585,1000))**c
                        need=bound-c*(F(86726,1000000)-F(54,1000))
                        self.assertGreater(deficit(p)-(p if k==5 else 0),need)
                if k<=2:
                    self.assertGreater(deficit(F(27,100)*F(36,61)**(k-1)),bound)

if __name__=='__main__':
    for name,r in build().items():
        if name!='pair':
            print(name,*(round(float(r[k]),8) for k in ('mean','surplus','center','d','one','two')),
                  float(min(bonus(V)-C-g for s,V,C,g in r['modes'])))

class WingBounds(TestCase):
    def test_solo_and_private(self):
        self.assertGreater(deficit(F(36,61)),F(13,1000))
        y=F(4,5)**8
        self.assertGreater(deficit(y)-y,8*F(13,1000))
        self.assertGreater(bonus(F(1,9)),F(54,1000))
    def test_dense(self):
        for k in range(4):
            for c in range(k+1):
                for n in range(8):
                    dense=n>=[5,2,1,1][k]
                    u=F(585,1000)**(k-c)*F(36,61)**c*F(4,5)**n
                    w=F(179,1000)*(k-c)+F(c,9)
                    goal=F(86726,1000000)*(k-c)+F(54,1000)*c
                    if dense:
                        goal+=n*F(13,1000)
                        self.assertLess(log2(u/(1-u))+eps+w,0)
                        self.assertGreater(deficit(u)+w*u,goal)
                    if k:
                        self.assertGreater(deficit(F(4,9)*u),goal)
    def test_ledger(self):
        self.assertLess(F(2417,10**6)+F(86,1000)*F(111,1000)+F(3948,10**7),F(8,620))
        self.assertLess(F(8,620),F(13,1000))
