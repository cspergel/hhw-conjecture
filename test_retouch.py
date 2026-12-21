"""Scalar bounds and finite negative-return checks for RETOUCH.md."""
from decimal import Decimal as D, localcontext
from itertools import product
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


def f(y):
    return 1+y*lg(y)+(1-y)*lg(1-y)


class Retouch(TestCase):
    def test_constants_and_groups(self):
        with localcontext() as ctx:
            ctx.prec = 55
            p = (3-D(5).sqrt())/4
            q, x, v = 1-p, (2-p)/(4-p), p/(2-p)
            nu, b = q*(1-q*q)/(1-q**3), (1-x)/2
            e = 1-x/nu
            r = e/b
            self.assertGreater(1-f(r), r)
            self.assertGreater(e, D('.0565303'))
            self.assertLess(abs(q*(1-nu)*(1-e)-b), D('1e-48'))
            self.assertTrue(p < 1-1/(2*q) < 1)
            t = (nu-x)/b
            self.assertLess(abs(t-nu*r), D('1e-48'))

            def gamma(k):
                mean = (p*k+v)/(k+1)
                return lg(2/(2-p))-(k+1)*(mean*lg(mean/p)+(1-mean)*lg((1-mean)/q))
            g = gamma(12)
            s = lg(t/(1-t))+g
            a = f(t)+g*t-s*t
            self.assertTrue(0 < a < D('.128'))
            self.assertLess(s, D('-.125'))
            for k in range(1, 8):
                self.assertGreater(f(D('.266')*D('.595')**(k-1)), k*a)
                val = 1-lg(1+2**(-k*(g-s/nu**(k-1))))
                if k == 1:
                    self.assertLess(abs(val-a), D('1e-48'))
                else:
                    self.assertGreater(val, k*a)
            target = -lg(2*(1-q**3))
            base = f(x)+b*f(t)
            self.assertGreater(base+g*nu, D('.0878795'))
            self.assertGreater(D('.0878795'), target)
            self.assertLess(base+gamma(11)*nu, target)

    def test_pair_after_pooled_miss(self):
        # Two returning triples, one shared or two distinct mask items.
        for same, first, second in product((False, True), (1, 2), (1, 2)):
            patterns = set()
            for a, b, i, j in product(range(1, 8), range(1, 8), range(2), range(2)):
                if same and i != j:
                    continue
                if not (i or a & 3 == 3) or not (j or b & 3 == 3):
                    continue
                if a & first or b & second:
                    continue
                self.assertEqual((i, j), (1, 1))
                patterns.add((a, b))
            self.assertEqual(patterns, {(a, b) for a in range(1, 8)
                                        for b in range(1, 8) if not (a & first or b & second)})

    def test_exact_layer_implication(self):
        # Bit 0 is required positive. With count 2 the OR of bits 1,2
        # is implied but has reference probability 0.36 before the count.
        with localcontext() as ctx:
            ctx.prec = 50
            law = {word: D('.2')**word.bit_count()*D('.8')**(2-word.bit_count())
                   for word in range(4)}
            layer = [word for word in law if word.bit_count() == 1]
            hit = sum(prob for word, prob in law.items() if word)
            self.assertEqual(hit, D('.36'))
            self.assertTrue(all(layer))
            old = sum(lg(D('.5')/law[w])/2 for w in layer)
            conditional = sum(lg(D('.5')/(law[w]/hit))/2 for w in layer)
            self.assertGreater(conditional, 0)
            self.assertGreater(old, conditional)
            self.assertLess(abs(old-conditional+lg(hit)), D('1e-45'))
