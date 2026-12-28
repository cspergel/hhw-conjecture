"""Directed bounds and small logical checks for PAIR_EXIT.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import P,Q,lg
from test_switch_exit import independent,E


class PairExit(TestCase):
    def test_root(self):
        lo,hi=F('.42452'),F('.42454')
        # -lg(1/r) is an upper logarithm.
        self.assertLess(1-(Q-E)*lg(1/lo),0)
        self.assertGreater(1+Q*lg(hi),0)
        self.assertGreater(P*lg(1/(1-lo)),F('.1522'))
        self.assertLess(-(P+E)*lg(1-hi),F('.1523'))
        self.assertGreater(1+lg(1-hi)-P-E,0)
        self.assertGreater((Q-E-hi)/(Q*(1-lo)),F('.825'))
        self.assertLess((Q-lo)/((Q-E)*(1-hi)),F('.827'))

    def test_favorable(self):
        r=F('.7')
        self.assertGreater(independent(r),F('.2519'))
        self.assertGreater((P+E)*lg(1-r),F('-.3318'))
        self.assertGreater(57*2519-43*3318,0)

    def test_hidden_rows(self):
        # x,b,c have masks 1,2,4. x hit with assigned pool 3,
        # b missed with assigned pool 6. c is queried next.
        seen=set()
        for y in range(16):
            if y&6:
                continue
            words=[w for w in range(1,8) if (w&1 or y&3) and not w&2]
            self.assertEqual(words,[1,4,5] if y&3 else [1,5])
            seen.add(tuple(words))
            for v in range(16):
                neg=[w for w in words if not (w&4 or v&y)]
                self.assertEqual(neg,[] if v&y else [1])
        self.assertEqual(len(seen),2)
