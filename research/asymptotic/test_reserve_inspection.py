"""Checks for RESERVE_INSPECTION.md."""
from fractions import Fraction as Q
from math import comb
from random import Random
from unittest import TestCase
from test_layer_replay import tree


class Inspection(TestCase):
    def test_adaptive(self):
        rng = Random(8313)
        seen = set()
        for g in range(3,10):
            full = (1<<g)-1
            for _ in range(5):
                nodes = {}
                leaves = tree(list(range(1<<g)),full,rng,nodes)
                for p in (Q(1,4),Q(1,2),Q(2,3)):
                    total = Q(0)
                    for word,path in leaves:
                        goods = exposed = attempts = doubles = excess = multi = 0
                        for i,hit in enumerate(path):
                            q = nodes[path[:i]] & ~goods
                            if (word&q).bit_count()>=2:
                                multi += 1
                            todo = q & ~exposed
                            before = attempts
                            while todo.bit_count()>=2:
                                attempts += 1
                                x = todo & -todo
                                exposed |= x
                                todo ^= x
                                if word&x:
                                    y = todo & -todo
                                    exposed |= y
                                    todo ^= y
                                    if word&y:
                                        doubles += 1
                                        break
                            seen.add(attempts-before)
                            if not hit:
                                excess += q.bit_count()-1
                                goods |= q
                            self.assertLessEqual(excess,attempts-doubles)
                            self.assertLessEqual(doubles,multi)
                        self.assertLessEqual(attempts,g)
                        # exp(-z)=1/2
                        weight = p**word.bit_count()*(1-p)**(g-word.bit_count())
                        total += weight*(1-p*p/2)**(-attempts)*Q(1,2)**doubles
                    self.assertLessEqual(total,1)
        self.assertGreaterEqual(max(seen),4)

    def test_conversion(self):
        for j0 in range(4,70):
            for c in range(j0//4):
                j = j0-2*c
                g = j+10
                self.assertGreaterEqual(j-2,Q(j0,2))
                self.assertEqual((g-2)-(j-2),g-j)
        self.assertGreater(Q(1,2)*Q(1,10**10)**2,Q(1,10**22))
        self.assertGreater(Q(1,10**8)/4,6*Q(1,10**22))

    def test_pair_ratio(self):
        for g in range(4,11):
            for j in range(1,g-1):
                self.assertEqual(Q(comb(g-2,j-2) if j>=2 else 0,comb(g-2,j)),
                                 Q(j*(j-1),(g-j)*(g-j-1)))
