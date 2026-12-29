"""Constants and an exact count-preserving private hit for CLEAN_COUNT.md."""
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase
from test_padding_odds import log,ln


class CleanCount(TestCase):
    def test_private_weights(self):
        fee=F('.01717816')/F('.38')
        words=[tuple(w for w in range(1,8) if w.bit_count()==k) for k in range(4)]
        for v in product(range(1,4),repeat=3):
            cases=list(product(*(words[i] for i in v)))
            chosen=[w for w in cases if any(a&1 for a in w)]
            prob=F(len(chosen),len(cases))
            self.assertEqual(prob,1-prod(1-F(k,3) for k in v))
            self.assertGreaterEqual(prob,F(19,27))
            self.assertGreater(1+log(prob)-9*fee,3*F('.027'))
            self.assertEqual({tuple(a.bit_count() for a in w) for w in chosen},{v})

    def test_observations(self):
        unit=F('.027')
        z=F('.055')
        r=F('.98')
        loss=F('.01717816')
        l2=ln(F(2))[1]
        self.assertGreater(2*F('.27')**2-11*F('.041')**2,r*F('.09')*l2)
        self.assertGreater(r*F('.09')-loss,2*unit)
        self.assertGreater(r*(F('.79944')-F('.637'))**2-loss+z*F('.58')*F('.637'),unit)
        self.assertLess(-2*r*(F('.79944')-F('.637'))+z*F('.58'),0)
        self.assertGreater(2*F('.2')**2/l2,2*unit)
        self.assertGreater(2*F('.094')**2/l2+2*z*F('.3'),2*unit)
        self.assertGreater(z/2-z*z*l2/8,unit)
        self.assertGreater(2*F('.175')**2/l2,2*unit)

    def test_terminal(self):
        # Relative to a single-defective word the all-one word can only
        # have smaller product probability. There is another singleton.
        ratio=(F('.184')/F('.816'))/(F('.222')/F('.778'))
        self.assertLess(1/(1+ratio),F('.6'))
