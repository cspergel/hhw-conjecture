"""Finite checks for the initial reduction, accounting and conditional layers."""
from collections import Counter,defaultdict
from itertools import combinations
from random import Random
from unittest import TestCase
from test_network import Q,p,unit

def check_graph(m,edges):
    # Exhaustive weights at odds 1:4. Scaling by 5^m makes all masses integral.
    bits=range(m)
    inc=[[e for e in edges if i in e] for i in bits]
    assert all(len(row)<=2 for row in inc)
    witnesses=[{min(e-{i}) for e in inc[i]} for i in bits]
    used=set()
    candidates=[]
    for i in bits:
        support={i}|witnesses[i]
        if used.isdisjoint(support):
            used.update(support)
            candidates.append(i)
    piv=set()
    for i in candidates:
        if all(e.isdisjoint(piv) for e in inc[i]):piv.add(i)
    assert len(piv)*147>=m
    mask=lambda s:sum(1<<i for i in s)
    pm=mask(piv)
    clauses=list(map(mask,edges))
    law=defaultdict(Counter)
    for x in range(1<<m):
        if all(x&e for e in clauses):
            law[x&~pm][x.bit_count()]+=4**(m-x.bit_count())
    total=first=second=0
    for outside,hist in law.items():
        free={i for i in piv if all(mask(e)&outside for e in inc[i])}
        assert all(i in free or mask(witnesses[i])&outside!=mask(witnesses[i]) for i in piv)
        offset=outside.bit_count()+len(piv)-len(free)
        from math import comb
        expected={offset+j:comb(len(free),j)*4**(m-offset-j) for j in range(len(free)+1)}
        assert hist==expected
        for weight,mass in hist.items():
            total+=mass
            first+=mass*weight
            second+=mass*weight**2
    assert second*total-first*first<=m*total**2
    return len(law)

class Reduction(TestCase):
    def test_initial(self):
        visits=0
        for d in range(1,65):
            for n in range(2*d+1,3*d+1):
                states={(d,n)}
                seen=set()
                while states:
                    k,l=states.pop()
                    if (k,l) in seen:continue
                    seen.add((k,l))
                    visits+=1
                    Y=d-k
                    S=n-Y-l
                    cost=2*Y+S
                    if cost>n-2:continue
                    self.assertGreaterEqual(l,2*k)
                    if l==2*k:
                        self.assertEqual(cost+2*k-1,n+Y-1)
                    elif 3*k<=l:
                        self.assertIn(3*k-l,(-1,0))
                        self.assertGreaterEqual(4*k,d-1)
                        self.assertEqual(6*(cost+2*k-n)+2*l,3*(3*d-n+S)+3*k-l)
                    else:
                        self.assertGreaterEqual(k,2)
                        states.update([(k,l-1),(k-1,l-1)])
        print('initial count states',visits)

    def test_constants(self):
        lam=Q('.083')
        self.assertLess(Q(1,3)+2*lam/3+lam*Q('.270715'),Q('.4115'))
        self.assertLess(Q(1,3)+2*lam/3,Q('.3895'))
        gap=Q(1,3)-p-Q(1,unit)
        self.assertGreater(800*gap,102)
        self.assertGreater(50*gap,6)
        self.assertLess(4+Q(4,3),6)
        self.assertEqual(max(260,251,16,204,442,8+65,246+65),442)

    def test_outside_cancellation(self):
        for x,y,a,b,t in ((1,0,i,j,0) for i in range(2) for j in range(2)):
            self.assertTrue((x or y) and (x or a or b))
            self.assertFalse(y or t)
        self.assertEqual(1-2-1+2,0)
        self.assertLess(Q('.270715')+4+Q(2,3),5)
        from itertools import product
        for star,u,r,z,c in product(range(4),repeat=5):
            births=star+u+r+z+2*c
            for ordinary in range(z+1):
                for lost in range(r+z-ordinary+c+1):
                    hits=star+lost
                    self.assertLessEqual(226*star+260*u-226*hits,
                        260*(births-hits)-226*r-486*c-226*z-34*ordinary)

    def test_conditional_layers(self):
        rng=Random(492)
        counts=0
        for m in range(2,13):
            for run in range(25):
                degree=Counter()
                edges=[]
                if run:
                    for _ in range(2*m):
                        avail=[i for i in range(m) if degree[i]<2]
                        if len(avail)<2:break
                        e=set(rng.sample(avail,rng.randint(2,min(len(avail),4))))
                        edges.append(e)
                        degree.update(e)
                counts+=check_graph(m,edges)
        print('275 graphs, nonpivot exposures',counts)

