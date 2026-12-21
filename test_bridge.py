"""Independent small-network checks of the rolling bridge. No strategy search."""
from fractions import Fraction as Q
from itertools import combinations, product
from unittest import TestCase
from test_networks import fail
from test_tree_packets import log2

def graphs(n):
    # n denotes the outside endpoint. A vertex may use at most three ports.
    allowed=list(combinations(range(n+1),2))
    def walk(prefix,remaining,start):
        yield prefix
        for i in range(start,len(allowed)):
            a,b=allowed[i]
            if remaining[a] and remaining[b]:
                r=remaining.copy()
                r[a]-=1
                r[b]-=1
                yield from walk(prefix+((a,b),),r,i)
    yield from walk((),[3]*n+[3*n],0)

def certificates(vertices,edges):
    """Optimize a matching by subset DP and separately count connected parts."""
    choices={frozenset()}
    for edge in edges:
        choices|={s|{v} for s in choices for v in edge if v in vertices and v not in s}
    matched=max(map(len,choices))
    parts=[{a} for a in vertices]
    for e in edges:
        touch=[s for s in parts if s.intersection(e)]
        parts=[s for s in parts if not s.intersection(e)]+[set.union(*touch)]
    formula=sum(min(len(s),sum(bool(s.intersection(e)) for e in edges)) for s in parts)
    assert formula==matched
    return len(vertices)+len(edges)-matched

class Bridge(TestCase):
    def test_matching_and_exposure(self):
        moves=0
        for n in range(1,5):
            V=set(range(n))
            for edges in graphs(n):
                base=certificates(V,edges)
                u=sum(b==n for a,b in edges)
                for i,(a,b) in enumerate(edges):
                    other=edges[:i]+edges[i+1:]
                    if b==n:
                        self.assertGreaterEqual(1+certificates(V,other),base)
                    else:
                        self.assertGreaterEqual(base,certificates(V,other))
                for x in V:
                    indices=[i for i,e in enumerate(edges) if x in e]
                    cases=[(i,2) for i in indices]
                    if len(indices)<3:
                        cases.append((None,2))
                    if indices:
                        if len(indices)<3:
                            cases.append((indices[0],1))
                        cases.extend((i,1) for i in indices if n in edges[i])
                    for erase,limit in cases:
                        clean=0
                        kept=[]
                        for i,e in enumerate(edges):
                            if i==erase:
                                continue
                            new=tuple(sorted(n if p==x else p for p in e))
                            if new==(n,n):
                                clean+=1
                            else:
                                kept.append(new)
                        new_u=sum(b==n for a,b in kept)
                        self.assertLessEqual(new_u+2*clean-u,limit)
                        self.assertGreaterEqual(1+clean+certificates(V-{x},kept),base)
                        moves+=1
        self.assertGreater(moves,10000)

    def test_mean(self):
        for i in range(1,4):
            p=fail(i)/Q(715,1000)**i
            upper=Q(5*i,9)+Q(3-i,5)+p/(1-p)*(Q(3-i,5)+Q(i,9))
            self.assertLess(upper,Q(1270715,10**6)+Q(502,1000))
        # Enumerate actual port states, summing free bits analytically.
        for n in range(1,4):
            for edges in graphs(n):
                degree=[sum(x in e for e in edges) for x in range(n)]
                if 0 in degree:
                    continue
                den=num=0
                for signs in product([1,2,3],repeat=len(edges)):
                    covered={p for e,s in zip(edges,signs) for j,p in enumerate(e) if s&(1<<j)}
                    r=len(edges)+signs.count(3)
                    mass=Q(1,4)**r
                    mean=Q(r)
                    for x,d in enumerate(degree):
                        z=Q(5,4)**(3-d)
                        good=z-int(x not in covered)
                        mass*=good
                        if good:
                            mean+=z*Q(3-d,5)/good
                    den+=mass
                    num+=mass*mean
                u=sum(n in e for e in edges)
                self.assertLess(num/den,Q(1772715,10**6)*n+Q(5,9)*u)
                self.assertGreater(len(edges)-Q(u,3)+log2(den)+Q(u,4),Q(719,10000)*n)

    def test_losses(self):
        # One endpoint costs more than half a cleanup.
        f=Q(86,1000)
        endpoint=Q(1,4)+f*Q(223,1000)
        self.assertGreater(2*endpoint,Q(1,3)+f*Q(667,1000))
        self.assertGreater(.0719-.086*.502,.028)
        self.assertGreater(2/3-.086*.396-2*float(endpoint),.09)
        self.assertGreater(1/3-.086*.063-float(endpoint),.058)
        self.assertLess(2/3+.086*1.11+2*float(endpoint)+.0004*2.308,1.4)
        self.assertGreater(1/3-.086*1.11-.0004*2.308,.20)
        self.assertLess(1/3-float(log2(Q(5,4))),.086/7.5)

    def test_cycles(self):
        from test_wings import eta, mu
        self.assertLess(4*(eta-Q(5,3)),Q(55,100))
        self.assertLess(3*(Q(5,3)-mu),Q(4,3))
        self.assertGreater(2/15-.086-.0003948*1.308,.046)
        self.assertGreater(1/15-.086*.27,.043)
        x=.271+.045*2.12+1.11*.22+.396*2.12+.667*2.22+.502*2.12+.223*6.36+.56*1.27
        self.assertLess(x,8)
        self.assertLess(10.5*8+6.36+3+4*(.24+.22+1.12)+2*(2.12+.22+.56)+2.22+.1+.56,120)
