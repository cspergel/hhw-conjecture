"""Finite checks for DISTINCT.md. No imports from other project tests."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as R
from itertools import product
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


class Distinct(TestCase):
    def test_joint_bound(self):
        p = R(191, 1000)
        q = 1-p
        nu, m, h = q*(1-q**2)/(1-q**3), q*q*p/(1-q**3), q*p/(1-q**3)
        c = p/(h+p*(nu-h))
        for clauses, mask in product(((), (3,), (1, 6), (3, 5), (7,), (2, 5)),
                                     (0, 2, 4, 6)):
            mass = u = b = z = 0
            for triple, outside in product(range(1, 8), range(8)):
                if not all(outside & clause for clause in clauses):
                    continue
                k = triple.bit_count()+outside.bit_count()
                w = p**k*q**(6-k)
                first = bool(triple & 1 or outside & 1)
                second = bool(triple & 2 or outside & mask)
                mass += w
                u += w*(not first)
                b += w*(first and not second)
                z += w*(first and second and not triple & 3)
            self.assertLessEqual(z, m*(mass-u/nu-c*b))
            if not clauses:
                self.assertEqual(z, m*(mass-u/nu-c*b))
        # If both masks use the same independent bit the bound fails.
        self.assertGreater(m*p, m*(1-q-c*h*q))

    def test_payments(self):
        self.assertEqual(R(5, 4)+R(3, 4), 2)
        self.assertEqual(R(5, 3)+R(1, 3), 2)
        self.assertLessEqual(R(5, 4)+R(1, 4), 2)
        for u1, u2, pad1, pad2, reverse, both in product(range(2), repeat=6):
            i, j = (u2, u1) if reverse else (u1, u2)
            if both:
                reward = R(5, 4) if i or j or pad1 else R(1, 4)
            elif i or pad1:
                reward = R(5, 4)
            else:
                reward = R(3, 4)*(R(5, 3) if j or pad2 else R(1, 3))
            self.assertGreaterEqual(reward, R(5, 4) if u1 or u2 else R(1, 4))

    def test_scores(self):
        with localcontext() as ctx:
            ctx.prec = 60
            p = (3-D(5).sqrt())/4
            q, v = 1-p, p/(2-p)
            nu, m, h = (q+q*q)/(1+q+q*q), q*q/(1+q+q*q), q*(1-q)/(1-q**3)
            c = p/(h+p*(nu-h))
            a, loss = lg(D('1.25')), lg(D(5))

            def payment(x, b):
                return a*(1-x-b)-loss*m*(1-x/nu-c*b)

            def score(x, b):
                return 1+x*lg(x)+(1-x)*lg(1-x)+v*x+payment(x, b)
            self.assertLess(-a+loss*m*c, 0)
            self.assertLess(payment(D('.1'), 0), D('-.22'))
            self.assertGreater(-a+loss*m/nu, 0)
            x = (2-p)/(4-p)
            b = (1-x)/2
            e = 1-x/nu
            self.assertTrue(p < e < 1)
            self.assertTrue(p < 1-b/(h+(nu-h)*e) < 1)
            self.assertGreater(score(x, b), D('.0943301'))
            low = D('.47')
            self.assertGreater(lg(low/(1-low))+v+loss*m*(1/nu-c), 0)
            self.assertGreater(score(low, 1-low), D('.0880703'))
            self.assertGreater(D('.0880703'), -lg(2*(1-q**3)))
            for e, bound in [(p/(1-q**12), '.0911994'), (p, '.0977822')]:
                first = nu*(1-e)
                second = h*(1-e)+(nu-h)*q*e
                self.assertGreater(first, low)
                self.assertGreater(score(first, second), D(bound))
