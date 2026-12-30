"""Exact finite checks for SWAP_MARGIN.md."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from unittest import TestCase


def margin(n,d,r,k):
    return F(comb(n-d,k),comb(n-r,k)) if k <= n-d else F(0)


def check(test,n,d,edges):
    family = [v for v in range(1<<n)
              if v.bit_count()==d and all(v&e for e in edges)]
    if not family:
        return
    for q in range(1,1<<n):
        bound = F(1)
        old = 0
        for i in range(n):
            x = 1<<i
            if not q&x:
                continue
            before = [v for v in family if not v&old]
            after = [v for v in before if not v&x]
            if not after:
                bound = 0
                break
            r = max(len({v&e for e in edges if not e&x and
                         (v&e).bit_count()==1}) for v in after)
            step = margin(n-old.bit_count(), d, r, 1)
            test.assertLessEqual(F(len(after),len(before)),step)
            bound *= step
            old |= x
        miss = F(sum(not v&q for v in family),len(family))
        test.assertLessEqual(miss,bound)
        test.assertLessEqual(bound,margin(n,d,min(len(edges),d),q.bit_count()))


class SwapMargin(TestCase):
    def test_all_small(self):
        for n in range(1,5):
            for size in range(4):
                for edges in combinations(range(1,1<<n),size):
                    for d in range(n+1):
                        check(self,n,d,edges)

    def test_sharp(self):
        for n in range(1,10):
            for d in range(n+1):
                for r in range(d+1):
                    for k in range(n-r+1):
                        exact = F(comb(n-r-k,d-r),comb(n-r,d-r))
                        self.assertEqual(exact,margin(n,d,r,k))

    def test_orientations(self):
        # Two fresh pairs, one old pair, four exterior labels with two ones.
        # Exhaust mixed clauses touching the old orientation and exterior.
        for e in range(1,64):
            base = [v for v in range(64) if (v&3).bit_count()==1
                    and (v>>2).bit_count()==2 and v&e]
            for k in (1,2):
                words = [v | (a<<6) | (b<<8) for v in base
                         for a in (1,2) for b in (1,2)]
                for outside in range(1,64):
                    q = outside | (64 if k==1 else 320)
                    p = F(sum(not v&q for v in words),len(words))
                    self.assertLessEqual(p,margin(4,2,1,(outside>>2).bit_count())/2**k)

    def test_minimum_cover_fails(self):
        family = [v for v in range(16) if v.bit_count()==2 and v&3 and v&5]
        self.assertEqual(len(family),4)
        self.assertEqual(F(sum(not v&8 for v in family),len(family)),F(3,4))
        self.assertGreater(F(3,4),margin(4,2,1,1))

    def test_budgets(self):
        # 2^h(1/3) = 3 / 2^(2/3), and 141422/100000 > sqrt(2).
        self.assertGreater(F(2**20,3**12),F(49,25))
        root = F(141422,100000)
        self.assertGreater(root**2,2)
        ratio = (2/(1+2*root/3))**24 / F(49,25)
        self.assertGreater(ratio**100,8)
