"""Rational checks for MATCHED_TRIPLES.md. No external dependencies."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase


def mass(clauses, p):
    total = 0
    n = max(map(max, clauses)) + 1
    counts = [0] * (n+1)
    masks = [sum(1 << x for x in c) for c in clauses]
    for bits in range(1 << n):
        if all(bits & mask for mask in masks):
            counts[bits.bit_count()] += 1
    for i, count in enumerate(counts):
        total += count * p**i * (1-p)**(n-i)
    return total


class Matched(TestCase):
    def test_units(self):
        p = F(190983, 1000000)
        self.assertGreater((3-4*p)**2, 5)
        q = 1-p
        f, g = 1-q*q, 1-q**3
        def h(i):
            return g**i - q*q*f**i
        for i, j in product(range(3), repeat=2):
            clauses = [{0,1,2}, {3,4,5}, {0,3}]
            for k, x in enumerate(list(range(1,i+1))+list(range(4,4+j))):
                clauses.append({x,6+2*k,7+2*k})
            value = p*p*g**(i+j)+p*q*(g**i*h(j)+g**j*h(i))
            self.assertEqual(value, mass(clauses,p))
            self.assertGreater(value, F(1,2**len(clauses)))
        for overlap in (1,2):
            clauses = [{0,1,2}, {3,1,4 if overlap == 1 else 2}, {0,3}]
            self.assertGreaterEqual(mass(clauses,p), p*p+2*p*q*h(0))

    def test_parallel(self):
        p = F(190983, 1000000)
        q = 1-p
        f, g = 1-q*q, 1-q**3
        double = [{0,1,2},{3,4,5},{0,3},{1,4}]
        for i,j in product(range(2),repeat=2):
            leaves = [{2,6,7}]*i + [{5,8,9}]*j
            value = f*f*g**(i+j)-(p*q)**2*q*(f**i*g**j+g**i*f**j)
            self.assertEqual(mass(double+leaves,p),value)
            self.assertGreater(value,F(1,2**(4+i+j)))
        value = f**3-2*(p*q)**3
        self.assertEqual(mass(double+[{2,5}],p),value)
        self.assertGreater(value,F(1,32))
        for d,g,r,n,c,b,now,links in [
                (2,0,0,4,2,0,0,2), (3,0,1,5,0,1,0,3),
                (2,1,0,4,1,1,0,2), (3,0,2,4,0,1,0,2),
                (3,0,1,5,4,1,0,2), (4,0,1,7,4,2,0,3),
                (5,0,2,8,2,3,0,4), (3,1,1,5,2,2,0,2),
                (3,0,1,4,1,2,1,2)]:
            self.assertLessEqual(d+g-r-1,links)
            self.assertLessEqual(b,links)
            self.assertLessEqual(b+now,d)
            for B in (F(30575,100000), F(30576,100000)):
                high = (3-2*B)*d+B*g-r-1-n+c*F(23,1000)
                self.assertLessEqual(high,F(435,1000)*(b*F(20,21)+now))

    def test_excess(self):
        e, price, floor = F(23,1000), F(435,1000), F(20,21)
        for b in (F(30575,100000), F(30576,100000)):
            a = 3-2*b
            self.assertLess((1-3*b)*F(270715,1000000), e)
            self.assertLess(1+e, 3*(1-b)/2)
            # D,G,P, clauses lost, minimum black lost, exposures,
            # available charge at current weight one
            for d,g,r,n,l,c,cap in [
                (1,0,0,2,1,3,0), (1,0,0,2,1,6,0),
                (2,0,0,4,2,6,0), (2,0,1,3,1,2,0),
                (3,0,0,6,2,6,price*floor),
                (1,1,0,2,1,2,0), (2,1,0,4,2,4,price*floor),
                (2,0,1,3,1,2,0), (2,0,0,3,1,3,price*(1+floor)),
                (1,0,0,1,0,2,price),
                (1,2,0,2,2,5,5*e), (1,2,0,2,2,4,4*e)]:
                self.assertLessEqual(a*d+b*g-r-1-n+c*e,cap)
                self.assertLessEqual(d+g-r-1-l,0)

    def test_witnesses(self):
        # Enumerate all extensions after each indicated restriction.
        def check(old, fixed, goods, booked, pool, answer):
            left = [c for c in old if not c & fixed and
                    not any(pair <= c for pair in booked)]
            new = [c-goods for c in left] + booked
            self.assertTrue(all(new))
            self.assertFalse(any(c & fixed for c in new))
            live = set.union(pool,*old) - fixed - goods
            for bits in product((0,1), repeat=len(live)):
                ones = fixed | {x for x, bit in zip(live,bits) if bit}
                if all(c & ones for c in new):
                    self.assertTrue(all(c & ones for c in old))
                    self.assertEqual(bool(pool & ones),answer)
        unit = [{0,1,2},{3,4,5},{0,3}]
        check(unit,{0},{1},[],{1},False)
        check(unit,{0},{1,6},[],{1,6},False)
        check(unit,{3},set(),[{1,2}],{1,2},True)
        check(unit+[{1,6,7}],{1,3},{6},[],{6},False)
        check(unit+[{1,6,7},{6,8},{8,9,10}],{1,3,8},set(),[],{1},True)
        check([{0,1,2},{3,1,5},{0,3}],{1},set(),[{0,3}],{1},True)
        check(unit+[{1,6,7,8}],{0},{2,6},[],{2,6},False)
        check([{0,1,2},{0,3,4,5}],{0},{1,3},[],{1,3},False)
        double = unit + [{1,4}]
        check(double,{0,4},set(),[],{0},True)
        check(double+[{2,5}],{0,4},set(),[{2,5}],{0},True)
        check(double,{0,4},{2},[],{2},False)
        check([{0,1,2},{3,4,2},{0,3},{1,4}],{2},set(),[{0,3},{1,4}],{2},True)
        check(double+[{2,6,7}],{2,3},set(),[{1,4}],{2},True)
        other = [{2,6,7},{8,9,10},{6,8}]
        check(double+other,{2,3,8},set(),[{1,4}],{2},True)
        check(double+other+[{7,9}],{2,3,8},set(),[{1,4},{7,9}],{2},True)
        check(double+[{2,6,7}],{2,3},{6},[{1,4}],{6},False)
        check(double,{2,3},set(),[{1,4}],{2,6},True)

    def test_cross(self):
        base = [set(range(i,i+4)) for i in range(0,16,4)]
        def unit(side,x):
            return [{8*side,x,x+1},{8*side+4,x+2,x+3},{x,x+2}]
        units = [unit(0,16),unit(1,20)]
        for i in range(300):
            for side in range(2):
                x,z = sorted(units[side][2])
                hit = {x+1,z}
                live = base + units[0] + units[1]
                self.assertEqual([c for c in live if not c & hit],
                                 base + units[1-side])
            units[i%2] = unit(i%2,24+4*i)

    def test_repeat(self):
        base = [{0,1,2,3},{4,5,6,7}]
        fixed = set()
        for i in range(300):
            x,y,u,v = range(8+4*i,12+4*i)
            old = base + [{0,x,y},{4,u,v},{x,u}]
            self.assertFalse(any(c & fixed for c in old))
            for hit in ({y,u},{v,x}):
                self.assertEqual([c for c in old if not c & hit],base)
                self.assertTrue(all(c & (hit | {0,4}) for c in old))
            fixed |= {y,u}
        self.assertEqual(len(fixed),600)
