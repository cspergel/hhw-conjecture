"""Finite checks for DISCLOSURE.md, independent of other proof files."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as R
from itertools import product
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


class Disclosure(TestCase):
    def test_posterior_with_overlaps(self):
        # Two positive triples, each with two positive tests masked by
        # its own exterior bit. One extra bit and exterior constraints.
        p = R(191, 1000)
        q = 1-p
        t = p*p/(1-q**3)
        u = q*t/(p+q*t)
        for clauses in ((), (3,), (5,), (5, 6), (7,), (1, 6)):
            counts = [R(0)]*8
            for a, b, outside in product(range(1, 8), range(1, 8), range(8)):
                if any(not outside & mask for mask in clauses):
                    continue
                if not outside & 1 and a & 3 != 3:
                    continue
                if not outside & 2 and b & 3 != 3:
                    continue
                ones = a.bit_count()+b.bit_count()+outside.bit_count()
                counts[outside] += p**ones*q**(9-ones)
            for mask in (1, 2, 3, 5, 6, 7):
                miss = sum(w for i, w in enumerate(counts) if not i & mask)
                cap = u**((mask & 3).bit_count())
                self.assertLessEqual(miss, sum(counts)*cap)
                if not clauses and mask == 3:
                    self.assertEqual(miss, sum(counts)*cap)

    def test_pooled_query_inequality(self):
        with localcontext() as ctx:
            ctx.prec = 60
            alpha, beta = D(100)/101, D('199.25')/101
            r = D('.248')
            bracket = (1-r)**alpha+r**alpha*D(2)**(D('.75')/101)
            self.assertGreater(1-101*lg(bracket), D('.002'))
            self.assertGreater((1-2**(-beta))*2**((2-beta)*2), 3*alpha/4)
            self.assertGreater(1-101*lg(1-alpha/16+2**(-2*beta)), D('.56'))

    def test_shared_item_score(self):
        with localcontext() as ctx:
            ctx.prec = 60
            p = (3-D(5).sqrt())/4
            q, v, x = 1-p, p/(2-p), (2-p)/(4-p)
            n = q*(1-q*q)/(1-q**3)
            h, b, e = p*q/(1-q**3), (1-x)/2, 1-x/n
            t = p*p/(1-q**3)
            self.assertLess(q*t/(p+q*t), D('.248'))
            self.assertLess(abs(h*(1-e)-b), D('1e-55'))
            self.assertTrue(0 < p*(1-e)/(q*e) < 1)
            self.assertTrue(n*q*q < x < n)
            self.assertGreater(n*e+h*(1-e), b)
            self.assertLess(n*e+h*(1-e)-(h+(n-h)*p)*(1-q*q), D('.25070'))
            extra = D('.75')*(b-e)
            score = 1+x*lg(x)+(1-x)*lg(1-x)+v*x+extra
            target = -lg(2*(1-q**3))
            self.assertGreater(score, D('.098435'))
            self.assertGreater(D('.098435'), target)
            self.assertGreater(D('.0709674')+extra*D('.37'), target)
