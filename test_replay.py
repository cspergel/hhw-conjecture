"""Small constructive and algebraic checks for REPLAY.md."""
from itertools import combinations
from math import comb
from unittest import TestCase
from test_three import signatures


def identify7(ask):
    # 0,1,2 is the known positive triple.
    def one(pool):
        while len(pool)>1:
            mid = len(pool)//2
            pool = pool[:mid] if ask(*pool[:mid]) else pool[mid:]
        return pool[0]
    if not ask(0,3):
        if ask(1):
            return {1,one([2,4,5,6])}
        return {2,one([4,5,6])}
    if not ask(1,2):
        return {0,one([3,4,5,6])}
    return {one([0,3]),one([1,2])}


def triple(k,n):
    return (n+3*k)//2-2


def plain(k,n):
    return (n+3*k)//2-1


class Replay(TestCase):
    def test_seven(self):
        count = 0
        for pair in combinations(range(7),2):
            if min(pair)>2:
                continue
            count += 1
            log = []
            def ask(*pool):
                log.append(pool)
                return not set(pair).isdisjoint(pool)
            self.assertEqual(identify7(ask),set(pair))
            self.assertLessEqual(len(log),4)
        self.assertEqual(count,15)

    def test_recurrences(self):
        for k in range(3,70):
            for off in range(-1,120):
                n = 3*k+off
                if off%2:
                    miss = n-2 if off==-1 else 1+triple(k,n-2)
                    hit = 2+triple(k-1,n-1)
                else:
                    miss = 2+plain(k-1,n-2)
                    hit = 1+plain(k-1,n-1)
                self.assertLessEqual(max(miss,hit),triple(k,n))
            for m in range(1,k-1):
                n = 3*k-m
                for j in range(m):
                    self.assertLessEqual(m-1+j+triple(k-m+1,n-m+1-j),n-2)

    def test_small_row(self):
        self.assertGreater(comb(11,3)-2*comb(8,3)+comb(6,3),64)
        total = comb(11,3)-2*comb(8,3)+comb(5,3)
        self.assertEqual(total,63)
        for i,j,s in signatures(3,0):
            miss = comb(11-s,3)-comb(8-s+i,3)-comb(8-s+j,3)+comb(5-s+i+j,3)
            self.assertGreater(max(miss,total-miss),32)

    def test_critical_weight(self):
        coeff = [1]
        for _ in range(8):
            out = [0]*(len(coeff)+2)
            for i,z in enumerate(coeff):
                for j,w in enumerate((48,12,1)):
                    out[i+j] += z*w
            coeff = out
        self.assertLess(25*max(coeff),8*61**8)
        self.assertLess(25*50**6,8*61**6)

    def test_disjoint_terminal(self):
        for d in range(24,65):
            for h in range(d+1):
                count = sum((-1)**i*comb(h,i)*comb(3*(h-i)+2,d) for i in range(h+1))
                self.assertLessEqual(count*64**h,61**h*2**(2*d-1))

    def test_plateau_onset(self):
        for k in range(2,8):
            count = comb(3*k+6,k)-2*comb(3*k+1,k)+comb(3*k-4,k)
            self.assertGreater(count,2**(3*k-2))

    def test_normalized_policy_bound(self):
        # 7/3 - beta > 2/36, with beta = -log2(1-2**(-1/3)).
        from math import log2
        beta = -log2(1-2**(-1/3))
        self.assertGreater(beta,2)
        self.assertGreater((7/3-beta)*36,2)
