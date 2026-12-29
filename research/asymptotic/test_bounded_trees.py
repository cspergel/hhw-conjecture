"""Checks for BOUNDED_TREES.md."""
from unittest import TestCase
from itertools import combinations,product
from test_three_contact_limit import I,F,odds,project,minimal


def reachable(n,edges,start,deleted):
    # Surviving ends reachable through deleted vertices only.
    active={start}
    seen=set()
    result=set()
    while active:
        x=active.pop()
        if x in seen:
            continue
        seen.add(x)
        for e in edges:
            if e&x:
                y=e^x
                if y&deleted:
                    active.add(y)
                elif y!=start:
                    result.add(y)
    return result


def formula(n,edges,triple,deleted):
    out=set()
    bits=[1<<i for i in range(n)]
    for b in bits:
        if not deleted&b:
            out.update(b|x for x in reachable(n,edges,b,deleted))
    parts=[reachable(n,edges,b,deleted) if deleted&b else {b}
           for b in bits if triple&b]
    if triple:
        for values in product(*parts):
            out.add(sum(values))
    return tuple(sorted(out))


def check_graph(n,edges,triple):
    clauses=minimal(edges+([triple] if triple else []))
    states={0:clauses}
    for d in range(1<<n):
        cs=states[d]
        assert cs==formula(n,edges,triple,d),(edges,triple,d,cs)
        for i in range(n):
            bit=1<<i
            if not d&bit:
                new=project(cs,bit)
                key=d|bit
                assert states.setdefault(key,new)==new
    return len(states)


class Bounded(TestCase):
    def test_projection_order(self):
        assert __debug__
        # All graphs on five points, plus three disjoint blocks
        # on eight points, all internal edges optional.
        for sizes,tri in [((5,),False),((3,3,2),True)]:
            edges=[]
            start=0
            triple=0
            for size in sizes:
                if tri:
                    triple|=1<<start
                edges.extend((1<<i)|(1<<j) for i,j in
                             combinations(range(start,start+size),2))
                start+=size
            for mask in range(1<<len(edges)):
                g=[e for i,e in enumerate(edges) if mask&(1<<i)]
                self.assertEqual(check_graph(start,g,triple),1<<start)

    def test_odds(self):
        assert __debug__
        for z in [I('.23606797749','.23606797751'),
                  I('.24191883570','.24191883571')]:
            p=z/(1+z)
            self.assertLess(p.b,F('.2'))
            self.assertLess(2*(1-(1-p.b)**2),1)
            for k in (2,3,4):
                for j in range(1,k+1):
                    self.assertLess((2*p.b)**j+2**j*p.b**k/z.a,1)
            c=p**2/z
            self.assertLess(c.b,F('.16'))
            a=1/(1+c)
            b=1/(1+p**3/z)
            l,r=F('.875'),F('.935')
            spans=[]
            for i in range(8):
                for j in range(8-i):
                    v=c*a**i*b**j
                    spans.append((1/(1+v.a*r),1/(1+v.b*l)))
            edge=l
            for left,right in sorted(spans):
                if left<=edge:
                    edge=max(edge,right)
            self.assertGreater(edge,r)
            for i,w in enumerate(odds(z)):
                extra=2 if i==0 else 0
                target=(w-z)/(p**extra)
                choices=[(n,k) for n in range(1,15-extra)
                         for k in range(n)
                         if a.b**k*l**(n-k)<target.a and
                         target.b<a.a**k*r**(n-k)]
                expected=([(7,0),(11,6),(13,12),(9,8)] if z.a<F('.24')
                          else [(12,9),(11,9),(14,5),(10,0)])
                self.assertIn(expected[i],choices)
                print(float(z.a),i,choices[0])
