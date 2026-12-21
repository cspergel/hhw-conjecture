"""Independent finite checks of the terminal and joint-payment calculations."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from math import prod
from unittest import TestCase


def lg(z):
    return z.ln()/D(2).ln()


def atom_max(p, e, a, zero):
    weights = []
    for u, v, w in product((0, 1), repeat=3):
        if not ((u or v or w) and (u or e) and (v or a)):
            continue
        if zero is not None and (u, v, w)[zero]:
            continue
        count = u+v+w
        weights.append(p**count*(1-p)**(3-count))
    if weights:
        return max(weights)/sum(weights)


class Terminal(TestCase):
    def test_states_and_counterexample(self):
        p = F(191, 1000)
        for e, a, zero in product((0, 1), (0, 1), (None, 0, 1)):
            mass = atom_max(p, e, a, zero)
            if mass is not None:
                self.assertLessEqual(mass, 1-p)
        self.assertEqual(atom_max(p, 0, 0, None), 1-p)
        self.assertEqual(atom_max(p, 0, 0, 2), 1)

    def test_multiple_returns(self):
        first = (F(5, 4), F(3, 4))
        double = (F(5, 4), F(1, 4))
        second = (F(5, 3), F(1, 3))
        def cost(row):
            return (prod(h for h, _ in row)+prod(m for _, m in row))/2
        self.assertEqual(cost([first, first]), F(17,16))
        self.assertEqual(cost([first, double]), F(7,8))
        self.assertEqual(cost([second, second]), F(13,9))
        self.assertEqual(first[1]*second[0], double[0])
        self.assertEqual(first[1]*second[1], double[1])
        for row in product((first, double, second, (F(1), F(1))), repeat=5):
            h = prod(w[0] for w in row)
            m = prod(w[1] for w in row)
            self.assertEqual(h/cost(row)+m/cost(row), 2)
        self.assertGreater(cost([first]*2), 1)  # raw product overpays

    def test_private_masses(self):
        pairs = [(F(5,4), F(3,4)), (F(5,4), F(1,4)), (F(5,3), F(1,3)), (F(1), F(1))]
        for h, m in pairs:
            c = h/2 + m
            self.assertEqual(h/(2*c)+m/c, 1)
            self.assertLessEqual(c, F(3,2))
        # A hit terminates inspection. Sum over all stopped paths of 4 groups.
        for order in product(pairs, repeat=4):
            total, live = 0, F(1)
            for h, m in order:
                total += live*h/(h+2*m)
                live *= 2*m/(h+2*m)
            self.assertEqual(total+live, 1)

    def test_margin(self):
        with localcontext() as ctx:
            ctx.prec = 60
            p = (3-D(5).sqrt())/4
            q = 1-p
            nu = q*(1-q*q)/(1-q**3)
            m = p*q*q/(1-q**3)
            h = q*(1-nu)
            c = p/(h+p*(nu-h))
            x = (2-p)/(4-p)
            v = (1-x)/2
            value = p*x/(2-p)+lg(D('1.25'))*(1-x-v)-lg(D(5))*m*(1-x/nu-c*v)
            self.assertGreater(value, D('.0925159'))
            self.assertGreater(value-lg(D(17)/16)/20, D('.08814'))
            self.assertGreater(D('.08814'), -lg(2*(1-q**3)))
            self.assertLess(value-lg(D(17)/16)*D('.055'), -lg(2*(1-q**3)))
