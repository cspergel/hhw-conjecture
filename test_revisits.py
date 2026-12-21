"""Local arithmetic for REVISITS. No decision tree search."""
import unittest
from fractions import Fraction as Q
from math import log2

mu = Q(1270715, 10**6)
means = dict(h=mu, b=Q(4,3), L=Q(1254,485), A=Q(1845,949), M=Q(12,7))
reserve = dict(h=0, b=-Q(1,3), L=1, A=Q(1,3), M=Q(2,3))
cert = dict(h=1,b=1,L=2,A=1,M=1)
pairs = dict(h=1,b=1,L=1,A=0,M=0)
sizes = dict(h=3,b=4,L=6,A=5,M=4)

# source, destination, cost, removed ones, change in free items, class
rows = [
    ('hh','L',1,0,0,'C'), ('h','A',1,0,-2,'C'), ('h','M',1,0,-1,'C'),
    ('h','',2,1,2,'E'), ('b','',2,1,3,'E'), ('h','',2,1,1,'E'),
    ('L','h',1,1,2,'E'), ('A','',1,1,4,'E'), ('M','',1,1,3,'E'),
    ('L','M',2,1,1,'E'), ('A','h',2,1,1,'E'), ('M','',3,2,2,'E'),
    ('b','',1,1,3,'R'), ('L','',1,2,4,'R'), ('A','h',1,1,1,'R'),
    ('M','h',1,1,0,'R'), ('M','',2,2,2,'R')
]

class RevisitTest(unittest.TestCase):
    def test_weights(self):
        for name, masks, expected in [('L',[7,56,9],Q(2425,4096)),
                                      ('A',[7,25],Q(949,1024)),
                                      ('M',[7,9],Q(161,256))]:
            weights = [i.bit_count() for i in range(2**sizes[name])
                       if all(i & mask for mask in masks)]
            z = sum(Q(1,4)**w for w in weights)
            self.assertEqual(z, expected)
            self.assertEqual(sum(w*Q(1,4)**w for w in weights)/z,means[name])
            profit = log2(z)+float(reserve[name])
            self.assertGreater(profit,dict(L=.243,A=.223,M=-.002417)[name])
            if name=='M':
                self.assertLess(profit,-.002416)
    def test_returns(self):
        for old,new,t,r,f,kind in rows:
            def change(q):
                return sum(q[x] for x in new)-sum(q[x] for x in old)
            u = t-2*r+Q(f,3)-change(reserve)
            delta = -r-Q(f,3)-change(means)
            self.assertGreaterEqual(u,dict(C=0,E=Q(1,3),R=-Q(2,3))[kind])
            self.assertTrue((-Q(111,1000) if kind=='C' else -1)<=delta<=0)
            self.assertIn(-change(sizes)-r-f,[0,1])
            if 'b' not in old:
                dr = r+change(cert)
                self.assertIn(dr,[0,1])
                self.assertGreaterEqual(t+change(pairs),2*dr+(-change(sizes)-r-f))
                if dr:
                    self.assertLessEqual(delta,-Q(55,100))
    def test_absorption(self):
        loss = 7.5*(1/3-log2(1.25))
        self.assertLess(loss,.086)
        self.assertLess(.002417+.086*.111,.8/60)
        self.assertLess(2/3+.086*1.23,.8)
        self.assertGreater(.0003948-.8/2200-3*.0003948/2200,0)
        for name in means:
            self.assertLessEqual(means[name]-Q(sizes[name],5),cert[name])
