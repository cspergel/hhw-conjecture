"""Exact checks for PATHS.md. One unit of weight is represented by 5."""
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase
from test_chains import states, degrees, moves
from counts import polynomial

P = F(209, 1000)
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
                weight += 5
        elif length > 1 or free:
            weight += 3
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
                delta = 5*r+new-old
                limit = 17 if z else 11 if reset else 10 if g == 1 else 5 if g else 0
                if not (2*cost >= 4*r+g+int(g == 1)+2*de+2*z
                        and 2*r+de >= 0 and delta <= limit and old <= 3*len(edges)):
                    raise AssertionError((edges, q, raw, delta, limit))
    return graphs, steps, extensions


class Paths(TestCase):
    def test_moves(self):
        self.assertGreater(audit(5)[2], 0)

    def test_path_factors(self):
        threshold = (4*P)**3
        self.assertGreater((4*(P+Q*P**2))**5, threshold)
        self.assertGreater((8*(3*P**2-2*P**3))**5, threshold)
        self.assertGreater(2*P+4*P*Q, 1)

    def test_orientation(self):
        self.assertGreater(2*(1-Q**3), 1)
        for j in [1, 2, 3]:
            factor = 2**(1+j)*((1-Q**2)**j-Q**3*P**j)
            for loose in range(2 if j == 3 else 0, j+1):
                self.assertGreaterEqual(factor**200/(4*P)**(120*loose),
                                        F(2)**(19*(3-2*j+loose)))

    def test_constants(self):
        self.assertTrue(2**3382 * Q**10000 < 1 < 2**3383 * Q**10000)
        self.assertTrue(2**22584 * P**10000 < 1 < 2**22585 * P**10000)
        self.assertGreater(22584*1000+1901*3382, 2901*10000)
        self.assertLess(3*2585, 5*(5000-3383))
        self.assertLess(2*2585, 10000-3383)
        self.assertLess(17*2585, 50000)

    def test_mass(self):
        n = 5
        for edges in states(n):
            _, weight, _ = classify(edges)
            prob = sum(c*209**i*791**(n-i)
                       for i, c in enumerate(polynomial(n, edges)))
            factor = F(prob*2**len(edges), 1000**n)
            self.assertGreaterEqual(factor**5, (4*P)**weight, edges)


if __name__ == "__main__":
    print("Graphs, moves, extensions:", audit(6))
