"""Finite certificates for SUBCUBIC_LINKS.md, using rational arithmetic."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, permutations, product
from math import prod
from unittest import TestCase

p = F(190983, 1000000)
q = 1-p
f, g = 1-q*q, 1-q**3
M = {1:F(707,1000), 2:F(77,100), 3:F(82,100)}
credit = {1:F(104,100), 2:F(101,100), 3:F(1)}


def weight(k, i):
    return (p*q/f)**k * q**(3-k) * (f/g)**i


class Subcubic(TestCase):
    def test_direct_counts(self):
        from test_matched_triples import mass
        for edges in ([(0,1),(1,2),(2,3)], [(0,1),(0,2),(0,3)],
                      [(0,1),(1,2),(2,3),(3,0)], [(0,1),(0,1),(1,2)],
                      [(u,v) for u in range(4) for v in range(u+1,4)]):
            n = 1+max(max(edge) for edge in edges)
            clauses = [set(range(3*v,3*v+3)) for v in range(n)]
            degree = [0]*n
            for u,v in edges:
                clauses.append({3*u+degree[u],3*v+degree[v]})
                degree[u] += 1
                degree[v] += 1
            z = 0
            for flags in product((0,1),repeat=n):
                if not any(flags[u] and flags[v] for u,v in edges):
                    z += prod(-weight(degree[v],0) for v in range(n) if flags[v])
            exact = mass(clauses,p)
            self.assertEqual(exact,f**len(edges)*z)
            self.assertGreater(exact*2**len(clauses),1)

    def test_four_vertex_repeat(self):
        supports = [set(range(i,i+4)) for i in range(0,16,4)]
        fixed = set()
        for t in range(300):
            x = 16+12*t
            triples = [{min(c),x+2*i,x+2*i+1} for i,c in enumerate(supports)]
            links = [{x+1,x+2},{x+3,x+4},{x+5,x+6}]
            live = supports+triples+links
            self.assertFalse(any(c & fixed for c in live))
            self.assertTrue(all(sum(x in c for c in live)<=2 for x in set.union(*live)))
            hit = {min(supports[0]),x+2,x+4,x+6}
            self.assertEqual([c for c in live if not c & hit],supports[1:])
            fixed |= hit
            supports = supports[1:]+[set(range(x+8,x+12))]
        self.assertEqual(len(fixed),1200)
        self.assertGreater(4*(1-2*F(30576,100000))-1,F(55,100))

    def test_messages(self):
        self.assertGreater((3-4*p)**2, 5)
        for k in M:
            for i in range(4-k):
                w = weight(k,i)
                self.assertGreaterEqual(1-w/M[1]**(k-1),M[k])
                self.assertGreater(1-w/M[1]**k,0)

    def test_log_products(self):
        cases = 0
        for k in M:
            for i in range(4-k):
                for ds in combinations_with_replacement(M,k):
                    for mult in product(range(1,4),repeat=k):
                        if sum(mult)>3 or any(a>b for a,b in zip(mult,ds)):
                            continue
                        # k distinct neighbors, total degree K with multiplicity.
                        K = sum(mult)
                        if i+K>3:
                            continue
                        c = prod(credit[d] for d in ds) if K==3 else credit[K]**(-K)
                        factors = []
                        for order in permutations(range(k+1)):
                            before = order[:order.index(k)]
                            ratio = 1-weight(K,i)/prod(M[ds[t]] for t in before)
                            self.assertGreater(ratio,0)
                            factors.append((2*(2*g)**i*c*ratio)**2*(2*f)**K)
                        self.assertGreater(prod(factors),1,(K,i,ds,mult))
                        cases += 1
        self.assertGreater(cases,20)

    def test_deletion(self):
        e, cap = F(23,1000), F(435,1000)
        for b in (F(30575,100000),F(30576,100000)):
            a = 3-2*b
            self.assertLess(a-3+2*F(305,1000),0)
            self.assertLess(a-3+F(305,1000)+4*e,0)
            self.assertLess(a-2-F(305,1000)+e,cap*F(20,21))
            self.assertLess(a-2+e,cap*F(20,21))
            # base high excess, exposure intercept, current pair charge
            for base,extra,now in [(a-3,6,0),(a+b-3,4,0),(a-3,3,0),
                                   (a+b-3,2,0),(a-3,2,0),(a-2,2,1)]:
                self.assertLess(base+extra*e,now*cap)

    def test_dangling(self):
        for k in range(3):
            for d in range(1,4-k):
                for i in range(4-k-d):
                    w = weight(k+d,i)
                    self.assertLess(w,weight(k,i))
                    factors = []
                    for j in range(k+1):
                        ratio = 1-w/M[1]**j
                        self.assertGreater(ratio,0)
                        c = credit.get(k,1)**(-k) if k else 1
                        val = 2*(2*g)**i*c*ratio*f**d
                        factors.append(val**200*(2*f)**(100*k)*2**(261*d))
                    self.assertGreater(prod(factors),1,(k,d,i))

    def test_cut_repeat(self):
        ends = [{0,1,2,3},{4,5,6,7},{0,8,9},{4,10,11}]
        fixed = set()
        for t in range(300):
            x = 12+6*t
            links = [{8,x+4},{10,x+5}]
            live = ends + [set(range(x,x+4)),{x,x+4,x+5}] + links
            self.assertFalse(any(c & fixed for c in live))
            for y in (x,x+4,x+5):
                self.assertTrue(any(y in c for c in live))
                self.assertTrue(all(c-{y} for c in live))
                live = [c for c in live if y not in c]
                fixed.add(y)
                if y == x:
                    self.assertEqual(live,ends+links)
            self.assertEqual(live,ends)
        a = 3-2*F(30576,100000)
        for surcharge in (F(305,1000),F(535,1000)):
            self.assertEqual(a-3+2*surcharge+2*(a-2-surcharge),3*a-7)
        self.assertGreater(3*a-7,F(165,1000))

    def test_forest(self):
        # Orient a spanning forest away from every root simultaneously.
        for n in range(2,6):
            candidates = [(u,v) for u in range(n) for v in range(u+1,n)]
            for flags in product((0,1),repeat=len(candidates)):
                edges = [edge for edge,t in zip(candidates,flags) if t]
                if max(sum(u in edge for edge in edges) for u in range(n))>3:
                    continue
                for seeds in ((0,), (0,1)):
                    seen = set(seeds)
                    chosen = {}
                    while True:
                        for j,(u,v) in enumerate(edges):
                            if (u in seen) != (v in seen):
                                x = v if u in seen else u
                                chosen[j] = x
                                seen.add(x)
                                break
                        else:
                            break
                    live = [j for j,edge in enumerate(edges) if set(edge)&seen]
                    self.assertEqual(set(chosen.values()),seen-set(seeds))
                    self.assertEqual(len(chosen),len(seen)-len(seeds))
                    self.assertTrue(all(set(edges[j])<=seen for j in live))
                    m = len(live)
                    booked = m-len(chosen)
                    self.assertLessEqual(3*len(seen)-2*m,m+3*len(seeds))
                    self.assertEqual(booked+m+len(chosen),2*m)
