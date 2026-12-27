"""Exact local bounds for OPEN_PATHS.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_subcubic_links import p,q,f,g,M,credit

t = p + q*p*p


class Paths(TestCase):
    def test_ports(self):
        for k,d,h,i,r in product(range(3),range(4),range(4),range(4),range(3)):
            u = int(bool(r))
            if k+d+h+i+2*u>3 or d+h+u==0:
                continue
            case = (k,d,h,i,r)
            w = (p*q/f)**(k+d)*(p*q/t)**h*q**(3-k-d-h-2*u)*(f/g)**i
            w *= (1,0,p*q*q/t)[r]
            if k:
                self.assertGreaterEqual(1-w/M[1]**(k-1),M[k],case)
            c = credit[k]**(-k) if k else 1
            base = 2*c*(2*g)**i*f**d*(1,2*f,4*t)[r]
            factors = []
            for j in range(k+1):
                x = 1-w/M[1]**j
                self.assertGreater(x,0)
                factors.append((base*x)**200*(2*f)**(100*k)*(4*t)**(100*h)
                               *2**(261*d+61*u))
            self.assertGreater(prod(factors),1,case)

    def test_linear_checks(self):
        r,e = F(305,1000),F(23,1000)
        for b in (F(30575,100000),F(30576,100000)):
            delta = 1-2*b
            self.assertLess(delta,2*r)
            self.assertLess(r,b)
            self.assertLess(b+2*r+2*e,1)
            self.assertLess(2*r+3*e-2*b,F(68,1000))
            self.assertLess(4*r-2*b,F(609,1000))
            self.assertLess(3*r-2*b,F(304,1000))
            self.assertGreater(3*r-2*b,F(303,1000))
            self.assertLess(3*r-b-e,F(587,1000))
            self.assertLess(2*b,1)
            self.assertGreater(4*b,1)
        self.assertGreater((4*t)**100*2**61,1)
        # Free paths with 2 and 3 edges. Evaluate by conditioning
        # on the two middle labels of the longer path.
        for x in (4*t, 8*(p*p+2*p*q*p)):
            self.assertGreater(x**100*2**61,1)

    def test_small_masses(self):
        from test_matched_triples import mass
        # Returns at one or both centers, parallel paths, cycles.
        for m,n in product(range(1,5),repeat=2):
            clauses = [{0,1,2},{3,4,5},{2,5}]
            pos = 6
            for x,length in ((0,m),(3,n)):
                path = [x]+list(range(pos,pos+length-1))+[x+1]
                pos += length-1
                clauses.extend({u,v} for u,v in zip(path,path[1:]))
            value = mass(clauses,p)*2**len(clauses)
            self.assertGreater(value**100*2**61,1)
        for m in range(2,11):
            cycle = [{i,(i+1)%m} for i in range(m)]
            # Triangle equality uses exact golden p, so skip the
            # downward rounding check at length three.
            if m!=3:
                self.assertGreater(mass(cycle,p)*2**m,F(77,100))

    def test_outside(self):
        # Singleton miss on an outside end. Both original endpoints
        # of the three-triple repeat have surviving supports.
        after_cut = [{0,1,2,3},{4,5,6,7},{0,8,9},{4,10,11},{8,12},{10,13}]
        fixed = {8,10}
        self.assertEqual([c for c in after_cut if not c & fixed],after_cut[:2])
        for m in range(1,7):
            path = [{i,i+1} for i in range(m)]
            old = path+[{m,m+1,m+2}]
            remaining = [c for c in old if 1 not in c]
            self.assertTrue(all(0 not in c for c in remaining))
            self.assertEqual(len(old)-len(remaining),2)
            for bits in product((0,1),repeat=m+1):
                ones = {1}|{i+2 for i,b in enumerate(bits) if b}
                if all(ones & c for c in remaining):
                    self.assertTrue(all(ones & c for c in old))

    def test_shared_repeat(self):
        supports = [set(range(i,i+4)) for i in range(0,16,4)]
        centers = [{0,16,17},{16,18,19}]
        leaves = [{4,20,21},{8,22,23},{12,24,25}]
        edges = [{17,20},{18,22},{19,24}]
        old = supports+centers+leaves+edges
        self.assertEqual(max(sum(x in c for c in old) for x in range(26)),2)
        after = [c for c in old if 16 not in c]
        self.assertEqual([x for x in (17,18,19,20,22,24)
                          if sum(x in c for c in after)==1],[17,18,19])
        miss = [{0,1,2}]+supports[1:]+leaves+edges+[{0,17},{18,19}]
        for clause in old:
            self.assertTrue(any(c<=clause for c in miss))
        self.assertTrue(all(not c & {16,26,27,28} for c in miss))
        self.assertTrue(all(sum(x in c for c in miss)==2
                            for x in (0,17,18,19,20,22,24)))
        repaired = supports+centers[:1]+leaves+edges+[{18,19},{16,26,27}]
        self.assertTrue(all(any(c<=clause for c in repaired)
                            for clause in old+[{16,26,27,28}]))
        self.assertTrue(all(sum(x in c for c in repaired)<=2 for x in range(29)))
        self.assertTrue(all(sum(x in c for c in repaired)==2
                            for x in (17,18,19,20,22,24)))
