"""Finite arithmetic and stress checks for OVERLAP.md."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase
from test_recovery import positive, z


def partition(sequence, limit):
    seen, colors, dropped = {}, [], []
    for time, edge in enumerate(sequence):
        if any(seen.get(i,0) >= limit for i in edge):
            dropped.append(time)
        else:
            for group in colors:
                if all(set(edge).isdisjoint(sequence[t]) for t in group):
                    group.append(time)
                    break
            else:
                colors.append([time])
        for i in edge:
            seen[i] = seen.get(i,0)+1
    return colors, dropped


class Overlap(TestCase):
    def test_streams(self):
        # Ordered multigraphs, including repeated pairs and triangles.
        for seq in product(combinations(range(4),2), repeat=5):
            for K in [1,2,3]:
                groups, lost = partition(seq,K)
                self.assertLessEqual(len(groups),2*K-1)
                self.assertEqual(sorted(lost+sum(groups,[])),list(range(5)))
                for group in groups:
                    self.assertEqual(len({i for j in group for i in seq[j]}),2*len(group))
                self.assertLessEqual(len(lost),sum(max(0,sum(i in e for e in seq)-K)
                                                    for i in range(4)))

    def test_price(self):
        factor = (1+positive(1)/z)/(1+z)
        for threshold, price in [('0.639','0.62725'),('0.739','0.45350')]:
            self.assertLess(factor*(1-F(threshold)), F(price))
        # A sequence ending at the first miss saturates the geometric
        # recursion in the limit as the miss probability approaches .467.
        hit = F('.533')
        for K in [1,2,4,8]:
            self.assertEqual(sum(hit**i for i in range(K,20)),
                             hit**K*sum(hit**i for i in range(20-K)))

    def test_joint_stock(self):
        scale=F('10.5')
        c=1+scale*F('.667')
        u=1+scale*F('.223')
        self.assertLess(2*u,c)
        T=scale*(F('.396')+F('.502'))+2+c
        self.assertEqual(T,F('19.4325'))
        base=scale*F('.271')+3+T
        r=scale*F('1.11')+9+c
        self.assertEqual(base,F('25.278'))
        self.assertEqual(r,F('28.6585'))
        coefficients=[4,scale*F('.045'),scale*F('1.11')+6,scale+2,
                      scale*F('.27')+9+2*T]
        prices=map(F,['.088','.17','.18','.10','.03'])
        self.assertEqual(max(x/y for x,y in zip(coefficients,prices)),1690)
        self.assertGreater((240-base-r*F('3.2'))/1690,F('.0727'))
        self.assertGreater(F('.0727')-F('.037'),F('.0356'))
        self.assertGreater(F('.0727')*F('.51'),F('.037'))
