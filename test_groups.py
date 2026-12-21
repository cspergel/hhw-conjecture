"""Finite checks for GROUPS.md. No project imports."""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from itertools import product
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


def f(x):
    return 1 + x*lg(x) + (1-x)*lg(1-x)


def B(t):
    return 1-lg(1+2**(-t))


class Groups(TestCase):
    def test_prices(self):
        with localcontext() as ctx:
            ctx.prec = 60
            p = (3-D(5).sqrt())/4
            q, x, v = 1-p, (2-p)/(4-p), p/(2-p)
            nu, m, h = q*(1-q*q)/(1-q**3), p*q*q/(1-q**3), p*q/(1-q**3)
            b, c = (1-x)/2, p/(h+p*(nu-h))
            a, weight = D('.22146'), D('1.215')
            rates = [weight, D('1.5'), D('1.84')]
            for k, rate in enumerate(rates, 1):
                self.assertLessEqual(rate*q**(k-1), weight)
                self.assertGreater(B(k*B(rate)), k*a)
            w = q/(2-p)
            z = p*(2-p)**2/(q+p*(2-p)**2)
            r = p*(2-p)/q
            d = 2*r/(1+2*r)
            for l, other in product(rates, repeat=2):
                target = B(l)+B(other)
                y = w*w*z
                self.assertGreater(w*w*lg(y/(1-y))+(l+other)*w, 0)
                self.assertGreater(f(y)+(l+other)*w*z-target, D('.00109'))
                offset = w*d*min(l, other)
                self.assertGreater(offset+B((w*(l+other)-offset)/w**2)-target, D('.072'))
            value = f(x)+v*x+a*b-weight*m*(1-x/nu-c*b)
            self.assertGreater(value, D('.0880436'))
            self.assertGreater(D('.0880436'), -lg(2*(1-q**3)))

    def test_triple_completion_limit(self):
        with localcontext() as ctx:
            ctx.prec = 50
            p = (3-D(5).sqrt())/4
            q, l = 1-p, D('1.84')
            w = q/(2-p)
            u = w*p*(2-p)/(q+p*(2-p))
            self.assertLess(f(u**3)+3*l*u-3*B(l), D('-.21943'))
            z = p*(2-p)**3/(q+p*(2-p)**3)
            self.assertGreater(f(w**3*z)+3*l*w*z-3*B(l), D('.2097'))

    def test_enumerated_second_cells(self):
        p = F(191, 1000)
        q = 1-p
        w = q/(2-p)
        r = p*(2-p)/q
        for shared, clauses in product((False, True), ((), (5,), (3,), (5, 6), (7,))):
            mass = miss = z1 = z2 = 0
            masks = [0]*4
            for left, right, outside in product(range(1, 4), range(1, 4), range(8)):
                if any(not outside & clause for clause in clauses):
                    continue
                i, j = outside & 1, (outside >> (0 if shared else 1)) & 1
                if not (left & 1 or i) or not (right & 1 or j):
                    continue
                count = left.bit_count()+right.bit_count()+outside.bit_count()
                wt = p**count*q**(7-count)
                mass += wt
                masks[i+2*j] += wt
                miss += wt*(not (left | right) & 1)
                z1 += wt*(not left & 1)
                z2 += wt*(not right & 1)
            self.assertEqual(miss, w*w*masks[3])
            self.assertEqual(z1, w*(masks[1]+masks[3]))
            self.assertEqual(z2, w*(masks[2]+masks[3]))
            if shared:
                self.assertGreaterEqual(masks[3], r*(2-p)*masks[0])
            else:
                self.assertGreaterEqual(min(masks[1], masks[2]), r*masks[0])

    def test_first_group_suppression(self):
        p = F(191, 1000)
        q = 1-p
        for masks in product(range(4), repeat=3):
            rows = []
            for mask in masks:
                words = {u: p**u.bit_count()*q**(3-u.bit_count()) for u in range(1, 8)
                         if (u | mask) & 3 == 3}
                total = sum(words.values())
                rows.append((sum(w for u, w in words.items() if not u & 1)/total,
                             words.get(4, 0)/total))
            for j in range(3):
                bad = rows[j][1]
                joint = bad
                for k in range(3):
                    if k != j:
                        joint *= rows[k][0]
                self.assertLessEqual(joint, q**2*bad)
