"""Finite checks for RESERVOIR.md. No cross-imports from other test files."""
from decimal import Decimal, localcontext
from fractions import Fraction
from itertools import product
from math import comb
from unittest import TestCase


def lg(x):
    return x.ln() / Decimal(2).ln()


def divergence(x, y):
    ans = Decimal(0)
    if x:
        ans += x * lg(x / y)
    if x != 1:
        ans += (1-x) * lg((1-x) / (1-y))
    return ans


class Reservoir(TestCase):
    def test_atoms_and_feasible_counts(self):
        # Original reservoir patterns, including both single orientations.
        for p in (Fraction(19, 100), Fraction(1, 5)):
            q = 1-p
            for r, f in product(range(4), repeat=2):
                m = r+f
                seen = set()
                total = 0
                for pairs in product((1, 2, 3), repeat=r):
                    for free in product((0, 1), repeat=f):
                        bits = tuple(int(x == 3) for x in pairs) + free
                        t = sum(bits)
                        before = sum(x.bit_count() for x in pairs) + sum(free)
                        self.assertEqual(before-r, t)
                        original = p**before * q**(2*r+f-before) / (1-q*q)**r
                        new = p**t * q**(m-t)
                        self.assertEqual(new, (2-p)**r * original)
                        total += original
                        seen.add(bits)
                self.assertEqual(total, 1)
                self.assertEqual(len(seen), 2**m)
                for t in range(m+1):
                    self.assertEqual(sum(sum(b) == t for b in seen), comb(m, t))

    def test_divergence_and_no_goods(self):
        with localcontext() as ctx:
            ctx.prec = 45
            p = (3-Decimal(5).sqrt())/4
            q, v = 1-p, p/(2-p)
            tol = Decimal('1e-39')
            for r, f in product(range(5), range(7)):
                m = r+f
                s = (p*f+v*r)/m if m else p
                # One untouched triple and all bits forced defective.
                self.assertGreaterEqual(-lg(s**m * p**3/(1-q**3)), r+Decimal('.038'))
                if m == 0:
                    self.assertEqual(1, comb(m, 0))
                    self.assertEqual(m*divergence(s, p), 0)
                    continue
                for t in range(m+1):
                    prob = comb(m, t)*s**t*(1-s)**(m-t)
                    cost = -lg(prob)
                    bound = lg(Decimal(m+1)) + m*divergence(Decimal(t)/m, s)
                    self.assertLessEqual(cost, bound+tol)
                    self.assertLessEqual(bound, lg(Decimal(m+1)) +
                                         (t-m*s)**2/(m*v*q*Decimal(2).ln()) + tol)
                    ratio = lg((s/p)**t*((1-s)/q)**(m-t))
                    identity = m*divergence(s, p) + (t-m*s)*lg(s*q/((1-s)*p))
                    self.assertLess(abs(ratio-identity), tol)

    def test_three_free_per_pair(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-Decimal(5).sqrt())/4
            q, v = 1-p, p/(2-p)
            delta = lg(2/(2-p))
            gains = [delta-(f+1)*divergence((f*p+v)/(f+1), p) for f in range(11)]
            self.assertLess(abs(gains[0]-v), Decimal('1e-45'))
            self.assertTrue(all(a < b for a, b in zip(gains, gains[1:])))
            gamma = gains[3]
            self.assertGreater(gamma, Decimal('.13602170'))
            x = (2-p)/(4-p)
            n, m = q*(1-q*q)/(1-q**3), q*q*p/(1-q**3)
            h, b, e = p*q/(1-q**3), (1-x)/2, 1-x/n
            j = p*(n*e+h*(1-e)-b)/(h+(n-h)*p)
            z = ((q-Decimal('.5'))*b-(q*n-m)*(e-j))/(m+q*q*h/p)
            w = Decimal('.038')

            def score(gain):
                return 1+x*lg(x)+(1-x)*lg(1-x)+gain*x+min(w*e, w*j+gain*n*z)

            self.assertGreater(score(gamma), Decimal('.0716535'))
            self.assertLess(score(gains[2]), lg(4/(4-p)))
            self.assertGreater(score(gamma), lg(4/(4-p)))
            self.assertLess(score(delta), Decimal('.076011'))
