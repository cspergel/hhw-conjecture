"""Exact checks for WEIGHTS.md. One unit of weight is represented by 8."""
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase
from test_chains import states, degrees, moves
from counts import polynomial

P = F(2051, 10000)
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
                weight += 8
        elif length > 1 or free:
            weight += 8 if support.bit_count() == length else 5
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
                delta = 8*r+new-old
                limit = 28 if z else 18 if reset else 16 if g == 1 else 8 if g else 0
                if not (2*cost >= 4*r+g+int(g == 1)+2*de+2*z
                        and 2*r+de >= 0 and delta <= limit and 2*old <= 8*len(edges)):
                    raise AssertionError((edges, q, raw, delta, limit))
    return graphs, steps, extensions


@lru_cache(None)
def log_bound(factor, milli, weight=0):
    """Check log2(factor) + (b-2)*weight/8 >= milli/1000."""
    return factor**1000 >= F(2)**milli * (4*P)**(125*weight)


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


class Weights(TestCase):
    def test_moves(self):
        self.assertGreater(audit(5)[2], 0)

    def test_tilt(self):
        self.assertTrue(2**33115 * Q**100000 < 1 < 2**33116 * Q**100000)
        self.assertTrue(2**228560 * P**100000 < 1 < 2**228561 * P**100000)
        self.assertGreater(228560000+1922*33115, 292200000)
        self.assertLess(28*28561, 8*100000)
        self.assertLess(28561, 2*(50000-33116))
        self.assertLess(2*28561, 100000-33116)

    def test_paths_and_pairs(self):
        f2 = 4*(P+Q*P**2)
        f4 = 2*P*three+4*P*Q*f2
        f5 = 2*P*f4+4*P*Q*three
        self.assertGreater(2*P+4*P*Q, 1)
        for f in (f2, f4, f5):
            self.assertTrue(log_bound(f, 14, 5))
        self.assertTrue(log_bound(three, 0, 8))
        self.assertTrue(log_bound(4*(1-2*Q**3+Q**5), 50))

    def test_restoration(self):
        for j in (1, 2):
            for k in (0, 1):
                for h in range(3 if j == 2 else 1):
                    a, b, old = arm(1, k)
                    c, d, _ = arm(j, h)
                    new = 8*(P**2*a*c+P*Q*(b*c+d*a))
                    self.assertTrue(log_bound(new/(old*arm(j+1,h)[2]), 178))

    def test_stars(self):
        for j in range(1, 4):
            for loose in range(2 if j == 3 else 0, j+1):
                for k in range(loose+1):
                    factor = arm(j, k)[2]
                    adj = {(2,0):-44, (3,2):-44, (2,1):44}.get((j, loose), 0)
                    target = 84*(3-2*j+loose) + adj + 7*k
                    self.assertTrue(log_bound(factor, target, 5*loose), (j,loose,k))

    def test_contact(self):
        h = 1-Q**3
        self.assertTrue(log_bound(2*h, -7))
        self.assertLess(1-P/h, F(59, 100))
        self.assertLess(Q**2*P/h, F(27, 100))
        c = (4-3*P)/(4-2*P)
        self.assertLess(c, F(943, 1000))
        # To bound sqrt(a)+sqrt(b), compare the squared value to
        # a rational upper bound for 2^(-.035*m), rounding down.
        for m in range(1,8):
            bound = F(10**6 - 24500*m, 10**6)
            self.assertLess(bound**1000 * 2**(35*m), 1)
            for double in (True, False):
                if m == 1 and not double:
                    self.assertLess((1+c)/2, bound)
                    continue
                y = F(27,100)*F(59,100)**(m-1) if double else F(59,100)**m
                z = 1 if double else c**m
                self.assertLess(y, z/(1+z))
                self.check_root((1-y)/2, y*z/2, bound)
        self.check_root(F(1,2), F(59,100)**7, F(82,100))

    def check_root(self, a, b, bound):
        self.assertGreater(bound-a-b, 0)
        self.assertGreater((bound-a-b)**2, 4*a*b)

    def test_small_mass(self):
        for edges in states(6):
            _, weight, _ = classify(edges)
            num = sum(c*2051**i*7949**(6-i) for i, c in enumerate(polynomial(6, edges)))
            factor = F(num*2**len(edges), 10000**6)
            self.assertTrue(log_bound(factor, -7*isolated(edges), weight), edges)


if __name__ == "__main__":
    print("Graphs, moves, extensions:", audit(6))
