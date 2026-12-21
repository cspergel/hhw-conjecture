"""Arithmetic checks for BALANCE.md."""
from fractions import Fraction as Q
from math import log2
from unittest import TestCase
from test_packets import mu


def moves(t,k,F,h=0,b=0):
    return (t+2*k+Q(F,3), k-Q(F,3)-mu*h-Q(4*b,3))


class BalanceTests(TestCase):
    def test_changes(self):
        self.assertEqual(moves(1,-1,2,-1),(Q(-1,3),mu-Q(5,3)))
        self.assertEqual(moves(1,-1,3,0,-1),(0,Q(-2,3)))
        self.assertEqual(moves(1,0,-4,0,1),(Q(-1,3),0))
        self.assertEqual(moves(1,0,-3,1),(0,1-mu))
        for size,hit in [(1,moves(1,-1,-1)),(2,moves(2,-1,-1))]:
            miss = moves(1,0,-size)
            for i in range(2):
                self.assertGreaterEqual(miss[i],0)
                self.assertEqual((3-size)*miss[i]+hit[i],0)

    def test_startup(self):
        for H in range(1,18):
            for R in range(H+1):
                for P in range(3*H+1):
                    for m in range(H+1):
                        S = H+P-m
                        T = H+R+2*P+m+S
                        self.assertEqual(T+H-R,3*(H+P))
                        self.assertLessEqual(2*m+S,2*(H+P))

    def test_surplus(self):
        H4 = 2/3*log2(6)+1/3*log2(18)
        self.assertGreater(H4-8/3,.11+1/3)
        self.assertGreater(.0003948*(1-1/5000)-1/5000,0)
        self.assertGreater((3-(12+6*(float(mu)-1)+8/5000)/100)/4,.70)
        self.assertLess((mu-1)/100,.01*.70)
