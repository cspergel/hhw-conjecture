"""Rational entropy and schedule checks for PENDING_KRAFT.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_marked_return import I, mu, W, h


def entropy(ps):
    return -sum(x*x.log() for x in ps)


def full(m,w,t):
    # Uniform conditional on each of the three weights.
    p = [2-m+t,m-1-2*t,t]
    assert all(x.a>0 for x in p)
    return w-entropy(p)-(1-t)*I(3).log()


class PendingKraft(TestCase):
    def test_rates(self):
        assert __debug__
        s=mu-1
        rows=[
            (1069,full(mu,W,I('.021'))),
            (1160,full(I('1.335'),I('2.78'),I('.033'))),
            (1160,I('1.452')-2*h(I('.21'))),
            (1342,W-1-2*h(s/2)),
            (1391,I('2.78')-1-2*h(I('.1675'))),
            (1391,I('1.452')-1-2*h(I('.21'))),
            (613,2*h(s/2)-1-h(s)),
            (910,2*h(s/2)-1-s),
        ]
        # For a waiting group use the product, since the state is private.
        for w,delta in [(I('2.78'),I('.335')),(I('1.452'),I('.42'))]:
            self.assertLess((w-2-h(delta)).b,I(F(1391*653,10**6)).log().a)
        for factor,cost in rows:
            self.assertLess(cost.b,I(F(factor,1000)).log().a)

    def test_schedule(self):
        marked=F(1342,1000)
        fresh=F(1069,1000)
        ordinary=F(1160,1000)
        single=marked*F(613,1000)
        shared=marked**2/2
        self.assertLess(shared,F('.901'))
        for a,b in product([marked,F(1391,1000)],repeat=2):
            self.assertLess(a*b/2,F('.968'))
        # One forced x on a waiting group. After a fair tree with eight
        # leaves, three repeats, four singletons and one escape.
        self.assertLess(F(1391,1000)*(1+4*F(653,1000)+3*F(1,2))/8,F('.890'))
        self.assertLess(ordinary*(1+marked/2)/2,F('.970'))
        self.assertLess(ordinary**2*(1+(marked/2)**2)/2,F('.976'))
        self.assertLess((marked+4*single+3*marked/2)/8,F('.831'))
        self.assertLess(marked*fresh**5/2,1)
        self.assertGreater(marked*fresh**6/2,1)

    def test_tight_binary(self):
        # A common continuation value is tight for a binary observer
        # when the answer frequencies are proportional to the two costs.
        for a,b in product(range(1,8),repeat=2):
            for x in range(0,11):
                y=10-x
                left=prod([F(10*a,x*(a+b))]*x if x else [])
                right=prod([F(10*b,y*(a+b))]*y if y else [])
                self.assertLessEqual(left*right,1)

    def test_exact_or_example(self):
        # Two fresh groups xbc and XBC, two assigned pads, then x OR X.
        # Every physical question is legal and nonforced on its hit history.
        # The example checks the questions only, not the stop buffer.
        masks=[(1<<0)|(1<<6),(1<<3)|(1<<7),1|8]
        words=[w for w in range(1024) if w.bit_count()==4 and w&7 and w&56]
        for m in masks:
            self.assertEqual({bool(w&m) for w in words},{False,True})
            words=[w for w in words if w&m]
        self.assertTrue(all(w&1 and w&8 for w in words if not w&192))
        self.assertTrue(any((w&9)==9 for w in words))

    def test_interleaving(self):
        # Query x+y, three selector singletons, then x in three cells,
        # b alone in four, stop in one. Bits 7..10 provide spare weight.
        words=[w for w in range(1<<11) if w.bit_count()==5 and w&7]
        for waiting in (False,True):
            # Bit 7 is the old partner, separate from current pad bit 3.
            old=[w for w in words if not waiting or w&129]
            self.assertEqual({bool(w&9) for w in old},{False,True})
            for route in range(8):
                live=[w for w in old if w&9 and ((w>>4)&7)==route]
                self.assertTrue(live)
                bit=1 if route<3 else 2 if route>=4 else 0
                if bit:
                    self.assertEqual({bool(w&bit) for w in live},{False,True})
                restricted=[w for w in live if w&1 and (bit!=2 or not w&2)]
                self.assertTrue(restricted)
