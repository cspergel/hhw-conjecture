"""Finite checks for HIDDEN_INSPECTION.md."""
from fractions import Fraction as Q
from math import comb
from random import Random
from unittest import TestCase
from test_layer_replay import tree


def inspect(x,n,nodes):
    known = goods = G = B = 0
    pending = []
    path = ()
    while path in nodes:
        query = nodes[path]
        hit = bool(query&known&x) or any(query&u==u for u in pending)
        for u in list(pending):
            if not hit and u&query:
                pending.remove(u)
                known |= u
                hit = bool(u&query&x)
                B += hit
        rest = query & ~known
        while not hit and rest:
            first = rest&-rest
            rest ^= first
            if not rest:
                known |= first
                hit = bool(first&x)
                break
            second = rest&-rest
            rest ^= second
            pair = first|second
            k = (pair&x).bit_count()
            G += 2-k
            if k==1:
                pending.append(pair)
            else:
                known |= pair
            hit = k>0
            B += k==2
        assert hit==bool(query&x)
        path += (hit,)
    return G,B,len(pending)


class Hidden(TestCase):
    def test_identity(self):
        rng = Random(587)
        for n in range(3,10):
            for j in range(1,n):
                p = Q(j,n)
                q = 1-p
                # Set q exp(a)+p = 1+p/4 and solve for exp(-z).
                A = 1+p/(4*q)
                Z = (1/(q*A+p)-q*A)/p
                r = (1+Z)/2
                self.assertTrue(0<Z<1)
                self.assertEqual((q*A+p)*(q*A+p*Z),1)
                nodes = {}
                leaves = tree([x for x in range(1<<n) if x.bit_count()==j],
                              (1<<n)-1,rng,nodes)
                total = actual = 0
                for x in range(1<<n):
                    G,B,U = inspect(x,n,nodes)
                    total += p**x.bit_count()*q**(n-x.bit_count())*A**G*Z**B*r**U
                self.assertEqual(total,1)
                for x,path in leaves:
                    G,B,U = inspect(x,n,nodes)
                    self.assertEqual(U,0)
                    goods = excess = 0
                    hits = []
                    for i,hit in enumerate(path):
                        query = nodes[path[:i]]
                        if hit:
                            hits.append(query&x)
                        else:
                            excess += (query&~goods).bit_count()-1
                            goods |= query
                    C = len(hits)-len({u for u in hits if u.bit_count()==1})
                    self.assertLessEqual(B,C)
                    self.assertLessEqual(excess,G)
                    actual += A**excess*Z**C
                self.assertLessEqual(actual,(n+1)*comb(n,j))
