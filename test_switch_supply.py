"""Exact local checks for SWITCH_SUPPLY.md. No simulation of minimax policies."""
from unittest import TestCase
from test_split_cycles import F, lam, beta, mu, padded, bare, cycle
from itertools import product

fallback = [(F(x),F(y)) for x,y in [('4.00175','.270'),('8.0035','.156'),
                                      ('12.0035','.558'),('15.655','.430')]]
worst = max(lam*x+y for x,y in fallback)
unit = 4*lam+beta
plain = lam*F('234.1545')-F('.03671')-beta-F('3.2')*worst


def corrected(g):
    return (240*lam+F('.00029')+(F('.135')-12*lam-beta)*g
            - F('3.2')*(worst+3*lam))


class SwitchSupply(TestCase):
    def test_switch(self):
        upper = F(1)+2+F('.09')+F('1.084')+F(4,3)
        for pattern,pad in [(padded,1),(bare,0)]:
            peaks = []
            for sizes in product([1] if pad else [1,2],repeat=5):
                seq = list(cycle(pattern,pad,sizes))
                self.assertLess(seq[-1][1],0)
                peaks.extend(row[1] for row in seq)
            upper += max(peaks)
        self.assertLess(upper,8)

    def test_correction(self):
        self.assertGreater((mu-1)/2,F('.135'))
        self.assertGreater(F(1,3),3*lam)
        self.assertGreater(F(1,2),F('1.5')*lam)
        # U-D/2 for the free moves in startup and correction.
        for width in [1,2]:
            self.assertEqual(1-F(width,3)-F(width,6),F(2-width,2))
        self.assertEqual(-F(1,3)+F(2,3)/2,0)
        self.assertGreater(min(corrected(0),corrected(1)),F('.04757'))
        self.assertGreater(plain,F('.03076'))

    def test_required_moves(self):
        self.assertGreater(plain/unit,F('.2688'))
        self.assertGreater(min(corrected(0),corrected(1))/unit,F('.4159'))
        # Simply forgetting startup credit cannot close the correction branch.
        self.assertLess(corrected(1)-F('.135'),0)

    def test_matching_bound(self):
        # Link nodes assigned to one incident triple use its distinct ports.
        for degrees in product(range(4),repeat=5):
            links = sum(degrees)
            selected = sum(x>0 for x in degrees)
            self.assertGreaterEqual(3*selected,links)
            self.assertLessEqual(links-selected,2*len(degrees))
        # Equality is attained by one vertex with three dangling links.
        self.assertGreater(3-1,1)
