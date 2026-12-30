"""Mixed cut coefficients and endpoint splitting for LINKED_PATH.md."""
from itertools import combinations
from unittest import TestCase
from test_linked_path import mul


H = [5,14,14,6,1]
K = [1,8,10,5,1]


class MixedWindow(TestCase):
    def test_coefficients(self):
        n = 0
        for q in range(60,120):
            a = [1]
            for _ in range(q):
                a = mul(a,K)
            for m in range(q+1):
                # a = K^w H^m (1+z)^(2m), w=q-m.
                w = q-m
                b = a[:2*q+1]
                for r in range(2*q//3,2*q+1):
                    if r != 2*q//3:
                        for _ in range(3):
                            b = [x+y for x,y in zip(b,[0]+b)]
                    if 3*r >= 2*q:
                        self.assertGreater(b[r]**20,1 << (20*(3*r+3*m+w)+q),
                                           (q,m,r))
                        n += 1
                if m < q:
                    # Exact division using K(0)=1, then add one link.
                    v = []
                    for i in range(len(a)-4):
                        x = a[i]
                        v.append(x)
                        for j,c in enumerate(K):
                            a[i+j] -= c*x
                    self.assertFalse(any(a))
                    a = mul(v,mul(H,[1,2,1]))
        self.assertEqual(n,675580)

    def test_splitting(self):
        # Two private triples, four ordinary items, one slot pair.
        # Return endpoints may be in the slot pair or coincide across tests.
        def counts(p,t):
            out = [0]*10
            for v in range(1<<12):
                if v&7 and v&56 and v&3072 and v&(1|p) and v&(8|t):
                    out[v.bit_count()-3] += 1
            return out
        lower = mul(mul(K,K),[2,1])
        self.assertEqual(counts(64|128,256|512),lower)
        choices = [a|b for a,b in combinations([64,128,256,512,1024,2048],2)]
        for p in choices:
            for t in choices:
                self.assertTrue(all(x>=y for x,y in zip(counts(p,t),lower)))

    def test_only_wide_returns(self):
        # 363 labels with 121 defectives. One positive pair redeemed,
        # then sixty triples, each followed by a mixed hit on x,y,z.
        a = [1]
        for _ in range(60):
            a = mul(a,K)
        # l = 182, r = 60. 120 positions serve as pads.
        for _ in range(62):
            a = mul(a,[1,1])
        self.assertEqual(122+(a[60]-1).bit_length(),370)
