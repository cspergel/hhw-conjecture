"""Finite checks for POOLS.md. Standard library only."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


def deficit(x):
    if x in (0, 1):
        return D(1)
    return 1+x*lg(x)+(1-x)*lg(1-x)


class Pools(TestCase):
    def test_scalar_bounds(self):
        with localcontext() as ctx:
            ctx.prec = 60
            p = (3-D(5).sqrt())/4
            q, x, v = 1-p, (2-p)/(4-p), p/(2-p)
            b, nu = (1-x)/2, q*(1-q*q)/(1-q**3)
            t, mean = (nu-x)/b, (12*p+v)/13
            gamma = lg(2/(2-p))-13*(mean*lg(mean/p)+(1-mean)*lg((1-mean)/q))
            slope = lg(t/(1-t))+gamma
            intercept = deficit(t)+gamma*t-slope*t
            minimum = 1-lg(1+2**(1+4*slope/nu**3))
            self.assertGreater(minimum, D('.529'))
            self.assertGreater(D('.529'), 4*intercept)
            self.assertLess(q/(2-p), D('.448'))
            y = D('.448')**3
            self.assertGreater(deficit(y)-y, D('.473'))
            self.assertGreater(D('.473'), 3*gamma)
            self.assertGreater(8*intercept, 1)
            self.assertLess(8*(intercept+slope*t), D('.57'))
            self.assertGreater(deficit(t**8), D('.98'))

    def test_mixed_group_exact(self):
        # Enumerate each mark's actual words conditional on exterior mask.
        p = F(191, 1000)
        q = 1-p
        nu = q*(1-q*q)/(1-q**3)
        rows = []
        for mask, pool in product((0, 1), (1, 2, 3, 5, 6, 7)):
            chosen = 1 if pool & 1 else 2
            mass = miss = zero = 0
            for word in range(1, 8):
                if not mask and word & 3 != 3:
                    continue
                w = p**word.bit_count()*q**(3-word.bit_count())
                mass += w
                miss += w*(not word & pool)
                zero += w*(not word & chosen)
            rows.append((miss/mass, zero/mass))
        # Equivalent rows yield the same products.
        for group in product(set(rows), repeat=4):
            prob = F(1)
            for miss, _ in group:
                prob *= miss
            for _, zero in group:
                self.assertLessEqual(prob, nu**3*zero)
        # Negative control: allowing an unprobed third member alone breaks it.
        # With mask zero, both first members are one and the third is free.
        forced = {3: q, 7: p}
        miss3 = sum(w for word, w in forced.items() if not word & 4)
        zero1 = sum(w for word, w in forced.items() if not word & 1)
        self.assertGreater(miss3**4, nu**3*zero1)

    def test_refinement_paths(self):
        # Two four-triple groups, one three-pair group, and a residual bit.
        # Each bit denotes a queried position; the rest of its component is outside.
        counts = [0]*5
        for assignment in range(1 << 12):
            remaining = (1 << 12)-1
            cost = 0
            for i, group in enumerate((15, 240, 1792)):
                self.assertEqual(group & remaining, group)
                if assignment & group:
                    counts[i] += 1
                    cost += 1
                    # Every unexamined completion still hits the original pool.
                    self.assertTrue(assignment & (group | (4095 ^ remaining)))
                    self.assertGreater(assignment, 0)
                    break
                remaining ^= group
            else:
                cost += 1
                counts[3+int(bool(assignment & remaining))] += 1
                self.assertEqual(bool(assignment), bool(assignment & remaining))
            self.assertEqual(cost, 1)
        self.assertEqual(counts, [3840, 240, 14, 1, 1])
        with localcontext() as ctx:
            ctx.prec = 50
            masses = [D(n)/4096 for n in counts]
            net = 1+sum(z*lg(z) for z in masses)
            stepwise = D(0)
            for i in range(3):
                reach = sum(masses[i:])
                y = sum(masses[i+1:])/reach
                stepwise += reach*(deficit(y)-y)
            # The final residual bit is fair and adds zero.
            self.assertLess(abs(stepwise-net), D('1e-45'))

    def test_single_bit_variational_bound(self):
        with localcontext() as ctx:
            ctx.prec = 55
            p = (3-D(5).sqrt())/4
            c = -lg(1-p/2)
            for r in (p, D('.4'), D('.99')):
                # Equality at the law proportional to Q times 2**(-X).
                y = r/(2-r)
                kl = y*lg(y/r)+(1-y)*lg((1-y)/(1-r))
                self.assertLess(abs(kl+y+lg(1-r/2)), D('1e-50'))
                self.assertGreaterEqual(kl+y+D('1e-50'), c)
