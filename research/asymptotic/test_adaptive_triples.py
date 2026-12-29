"""Adaptive histories of ADAPTIVE_TRIPLES.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

from test_hidden_triples import alpha,t
from test_group_width import net


def solve(last,r):
    # A padding hit leaves the new triple active. A padding miss
    # can end the chain or create a forced first member.
    stages=[last]
    for prob in reversed(r):
        yes=1+t.lg(prob)
        no=1+t.lg(1-prob)
        future=stages[-1]
        stages.append([min(yes+y,alpha*(yes+x)+(1-alpha)*no)
                       for x,y in zip(future,future[1:])])
    return list(reversed(stages))


class Interrupted(TestCase):
    def test_adaptive(self):
        r=list(map(F,('.495','.487','.472')))
        pi=F('.78')
        last=[net(i,0,3-i,3-i,pi) for i in range(4)]
        stages=solve(last,r)
        for row in stages:
            print([round(float(v),7) for v in row])
        self.assertGreater(stages[0][0],F('.00032'))
        self.assertTrue(all(-1<v<F(".1369") for row in stages for v in row))
        for a in product((0,1),repeat=3):
            mass=F(1)
            total=0
            for j,bit in enumerate(a):
                h=F(1) if bit else alpha
                total+=mass*(1+h*t.lg(r[j])+(1-h)*t.lg(1-r[j]))
                mass*=h
            self.assertGreater(total+mass*last[sum(a)],F('.00032'))
