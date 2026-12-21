"""Analytic bounds and enumerated return cells for JOINT.md."""
from decimal import Decimal as D, localcontext
from itertools import product, combinations_with_replacement
from math import log2, prod
from fractions import Fraction as R
from unittest import TestCase


def lg(x):
    return x.ln()/D(2).ln()


def f(x):
    return 1+x*lg(x)+(1-x)*lg(1-x)


def B(x):
    return 1-lg(1+2**(-x))


def margins():
    p = (3-D(5).sqrt())/4
    q = 1-p
    nu, m, w = (q+q*q)/(1+q+q*q), q*q/(1+q+q*q), q/(2-p)
    g = 1-nu
    r = p/(p+q*g)
    t = q-(q-nu)*r
    L, a = D('1.215'), D('.22146')
    b = B(L)
    def S(j):
        return p*(2-p)**j/(q+p*(2-p)**j)
    def K(k,j):
        return k*L*m*r*(1-t**(k-1)*w**j)
    def affine(k,j,C,F):
        return C+B(k*b+F/(t**k*w**j))-k*a-j*b
    out = {}
    out['10'] = B(b)-a
    out['20'] = affine(2,0,0,K(2,0))
    out['30 cross'] = affine(3,0,0,K(3,0)*(2+1/r)/3)
    out['30 same'] = B(3*b)+K(3,0)*p/(p+q*g**3)-3*a
    extra = L*m*r*2*r/(1+r)
    out['30 distinct'] = affine(3,0,extra,K(3,0)-extra)
    for sizes in [(1,), (2,), (1,1), (3,), (2,1), (1,1,1)]:
        j = sum(sizes)
        z = D(1)
        for h in sizes:
            z *= S(h)
        C = L*w*(sum(h*S(h) for h in sizes)-z)
        out['0'+str(j)+' '+str(sizes)] = affine(0,j,C,L*w)
        if j == 3:
            d = D('1.5') if sizes == (1,1,1) else D(1)
            off = L*w*(sum(h*S(h) for h in sizes)-d*z)
            out['private '+str(sizes)] = off + B(L*d/w**2-1)-3*b
    out['11'] = affine(1,1,0,K(1,1)+L*w)
    C = L*w*2*S(1)/(1+S(1))
    out['12 distinct'] = affine(1,2,C,2*L*w-C)
    def hinge(k,j,z):
        Y = t**k*w**j
        y = Y*z
        left = lg(y/(1-y))+k*b+K(k,j)/Y
        assert left < 0 < left+j*L*w/Y
        return f(y)+k*b*y+(K(k,j)+j*L*w)*z-k*a-j*b
    out['12 same'] = hinge(1,2,S(2))
    out['21 cross'] = hinge(2,1,p*(2-p)/(p*(2-p)+q*g))
    C = 2*L*m*r*r
    assert C < L*w
    out['21 distinct'] = affine(2,1,C,K(2,1)+L*w-C)
    for j in (3,4):
        u = w*S(1)
        out['independent '+str(j)] = f(u**j)+j*L*u-j*b
    return out


class Joint(TestCase):
    def test_all_prices(self):
        with localcontext() as ctx:
            ctx.prec = 60
            results = margins()
            self.assertLess(results.pop('independent 4'), D('-.28'))
            for label, value in results.items():
                if label == '01 (1,)':
                    self.assertLess(abs(value), D('1e-50'))
                else:
                    self.assertGreater(value, D('.000005'), label)

    def test_private_tail_mixture(self):
        p = R(191, 1000)
        s = p*(2-p)/(1-p+p*(2-p))
        # All nonempty upward families on three bits; includes the whole cube.
        seen = 0
        base = 3*s-R(3,2)*s**3
        for flags in range(1, 256):
            keep = {i for i in range(8) if flags & (1 << i)}
            if any((i | j) not in keep for i in keep for j in range(8)):
                continue
            seen += 1
            mass = weighted = 0
            for i in keep:
                k = i.bit_count()
                w = s**k*(1-s)**(3-k)
                mass += w
                weighted += w*(k-R(3,2)*(k == 3))
            self.assertGreaterEqual(weighted, base*mass)
        self.assertEqual(seen, 19)

    def test_refined_group_cost(self):
        # The private tests are on evaluated triples of positions.
        # Their hit ends the real test. A miss never consumes the real unit.
        for bits in product((0,1), repeat=10):
            cost = 0
            observed = False
            for i in (0,3,6):
                if any(bits[i:i+3]):
                    cost += 1
                    observed = True
                    break
            else:
                cost += 1
                observed = bool(bits[9])
            self.assertEqual(cost, 1)
            self.assertEqual(observed, any(bits))
        with localcontext() as ctx:
            ctx.prec = 50
            data = margins()
            self.assertGreater(data['private (1, 1, 1)'], D('.01115'))
            self.assertGreater(data['private (2, 1)'], D('.073'))
            self.assertGreater(data['private (3,)'], D('.14'))

    def test_small_mask_cells(self):
        # Enumerate local words at p=191/1000. Exterior uses three bits.
        # Tuples (i,o) denote first returns, (d,) second returns.
        p = R(191, 1000)
        q = 1-p
        masks = [(i, o) for i in range(3) for o in range(3) if i != o]
        masks += [(i,) for i in range(3)]
        def cell(mask, ext):
            first = len(mask) == 2
            size = 3 if first else 2
            weight = miss = zero = 0
            for word in range(1, 1 << size):
                if any(not ((ext >> bit) & 1 or (word >> i) & 1)
                       for i, bit in enumerate(mask)):
                    continue
                ones = word.bit_count()
                mass = p**ones*q**(size-ones)
                weight += mass
                if not word & 1:
                    miss += mass
                    if not first or not word & 2:
                        zero += mass
            return weight, miss/weight, zero/weight
        cache = {(a, e): cell(a, e) for a in masks for e in range(8)}
        seen = set()
        for count in (1, 2, 3):
            for group in combinations_with_replacement(masks, count):
                k = sum(len(a) == 2 for a in group)
                j = count-k
                seen.add((k, j))
                rows = []
                for e in range(8):
                    cells = [cache[a,e] for a in group]
                    wt = p**e.bit_count()*q**(3-e.bit_count())*prod(c[0] for c in cells)
                    miss = prod(c[1] for c in cells)
                    reward = 0
                    for i, (a, c) in enumerate(zip(group, cells)):
                        if len(a) == 2:
                            reward += c[2]*(1-prod(z[1] for h,z in enumerate(cells) if h != i))
                        else:
                            reward += c[2]
                    rows.append((wt, wt*miss, wt*reward))
                for clauses in [(), (1,), (3,), (7,), (3, 5), (3, 5, 6)]:
                    selected = [row for e,row in enumerate(rows) if all(e & c for c in clauses)]
                    mass, bad, reward = [sum(col) for col in zip(*selected)]
                    y = float(bad/mass)
                    deficit = 1+y*log2(y)+(1-y)*log2(1-y)
                    b = 1-log2(1+2**-1.215)
                    self.assertGreaterEqual(deficit+k*b*y+1.215*float(reward/mass),
                                            k*.22146+j*b, (group, clauses))
        self.assertEqual(len(seen), 9)

if __name__ == '__main__':
    with localcontext() as ctx:
        ctx.prec = 60
        for name, val in margins().items():
            print(name, format(val, '.10f'))
