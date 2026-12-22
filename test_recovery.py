"""Local comparison checks for RECOVERY.md. No exact-count posterior assumption."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

z = F(235, 1000)
states = {v: z ** sum(v) for v in product((0, 1), repeat=4)
          if any(v[:3]) and (v[0] or v[3])}  # x,a,b,y


def positive(i, event=lambda v: True):
    mass = [w for v, w in states.items() if event(v)]
    return sum(w for v, w in states.items() if event(v) and v[i]) / sum(mass)


def update(prior_zero, probability):
    return prior_zero * probability / (1 - prior_zero + prior_zero * probability)


class Recovery(TestCase):
    def test_thresholds(self):
        A, P = 1 - positive(1), 1 - positive(3)
        self.assertGreater(F('.467') / A, F('.639'))
        self.assertGreater(F('.468') / P, F('.739'))
        self.assertLess(F('.853') ** 2, F('.739'))
        bound_a = (1 + z)**2 / (3 + 3*z + z*z)
        bound_p = (1 + z) / (2 + z)
        self.assertEqual(positive(1, lambda v: v[3]), bound_a)
        self.assertEqual(positive(3, lambda v: v[1]), bound_p)
        self.assertLess(bound_a / (z + bound_a), F('.639'))
        self.assertLess(bound_p / (z + bound_p), F('.739'))
        self.assertLess(bound_p**2 / (z + bound_p**2), F('.639'))
        self.assertLess(positive(3) / (z + positive(3)), F('.639'))

    def test_return_examples(self):
        A, P = 1 - positive(1), 1 - positive(3)
        # Direct confirmation restores the original source marginal.
        self.assertTrue(F('.467') < F('.66')*A < F('.532'))
        self.assertEqual(update(F('.66'), F(1)), F('.66'))
        # A wing hit can enable P -> A without direct pendant confirmation.
        self.assertTrue(F('.468') < F('.77')*P < F('.530'))
        after = update(F('.77'), positive(3, lambda v: v[1]))
        self.assertTrue(F('.467') < after*A < F('.532'))

    def test_rolling(self):
        eta = sum(sum(v)*w for v, w in states.items()) / sum(states.values())
        e = eta - F('1.270715') - F(1, 3)
        h = F(8, 3) - eta
        rows = [(-F(2, 3), -h, 0), (F(1, 3), eta-F(5, 3), 0),
                (0, eta-F(4, 3), 0), (-F(1, 3), 2*eta-F(10, 3), 0),
                (0, e, 1), (0, e, 2), (0, 2*e, 2)]
        prices = [('.113', [557, -330, 41, 339, 279, 548, 558]),
                  ('.682', [0, -318, 243, 363, 327, 596, 652])]
        for multiplier, bounds in prices:
            for (u, d, a), bound in zip(rows, bounds):
                self.assertLess(-u+F('.268705')*a+F('.00030')*F('2.616')
                                +F(multiplier)*d, F(bound, 1000))
        self.assertGreater(h/(h+eta-F(4, 3)), F('.734'))
        self.assertGreater(F('.007')*F('.0002342')/F('.00403')/F('1.097'),
                           F('.000370'))
