"""Finite arithmetic and deferred-label checks for PACKETS.md."""
from fractions import Fraction as F
from itertools import product, permutations
from math import log2, sqrt, ceil
from unittest import TestCase

s, w, z = F(585,1000), F(179,1000), F(1,5)
law = {(0,1,0): s*(1-w)/2, (0,0,1): s*(1-w)/2, (0,1,1): s*w,
       (1,0,0): (1-s)*(1-z)**2, (1,1,0): (1-s)*z*(1-z),
       (1,0,1): (1-s)*z*(1-z), (1,1,1): (1-s)*z**2}
mu = sum(sum(row)*p for row,p in law.items())
B = 1-log2(1+2**(-float(w)))
H = -sum(float(p)*log2(p) for p in law.values())


def f(y):
    return 1+y*log2(y)+(1-y)*log2(1-y)


def counts(h,d):
    a = {row: round(h*prob) for row,prob in law.items()}
    a[0,1,1] = d-h-2*a[1,1,1]-a[1,1,0]-a[1,0,1]
    a[1,0,0] = h-sum(n for row,n in a.items() if row!=(1,0,0))
    return a


def error(h):
    return 4*sqrt(6*h)+6*log2(h+1)+67


class PacketTests(TestCase):
    def test_law(self):
        self.assertEqual(sum(law.values()),1)
        self.assertEqual(mu,F(1270715,1000000))
        self.assertGreater(H+B-2*mu,.0003948)
        self.assertLessEqual(max(law.values())/min(law.values()),16)
        self.assertGreater(min(law.values())-F(3,1000),.013)

    def test_contacts(self):
        for k in (1,2,3):
            for sizes in product((1,2,3),repeat=k):
                y = F(1)
                for size in sizes:
                    y *= sum(prob for row,prob in law.items() if not any(row[:size]))
                if max(sizes)==1:
                    if k==1:
                        self.assertAlmostEqual(f(1/(1+2**float(w)))+
                            float(w)/(1+2**float(w)),B)
                        continue
                    slope = log2(y/(1-y))
                    self.assertLess(slope+k*w,0)
                    self.assertGreater(f(y)+k*w*y,k*B)
                    self.assertLess(max(0,slope+k)-min(0,slope),4)
                else:
                    cap = s**k*(1-w)/2
                    self.assertLessEqual(y,cap)
                    self.assertGreater(f(cap),k*B)
                    self.assertGreater(log2(cap/(1-cap)),-4)
        self.assertGreater(f(s**4)-s**4,4*B)
        self.assertGreater(log2(s**4/(1-s**4))-1,-4)

    def test_types(self):
        for h in (1000, 1001, 2309, 200000, 10**9):
            for d in (ceil(mu*h)-1,ceil(mu*h)):
                a = counts(h,d)
                self.assertEqual(sum(a.values()),h)
                self.assertEqual(sum(sum(row)*n for row,n in a.items()),d)
                self.assertLessEqual(sum(abs(a[row]-h*p) for row,p in law.items()),8)
                self.assertGreater(min(a.values()),0)
        self.assertLess(error(10**9),.0003948*10**9-3)

    def test_adaptive_relabelling(self):
        # Choose next triple and leading label by a previous answer.
        labels = list(permutations(range(3)))
        seen = set()
        for rows in product(law,repeat=3):
            result = [None]*3
            remaining = [0,1,2]
            code = 0
            for row in rows:
                idx = remaining.pop(code%len(remaining))
                result[idx] = tuple(row[i] for i in labels[code%6])
                code = 2*code+result[idx][0]
            self.assertEqual(sum(map(sum,result)),sum(map(sum,rows)))
            seen.add(tuple(result))
        self.assertEqual(len(seen),7**3)

    def test_prefix(self):
        for ratio in (.992,1.):
            h = (1-.2*3*(1-ratio))/float(mu)
            self.assertGreater(ratio-1+.0003948*h+3*(1-ratio)*log2(1.25),.000035)
            self.assertLess(h,ratio)
            self.assertGreater(3*h,2*ratio)
