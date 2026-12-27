"""Finite local checks for PORT_STARS.md, independent of actual tree paths."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase
from test_matched_triples import mass

Q = {0,1,2,3}
leaves = [{i,2*i+2,2*i+3} for i in range(1,4)]
star = [Q]+leaves
old = star+[{0,10}]


def check(before, query, answer, after, fixed=(), goods=(), bookings=()):
    fixed,goods = set(fixed),set(goods)
    out = after+list(bookings)
    assert fixed.isdisjoint(goods)
    assert all(c and c.isdisjoint(fixed|goods) for c in out)
    assert all(sum(x in c for c in out)<=2 for x in set.union(set(),*out))
    assert all(sum(x in c for c in out)==1 for p in bookings for x in p)
    def covered(c):
        return bool(c & fixed) or any(a<=c for a in out)
    assert all(covered(c) for c in before)
    assert covered(query) if answer else query<=goods


class Stars(TestCase):
    def test_probability(self):
        p = F(190983,1000000)
        q = 1-p
        f,g = 1-q*q,1-q**3
        group = [{x-1 for x in clause} for clause in [Q-{0}]+leaves]
        prob = mass(group,p)
        self.assertEqual(prob,g**3-q**3*f**3)
        self.assertGreater(16*prob,F(1316,1000))
        self.assertGreater((16*prob)**200,2**61)
        self.assertGreater((2*f)**100*2**61,1)
        self.assertGreater(2*f*(16*prob)**2,1)

    def test_core(self):
        for b in (F(30575,100000),F(30576,100000)):
            e,r = F(23,1000),F(305,1000)
            self.assertLess(-2*b+r+3*e,0)
            self.assertLess(-b-r+3*e,0)
            for j in (1,2):
                self.assertLessEqual(3-2*b+j*b-3,0)
                self.assertLessEqual(j-2,0)
        for x in Q:
            check(old,{x},True,[c for c in old if x not in c],fixed={x})
        check(old,{10},False,leaves,fixed={0},goods={10})
        check(old,{10},True,star,fixed={10})
        for x in range(1,4):
            only = [c for c in leaves if x in c]
            self.assertEqual(len(only),1)
            self.assertTrue(all(c.isdisjoint(only[0]) for c in leaves if x not in c))

    def test_private(self):
        for leaf in leaves:
            a, = Q & leaf
            remaining = [Q-{a},{0,10}]+[c for c in leaves if c!=leaf]
            check(old,leaf-{a},True,remaining,bookings=[leaf-{a}])
            for x in leaf-{a}:
                check(old,{x},True,remaining,fixed={x})
                for tested in ({x},{x,11}):
                    check(old,tested,False,remaining,goods=tested,bookings=[leaf-{x}])
                # A subset hit attaches a leaf, allowing the center cut.
                for y in (10,11):
                    check(old,{x,y},True,remaining+[leaf,{x,y}])
        for n in (2,3):
            for xs in combinations(range(4,10),n):
                touched = [c for c in leaves if set(xs)&c]
                if n==2 and len(touched)==1:
                    continue
                for leaf in touched:
                    a, = Q & leaf
                    check(old,set(xs),True,[Q-{a}]+old[1:]+[set(xs)])

    def test_two_stars(self):
        second = [{x+10 for x in c} for c in star]
        both = old+second
        check(both,{0},True,leaves+second,fixed={0})
        for u,v in product(range(4,10),range(14,20)):
            c = [Q-{(u-2)//2}]+old[1:]+[second[0]-{10+(v-12)//2}]+second[1:]
            check(both,{u,v},True,c+[{u,v}])
        # Attach the prepared end of the old edge to another saturated Q.
        check(old+[{x+11 for x in c} for c in star],{10,11},True,
              old+[{x+11 for x in c} for c in star]+[{10,11}])
