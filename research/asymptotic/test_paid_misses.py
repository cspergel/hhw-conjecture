"""Local checks for PAID_MISSES.md."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase


class Paid(TestCase):
    def test_free(self):
        self.assertGreater(Q(21,19)**50,2**7)
        for F in range(20,61):
            # Any law at marginal <= 1/4 is a mixture of point
            # masses there and two-point laws at the boundary.
            for i in range(F//4+1):
                for j in range(F//4+1,F+1):
                    for w in (Q(1),Q(4*j-F,4*(j-i))):
                        p=(w*i+(1-w)*j)/F
                        theta=(w*i*(i-1)+(1-w)*j*(j-1))/(F*(F-1))
                        self.assertLessEqual(p,Q(1,4))
                        self.assertGreaterEqual(2*(1-2*p+theta),Q(21,19))

    def test_groups(self):
        for k in (2,3):
            for pools in product(range(1,8),repeat=k):
                if all(q&1 for q in pools):
                    sole={q for q in pools if q.bit_count()==1}
                    self.assertGreaterEqual(k-len(sole),k-1)
                if all(q&3==3 for q in pools):
                    self.assertTrue(all(q.bit_count()>=2 for q in pools))
        for length in range(20):
            self.assertLessEqual((length+1)//2,length//2+1)

    def test_tradeoff(self):
        self.assertEqual(Q(114,264),Q(19,44))
        self.assertEqual((Q(114)-264*Q(2,5))/14,Q(3,5))
        for S in range(1,10):
            for x,j in product(range(S+2),repeat=2):
                M=x+j
                # If the cut is used, choose the largest N compatible
                # with (5), and the smallest R+u compatible with (1).
                N=(1778*x+2780*j-1000*S)//140
                if 100*x>=55*S:
                    N=0
                if N>=0:
                    rest=max(0,S+M-2-N)
                    self.assertGreaterEqual(264*M+14*rest,114*S-28)
