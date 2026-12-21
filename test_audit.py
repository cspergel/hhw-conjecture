"""Independent finite checks for the review note. Python 3.10+."""
import unittest
from decimal import Decimal, localcontext


def mass(n, clauses):
    # Numerator over 10000**n. No arm recurrence or graph splitting code.
    masks = [sum(1 << i for i in edge) for edge in clauses]
    w = [2051**j * 7949**(n-j) for j in range(n+1)]
    return sum(w[z.bit_count()] for z in range(1 << n)
               if all(z & m for m in masks))


class Audit(unittest.TestCase):
    def test_eight_links(self):
        cases = 0
        for head, h in [(1, 0), (2, 0), (2, 1), (2, 2)]:
            for k in (0, 1):
                graph = [(0, 1, 2), (3, 4, 5)]
                n = 6
                for root, long in [(1, k)] + [(4+i, i < h) for i in range(head)]:
                    for _ in range(1 + 2*long):
                        graph.append((root, n))
                        root, n = n, n+1
                joint = mass(n, graph + [(0, 3)])
                split = mass(n+1, graph + [(n, 3)])
                self.assertGreater(split, 0)
                self.assertGreaterEqual((10000*joint)**500, 2**89 * split**500)
                cases += 1
        self.assertEqual(cases, 8)

    def test_degree_three_negative_control(self):
        def mean_parts(edges):
            weights = [(z.bit_count(), 3**(3-z.bit_count())) for z in range(8)
                       if all(z & e for e in edges)]  # p = 1/4
            return sum(j*w for j, w in weights), sum(w for _, w in weights)
        a, b = mean_parts([3, 5])
        c, d = mean_parts([3, 5, 1])
        self.assertLess(c*b, a*d)

    def test_thresholds(self):
        with localcontext() as ctx:
            ctx.prec = 60
            lo, hi = Decimal('0.19'), Decimal('0.20')
            for _ in range(160):
                p = (lo+hi)/2
                if ((8*p-24)*p+25)*p-4 < 0:
                    lo = p
                else:
                    hi = p
            def ratio(p):
                a = -(1-p).ln()/Decimal(2).ln()
                b = -p.ln()/Decimal(2).ln()
                return (b-a)/(1-a)
            self.assertLess(abs(ratio(lo)-Decimal('2.984575189282555')), Decimal('1e-15'))
            self.assertLess(abs(ratio((3-Decimal(5).sqrt())/4)-3), Decimal('1e-50'))
