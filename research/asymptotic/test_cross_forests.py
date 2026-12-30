"""Exact checks for CROSS_FORESTS.md. No external dependencies."""
from itertools import combinations, combinations_with_replacement, product
from math import comb
from unittest import TestCase
from test_cross_count import poly


def convolution(a,b):
    c = [0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            c[i+j] += x*y
    return c


def bound(m,e,cut=False):
    # Coefficients by doubles on m pairs, e selected extra edges.
    if e == 0:
        a = [1]
    else:
        a = [comb(e+j,2*j) if cut else
             2*e*comb(e+j,2*j)//(e+j) for j in range(e+1)]
    return convolution(a,[comb(m-e,i)*2**(m-e-i) for i in range(m-e+1)])


def excess(m,edges):
    sets = [{v} for v in range(m)]
    for u,v in edges:
        s = next(a for a in sets if u//2 in a)
        t = next(a for a in sets if v//2 in a)
        if s != t:
            sets.remove(t)
            s.update(t)
    return sum(max(0,sum(u//2 in s for u,v in edges)-len(s)) for s in sets)


def split(m,edges):
    out = list(edges)
    for v in range(m):
        ports = [x for edge in out for x in edge if x//2 == v]
        if len(set(ports)) != 1:
            continue
        for _ in range(len(ports)-1):
            used = {x//2 for edge in out for x in edge}
            if len(used) == m:
                return out
            w = min(set(range(m))-used)
            i = next(i for i,edge in enumerate(out) if ports[0] in edge)
            out[i] = tuple(2*w if x==ports[0] else x for x in out[i])
    return out


class Forests(TestCase):
    def test_all_small(self):
        # Reduce by swapping the two endpoints independently at each vertex:
        # the first incident edge uses port zero.
        count = 0
        for m in range(2,5):
            for e in range(2,m+1):
                for graph in combinations_with_replacement(list(combinations(range(m),2)),e):
                    flat = sum(graph,())
                    for bits in product((0,1),repeat=len(flat)-len(set(flat))):
                        it = iter(bits)
                        xs = [2*v+(next(it) if v in flat[:i] else 0)
                              for i,v in enumerate(flat)]
                        edges = list(zip(xs[::2],xs[1::2]))
                        got = poly(m,edges)
                        moved = split(m,edges)
                        self.assertTrue(all(a>=b for a,b in zip(got,poly(m,moved))))
                        if not excess(m,edges) or not excess(m,moved):
                            self.assertTrue(all(a>=b for a,b in zip(got,bound(m,e))))
                            count += 1
        self.assertGreater(count,1000)

    def test_extremizers(self):
        for m in range(2,8):
            for e in range(2,m+1):
                cycle = [(2*i+1,2*((i+1)%e)) for i in range(e)]
                self.assertEqual(poly(m,cycle),bound(m,e))
        # Four different constraints on two vertices forbid every
        # single orientation of those vertices.
        bad = list(product((0,1),(2,3)))
        self.assertEqual(poly(8,bad)[0],0)
        self.assertGreater(bound(8,4)[0],0)

    def test_cut(self):
        for a,b in product(range(1,26),repeat=2):
            v = convolution(bound(a,a,True),bound(b,b,True))
            self.assertTrue(all(x<=y for x,y in zip(v,bound(a+b,a+b,True))))

    def test_numbers(self):
        self.assertEqual(bound(24,16,True)[6],804569584)
        self.assertGreater(804569584**2,2**59)
        for k in (1,2,3):
            v = bound(260*k,130*k,k!=1)[40*k]
            self.assertGreater(v**4,2**(1281*k))
        for b in range(36):
            self.assertGreater(bound(240-b,240-3*b,True)[60-b],2**215)
