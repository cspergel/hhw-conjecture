"""Exact elimination of the remaining M and unpaid-contact counts in FLOOR.md."""
from fractions import Fraction as F
from unittest import TestCase


class Floor(TestCase):
    def test_no_crossing(self):
        g = F('.00403')
        keep = 1-2*g/F('.03')
        self.assertGreater(keep,0)
        a = keep*(240-F('25.278'))/1690+F('.00029')-F('.037')-g
        b = keep*F('28.6585')/1690
        self.assertGreater(a,F('.05217'))
        self.assertLess(b,F('.01241'))
        self.assertGreater(a-b*F('3.2'),F('.01249'))
        self.assertGreater(a/(F('.558')+b),F('.09147'))
        self.assertLess(F('.558')*F('.09147'),a-b*F('.09147'))
