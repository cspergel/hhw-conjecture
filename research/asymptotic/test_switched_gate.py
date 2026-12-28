"""Enumerate small conditional gate histories and pair assignments."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase


class Switch(TestCase):
    def test_history(self):
        # Old clauses may overlap. Each listed clause has one packet position.
        for history in product(product((1,2,4),(1,2,3)),repeat=3):
            for old in range(4):
                forced=0
                for x,r in history:
                    if not r&old:
                        forced|=x
                before={v for v in range(1,8)
                        if all(v&x or old&r for x,r in history)}
                self.assertEqual(before,{v for v in range(1,8) if v&forced==forced})
                for x in (1,2,4):
                    miss={v for v in before if not v&x}
                    if forced&x:
                        self.assertFalse(miss)
                        continue
                    if not forced:
                        self.assertEqual(len(miss),3)
                    else:
                        self.assertEqual(len(miss),2**(2-forced.bit_count()))
                    for z in (1,2,4):
                        if z==x or forced&~z:
                            continue
                        self.assertEqual({v for v in miss if v&z},{z,7^x})

    def test_weights(self):
        # Exact affine identities modulo p^2 - 3p/2 + 1/4.
        def mul(a,b):
            x,y=a
            u,v=b
            return x*u-y*v*F(1,4),x*v+y*u+y*v*F(3,2)
        def add(a,b):
            return tuple(x+y for x,y in zip(a,b))
        p=(0,1)
        q=(1,-1)
        for k in [1,2]:
            # A test of a still-free position when some other one is forced.
            self.assertEqual(add(mul(q,(k,2-k)),mul(p,(k+1,2-k))),(k,3-k))
        double=(0,1)
        single=(F(1,2),F(-1,2))
        self.assertEqual(add(double,add(single,single)),(1,0))
        self.assertEqual(add(mul(double,(2,0)),add(single,single)),(1,1))
