"""Finite mask certificates for FIRST.md. Standard library only."""
import itertools
import math
import unittest
from fractions import Fraction as F
from functools import lru_cache


def partitions(k, top=5):
    if not k:
        yield ()
    for i in range(min(k, top), 0, -1):
        for rest in partitions(k-i, i):
            yield (i,) + rest


def graphs(parts):
    # -1 means an opposite mask outside the tested mask set.
    choices = []
    for i, count in enumerate(parts):
        targets = [j for j in range(-1, len(parts)) if j != i]
        choices.append(itertools.combinations_with_replacement(targets, count))
    yield from itertools.product(*choices)


A = [F(5815, 10000)*F(24635, 10000)**i for i in range(10)]
R = [F(8742, 10000)*F(24635, 10000)**i for i in range(10)]
half = F(2719, 2000)


def certificate(graph, v):
    n = len(graph)
    full = (1 << n)-1
    h = [row.count(-1) for row in graph]
    deg = [len(row)+sum(other.count(i) for other in graph)-1
           for i, row in enumerate(graph)]  # zero-based table index
    theta = []
    loss = F(0)
    for s in range(full):
        incoming = outgoing = F(0)
        ratio = F(1)
        for i, row in enumerate(graph):
            bit = 1 << i
            if s & bit:
                incoming += h[i]*(1-theta[s ^ bit])
                for j in row:
                    if j < 0:
                        continue
                    if s & (1 << j):
                        incoming += half
                    elif (s | (1 << j)) != full:
                        incoming += half*A[deg[j]]
            else:
                ratio *= A[deg[i]]
                if (s | bit) != full:
                    outgoing += h[i]*R[deg[i]]
        gap = max(0, v-incoming)
        weight = min(1, gap/outgoing) if outgoing else 0
        theta.append(weight)
        loss += (gap-weight*outgoing)/ratio
    return loss


def target(k, c, parts):
    if k == 4:
        return F(13, 10)
    if c:
        return F(3, 2)
    return F(107, 50) if len(parts) == 5 else F(5, 2)


@lru_cache(None)
def audit():
    rows = {}
    for k in (4, 5):
        for parts in partitions(k):
            for graph in graphs(parts):
                c = k-sum(row.count(-1) for row in graph)
                if k == 4 and c:
                    continue  # direct bound
                v = target(k, c, parts)
                count, worst = rows.get((k, c, v), (0, 0))
                rows[k, c, v] = count+1, max(worst, certificate(graph, v))
    return rows


# k, crosses, target in hundredths, graph count, loss cap in thousandths
ROWS = [(4, 0, 130, 5, 150), (4, 1, 0, 0, 0),
        (5, 0, 250, 6, 212), (5, 0, 214, 1, 0),
        (5, 1, 150, 48, 71), (5, 2, 150, 258, 484),
        (5, 3, 150, 863, 1286), (5, 4, 150, 1588, 4851),
        (5, 5, 150, 1222, 319)]


class FirstTests(unittest.TestCase):
    def test_rounding(self):
        lo, hi = F(223606797, 10**8), F(223606798, 10**8)
        self.assertTrue(lo**2 < 5 < hi**2)
        p, P = (3-hi)/4, (3-lo)/4
        q, Q = 1-P, 1-p
        den, Den = 1+q+q*q, 1+Q+Q*Q
        r, upper = p/(p+Q/den), P/(P+q/Den)
        self.assertGreaterEqual(den, F(24635, 10000))
        self.assertGreater(p*den/Q, A[0])
        self.assertGreater(p*den/Q/(1+Q)/upper, R[0])
        self.assertGreater(1/upper, 2*half)
        self.assertGreater(F(1215, 1000)*q*q/Den*r, F(11869, 100000))
        nu = 1-1/Den
        self.assertLess(nu, F(5941, 10000))
        self.assertLess(Q-(Q-nu)*r, F(73, 100))
        self.assertGreater(430774**200 * 2**243, 10**1200)
        self.assertLess(1430774**625, 10**3750 * 2**323)

    def test_all_masks(self):
        self.assertEqual(len(audit()), len(ROWS)-1)
        for k, c, v, count, cap in ROWS:
            if count:
                size, loss = audit()[k, c, F(v, 100)]
                self.assertEqual(count, size)
                self.assertLessEqual(loss, F(cap, 1000))

    def test_entropy(self):
        t, nu, u = F(73, 100), F(5941, 10000), F(11869, 100000)
        for k, c, hundredths, _, cap in ROWS:
            v = F(hundredths, 100)
            delta = (k-c+2*half*c)*(1-t**(k-1))-v-F(cap, 1000)
            self.assertGreater(delta, 0)
            slope = k*F(4832, 10000)+u*delta/(t**(k-c)*nu**c)
            s = math.floor(1000*slope)
            x = math.ceil(10**6 * 2**(-s/1000))
            # The float only suggests an integer. Both comparisons are exact.
            self.assertGreaterEqual(x**1000 * 2**s, 10**6000)
            e = math.floor(10000*(1+u*v-k*F(22146, 100000)-F(14, 10000)))
            self.assertLess((10**6+x)**10000, 10**60000 * 2**e)

    def test_balanced_blocks(self):
        p = (3-math.sqrt(5))/4
        q = 1-p
        nu = (q+q*q)/(1+q+q*q)
        x = (2-p)/(4-p)
        e = 1-x/nu
        o = 1-(1-x)/(2*(e*nu+(1-e)*q*(1-nu)))
        mass = first = second = miss = both = 0
        for bits in itertools.product((0, 1), repeat=5):
            i, j, z, left, right = bits
            if not (i or j or z):
                continue
            weight = math.prod(prob if bit else 1-prob
                               for bit, prob in zip(bits, (p, p, p, e, o)))
            mass += weight
            if not (i or left):
                first += weight
            elif not (j or right):
                second += weight
            else:
                miss += weight*(not i)
                both += weight*(not (i or j))
        self.assertAlmostEqual(first/mass, x)
        self.assertAlmostEqual(second/(mass-first), .5)
        hits = mass-first-second
        b = 1-math.log2(1+2**-1.215)
        for k, expected in [(6, .1234547166), (7, -.0148357349)]:
            y = (miss/hits)**k
            f = 1+y*math.log2(y)+(1-y)*math.log2(1-y)
            gain = k*1.215*both/hits*(1-(miss/hits)**(k-1))
            self.assertAlmostEqual(f+k*b*y+gain-k*.22146, expected, places=9)

    def test_six_independent(self):
        # Enumerate one block directly, without the flip bounds.
        p = (3-math.sqrt(5))/4
        total = miss = both = 0
        for bits in itertools.product((0, 1), repeat=5):
            x, y, z, i, o = bits
            if any((x, y, z)) and (x or i) and (y or o):
                weight = p**sum(bits)*(1-p)**(5-sum(bits))
                total += weight
                miss += weight*(not x)
                both += weight*(not (x or y))
        y = (miss/total)**6
        b = 1-math.log2(1+2**-1.215)
        f = 1+y*math.log2(y)+(1-y)*math.log2(1-y)
        gain = 6*1.215*both/total*(1-(miss/total)**5)
        self.assertAlmostEqual(f+6*b*y+gain-6*.22146, -.0103385142, places=9)


if __name__ == '__main__':
    unittest.main()
