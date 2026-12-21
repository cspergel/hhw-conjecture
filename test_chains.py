"""Local tests for CHAINS.md. Run python test_chains.py for audit totals."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from unittest import TestCase
from counts import polynomial

P = F(111, 500)
Q = 1-P


def states(n):
    clauses = [sum(1 << i for i in c) for k in (2, 3)
               for c in combinations(range(n), k)]

    def visit(prefix, start, used, twice):
        if all(e.bit_count() == 3 or e & twice for e in prefix):
            yield prefix
        for j in range(start, len(clauses)):
            e = clauses[j]
            if not (e & twice):
                yield from visit(prefix+(e,), j, used | e, twice | (e & used))

    yield from visit((), 0, 0, 0)


def degrees(edges):
    used = twice = 0
    for e in edges:
        twice |= used & e
        used |= e
    return used, twice


def loose(edges, twice):
    return sum(e.bit_count() == 2 and (e & twice).bit_count() == 1 for e in edges)


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def moves(edges, used, twice, q):
    # cost, removed defectives, goods, bonus, cap reset, raw new constraints
    if q & twice:
        for x in bits(q & twice):
            yield 1, 1, 0, 1, False, tuple(e for e in edges if not e & x)
        return
    if q.bit_count() >= 3:
        for c in combinations(bits(q), 3):
            yield 1, 0, 0, 0, False, edges+(sum(c),)
        return
    if q.bit_count() == 2:
        if any(e & q == q for e in edges):
            yield 2, 1, 0, 1, False, tuple(e for e in edges if e & q != q)
            return
        if q & used == q:
            yield 1, 0, 0, 0, False, edges+(q,)
            return
        # Both possible cap statuses, independently of reachability.
        if q & used:
            yield 1, 1, 0, 0, True, tuple(e for e in edges if not e & q)
        else:
            yield 2, 1, 0, 0, True, edges
    reduced = tuple(e & ~q for e in edges)
    forced = sum(e for e in reduced if e.bit_count() == 1)
    yield (1, int(bool(forced)), q.bit_count(), 0, False,
           tuple(e for e in reduced if not e & forced))


@lru_cache(None)
def cleanup(raw):
    _, twice = degrees(raw)
    keep = tuple(e for e in raw if e.bit_count() == 3 or e & twice)
    return len(raw)-len(keep), len(keep), loose(keep, twice)


def audit(n):
    graphs = steps = 0
    for edges in states(n):
        graphs += 1
        used, twice = degrees(edges)
        old = loose(edges, twice)
        for q in range(1, 1 << n):
            for cost, r, g, z, reset, raw in moves(edges, used, twice, q):
                isolated, new, pendants = cleanup(raw)
                cost += isolated
                r += isolated
                de = new-len(edges)
                steps += 1
                if not (2*cost >= 4*r+g+int(g == 1)+2*de+2*z
                        and 2*r+de >= 0
                        and 2*r+pendants-old <= (6 if z or reset else 3 if g else 0)):
                    raise AssertionError((edges, q, cost, r, g, z, reset, raw))
    return graphs, steps


def weights(n, edges):
    return [v * 111**i * 389**(n-i) for i, v in enumerate(polynomial(n, edges))]


def mean(w):
    return F(sum(i*x for i, x in enumerate(w)), sum(w))


class Chains(TestCase):
    def test_steps(self):
        self.assertGreater(audit(5)[1], 1000)

    def test_constants(self):
        # a > .3621, beta > 2.1713, beta < 2.172, a < .363.
        self.assertTrue(2**3621 * Q**10000 < 1 < 2**363 * Q**1000)
        self.assertTrue(2**21713 * P**10000 < 1 < 2**2172 * P**1000)
        self.assertLess(3*172, 4*(500-363))
        self.assertGreater(21713*100 + 1836*3621//10, 2836*1000)
        self.assertGreater(4*(P+Q*P**2), 1)
        self.assertGreater(8*(3*P**2-2*P**3), 1)
        for j in range(4):
            factor = 2**(1+j)*((1-Q**2)**j-Q**3*P**j)
            self.assertGreaterEqual(factor, 4*P if j == 3 else 1)

    def test_mass_and_mean(self):
        n = 5
        for edges in states(n):
            _, twice = degrees(edges)
            penalty = loose(edges, twice)
            w = weights(n, edges)
            mass = F(sum(w), 500**n)
            self.assertGreaterEqual((2**len(edges)*mass)**2, (4*P)**penalty)
            for i in range(len(edges)):
                sub = weights(n, edges[:i] + edges[i+1:])
                self.assertTrue(0 <= mean(w)-mean(sub) <= 1, edges)
            size = mean(w)
            self.assertLessEqual(sum((i-size)**2*v for i, v in enumerate(w))/sum(w), n)


if __name__ == "__main__":
    print("Graphs and moves:", audit(6))
