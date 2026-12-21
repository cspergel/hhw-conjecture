"""Exact checks for NEIGHBORS.md. One unit of weight is represented by 25."""
from fractions import Fraction as F
from functools import lru_cache
from unittest import TestCase
from test_chains import states, degrees, moves
from counts import polynomial

P = F(2019, 10000)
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
            weight += 25 if support.bit_count() == length else 14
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
                limit = 81 if z else 53 if reset else 50 if g == 1 else 25 if g else 0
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


def isolated(edges):
    return sum(e.bit_count() == 3 and not any(e & h for j, h in enumerate(edges) if i != j)
               for i, e in enumerate(edges))


class Neighbors(TestCase):
    def test_moves(self):
        self.assertGreater(audit(5)[2], 0)

    def test_tilt(self):
        self.assertTrue(2**32535 * Q**100000 < 1 < 2**32536 * Q**100000)
        self.assertTrue(2**230828 * P**100000 < 1 < 2**230829 * P**100000)
        self.assertGreater(230828000+1939*32535, 293900000)
        self.assertLess(81*30829, 25*100000)
        self.assertLess(30829, 2*(50000-32536))
        self.assertLess(2*30829, 100000-32536)

    def test_detach(self):
        f2 = 4*(P+Q*P**2)
        f4 = 2*P*three+4*P*Q*f2
        f5 = 2*P*f4+4*P*Q*three
        self.assertGreater(2*P+4*P*Q, 1)
        for f in (f2, f4, f5):
            self.assertTrue(log_bound(f, 50, 14))
        self.assertTrue(log_bound(three, 0, 25))
        self.assertTrue(log_bound(4*(1-2*Q**3+Q**5), 150))

    def test_conditional_bounds(self):
        for threshold, rate in ((2,F(21,100)), (3,F(115,1000))):
            for k in range(threshold,4):
                failure = Q**3/(2-P)**k
                self.assertLess(failure/(1-rate)**(k-1), rate)

        self.assertLess(4*P*single/three, 1)
        for k in (1,2,3):
            self.assertLess(Q**3/(2-P)**k/F(71,100)**(k-1),
                            F(29 if k == 1 else 23,100))

    def test_vertex_payments(self):
        rates = (0, F(23,100), F(21,100), F(115,1000))
        for k in range(4):
            for d in range(k+1):
                for j in range(4-k):
                    if not k+j:
                        continue
                    fail = Q**3/(2-P)**k * (4*P*single/three)**j
                    lower = 1-fail/(1-rates[k])**d
                    self.assertGreater(lower, 0)
                    # Square to remove half-edge exponents
                    sq = (2*lower*three**j)**2 * single**(2*k-d)
                    self.assertTrue(log_bound(sq, 50*(3-k), 28*(j+k-d)), (k,d,j))
        # Two vertices with only one short arm each, linked to one another
        for left in range(3):
            for right in range(3):
                f = Q**3/(2-P)
                v = 4*P*single/three
                joint = 1-f*(v**left+v**right)
                self.assertTrue(log_bound(4*single*three**(left+right)*joint,
                                          100, 14*(left+right)))

    def test_contact(self):
        h = 1-Q**3
        self.assertTrue(log_bound(2*h, -25))
        self.assertLess(1-P/h, F(59, 100))
        self.assertLess(Q**2*P/h, F(27, 100))
        c = (4-3*P)/(4-2*P)
        self.assertLess(c, F(944, 1000))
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

    def test_four_stars_barrier(self):
        def mask(*xs):
            return sum(1 << x for x in xs)
        central = [mask(i//2, 3+2*i, 4+2*i) for i in range(6)]
        outer = [mask(i, i+1, i+2) for i in range(15, 27, 3)]
        links = [mask(3+i, 15+i) for i in range(12)]
        edges = ()
        totals = [0, 0, 0, 0]
        for query in central + outer + links + [1, 2, 4]:
            used, twice = degrees(edges)
            _, _, extend = classify(edges)
            step, = actions(edges, used, twice, query, extend)
            self.assertFalse(step[4])
            totals = [x+y for x, y in zip(totals, step[:4])]
            edges = step[-1]
            self.assertEqual(classify(edges)[0], 0)
        self.assertEqual(totals, [25, 3, 0, 3])
        self.assertEqual(set(edges), set(outer + links))
        self.assertEqual(classify(edges)[1], 12*14)
        # A test of the barrier, not a counterexample to group testing.
        p = F(2018, 10000)
        q = 1-p
        star = 16*((1-q*q)**3 - q**3*p**3)
        self.assertLess(8*(4*p)**3 * star**4, 1)
        self.assertGreater(p**50 * q**97 * 2**147, 1)

    def test_small_mass(self):
        for edges in states(6):
            _, weight, _ = classify(edges)
            num = sum(c*2019**i*7981**(6-i) for i, c in enumerate(polynomial(6, edges)))
            factor = F(num*2**len(edges), 10000**6)
            self.assertTrue(log_bound(factor, -25*isolated(edges), weight), edges)


if __name__ == "__main__":
    print("Graphs, moves, extensions:", audit(6))
