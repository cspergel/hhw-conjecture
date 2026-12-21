"""Exact checks for TOUCH.md. One unit of weight is represented by 25."""
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase
from test_chains import states, degrees, moves
from counts import polynomial

P = F(206, 1000)
Q = 1-P


@lru_cache(None)
def classify(edges):
    pairs = [e for e in edges if e.bit_count() == 2]
    _, twice = degrees(edges)
    weight = extend = contracted = 0
    while pairs:
        support = pairs.pop()
        length = 1
        while True:
            for i, e in enumerate(pairs):
                if e & support:
                    support |= pairs.pop(i)
                    length += 1
                    break
            else:
                break
        free = support & ~twice
        if free.bit_count() == 2:
            if length == 1:
                contracted += 1
            else:
                weight += 25
        elif length > 1 or free:
            weight += 25 if support.bit_count() == length else 16
            if length == 1:
                extend |= free
    return contracted, weight, extend


def actions(edges, used, twice, q, extend):
    if q.bit_count() == 2 and q & extend and (q & used).bit_count() == 1:
        yield 1, 0, 0, 0, False, edges+(q,)
    else:
        yield from moves(edges, used, twice, q)


def audit(n):
    graphs = steps = extensions = 0
    for edges in states(n):
        graphs += 1
        used, twice = degrees(edges)
        _, old, extend = classify(edges)
        for q in range(1, 1 << n):
            for cost, r, g, z, reset, raw in actions(edges, used, twice, q, extend):
                isolated, new, _ = classify(raw)
                if q.bit_count() == 2 and q & extend and (q & used).bit_count() == 1:
                    extensions += 1
                cost += isolated
                r += isolated
                de = len(raw)-isolated-len(edges)
                steps += 1
                delta = 25*r+new-old
                limit = 89 if z else 57 if reset else 50 if g == 1 else 25 if g else 0
                if not (2*cost >= 4*r+g+int(g == 1)+2*de+2*z
                        and 2*r+de >= 0 and delta <= limit and 2*old <= 25*len(edges)):
                    raise AssertionError((edges, q, raw, delta, limit))
    return graphs, steps, extensions


@lru_cache(None)
def log_bound(factor, milli, weight=0):
    """Check log2(factor) + (b-2)*weight/25 >= milli/1000."""
    return factor**1000 >= F(2)**milli * (4*P)**(40*weight)


single = 2*(1-Q**2)
three = 8*(3*P**2-2*P**3)


def arm(j, k):
    # j total arms of which k have three edges
    f = single**(j-k)*three**k
    g = (2*P)**(j-k)*(4*P*single)**k
    return f, f-Q**2*g, 2*(f-Q**3*g)


def isolated(edges):
    return sum(e.bit_count() == 3 and not any(e & h for j, h in enumerate(edges) if i != j)
               for i, e in enumerate(edges))


class Touch(TestCase):
    def test_moves(self):
        self.assertGreater(audit(5)[2], 0)

    def test_tilt(self):
        self.assertTrue(2**33278 * Q**100000 < 1 < 2**33280 * Q**100000)
        self.assertTrue(2**227928 * P**100000 < 1 < 2**227930 * P**100000)
        self.assertGreater(227928000+1917*33278, 291700000)
        self.assertLess(89*27930, 25*100000)
        self.assertLess(27930, 2*(50000-33280))
        self.assertLess(2*27930, 100000-33280)

    def test_paths_and_pairs(self):
        f2 = 4*(P+Q*P**2)
        f4 = 2*P*three+4*P*Q*f2
        f5 = 2*P*f4+4*P*Q*three
        self.assertGreater(2*P+4*P*Q, 1)
        for f in (f2, f4, f5):
            self.assertTrue(log_bound(f, 4, 16))
        self.assertTrue(log_bound(three, 0, 25))
        self.assertTrue(log_bound(4*(1-2*Q**3+Q**5), 20))

    def test_restoration(self):
        c, d, _ = arm(1, 0)
        for i in (1, 2):
            for k in range(i+1):
                a, b, old = arm(i, k)
                new = 8*(P**2*a*c+P*Q*(b*c+d*a))
                self.assertTrue(log_bound(new/(old*arm(2, 0)[2]), 82))

    def test_stars(self):
        for j in range(1, 4):
            for loose in range(2 if j == 3 else 0, j+1):
                for k in range(loose+1):
                    factor = arm(j, k)[2]
                    debit = 27 if (j, loose) == (2, 0) else 0
                    target = 90*(3-2*j+loose) - debit + 2*k
                    self.assertTrue(log_bound(factor, target, 16*loose), (j, loose, k))

    def test_bias(self):
        h = 1-Q**3
        u = 1-P/h
        self.assertTrue(log_bound(2*h, -2))
        self.assertGreater(u, F(58, 100))
        self.assertLess(u, F(59, 100))
        self.assertLess(u*Q, F(468, 1000))
        self.assertLess((Q**2*P)/h, F(468, 1000))
        self.assertGreater(F(28, 10)*F(4, 5)*F(32, 1000)**2, F(2, 1000))
        self.assertGreater(F(28, 10)*F(4, 5)*(F(1, 2)-u**2)**2, F(10, 1000))
        self.assertLess(u**4, F(1, 8))
        self.assertLess(F(11, 10)**5, 2)

    def test_small_mass(self):
        for edges in states(6):
            _, weight, _ = classify(edges)
            num = sum(c*206**i*794**(6-i) for i, c in enumerate(polynomial(6, edges)))
            factor = F(num*2**len(edges), 1000**6)
            self.assertTrue(log_bound(factor, -2*isolated(edges), weight), edges)


if __name__ == "__main__":
    print("Graphs, moves, extensions:", audit(6))
