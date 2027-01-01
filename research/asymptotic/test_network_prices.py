"""Exact small checks for NETWORK_PRICES.md."""
from fractions import Fraction as F
from itertools import combinations
from unittest import TestCase
from test_layer_replay import subsets

def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1

def network(rows,pool):
    if any(r&~pool==0 for r in rows):
        return None
    forced=0
    for r in rows:
        rem=r&~pool
        if rem.bit_count()==1:
            forced|=rem
    items=list(bits(forced))
    count=sum(bool(r&forced) for r in rows)
    private=[sum(r&forced==y for r in rows) for y in items]
    return count-len(items), private

class Network(TestCase):
    def test_constants(self):
        r,R=F(1495,1000),F(1501,1000)
        p,q=F(33,100),F(665,1000)
        A,B=F(7,10),F(3,10)
        for w in range(1,6):
            self.assertLess(F(791,1000)*(R*w+B/A*(w-1))/r**w,F(127,100))
        self.assertLess(A*(R*6-r**6)+5*B,-F(1,100))
        self.assertGreater(A*(r**6*2*(r-1)/(r+1)-R)-B,1)
        self.assertEqual(A*(F(35,100)-F(27,100)),F(56,1000))
        allowed=[{1,2},{1,2,3,4},{1,2,3,4,5},{2,3}]
        for w,c,d,ok in zip(range(2,6),(84,142,161,123),(20,65,76,25),allowed):
            def gap(extra,gain):
                return A*(R*w-r**w*(1+gain))+B*(w-1-extra)
            self.assertLess(gap(0,0),F(c,100))
            self.assertLess(gap(6,0),0)
            for l in range(6):
                single=gap(l,q*p**l)
                self.assertLess(single,F(d,100) if l in ok else 0)
                for i in range(l+1):
                    self.assertLess(gap(l,q*(p**i+p**(l-i))),-F(9,100))

    def test_shared_partner(self):
        # Both queried endpoints force the same middle vertex.
        q=F(2,3)
        rows=[3,6]
        pool=5
        self.assertEqual(network(rows,pool),(1,[2]))
        words=[a for a in range(8) if all(a&r for r in rows)]
        weights={a:2**(3-a.bit_count()) for a in words}
        miss=F(weights[2],sum(weights.values()))
        self.assertEqual(miss,q*q/(1+q*(1-q)))
        self.assertGreater(miss,q*q/(1+q*(1-q))**2)

    def test_hypergraphs(self):
        # All live clauses of size >=2 on four labels, including overlaps
        # and supersets. Also all sets of <=3 clauses on five labels.
        for n in (4,5):
            mask=(1<<n)-1
            candidates=[r for r in range(1,mask+1) if r.bit_count()>=2]
            for size in range(len(candidates)+1 if n==4 else 4):
                for rows in combinations(candidates,size):
                    weights={a:2**(n-a.bit_count()) for a in subsets(mask)
                             if all(a&r for r in rows)}
                    total=sum(weights.values())
                    for pool in range(1,mask+1):
                        data=network(rows,pool)
                        if data is None:
                            continue
                        l,private=data
                        self.assertGreaterEqual(l,sum(k-1 for k in private))
                        miss=sum(v for a,v in weights.items() if not a&pool)
                        self.assertLessEqual(miss*(1+sum(F(2,3**k) for k in private)),
                                             total*F(2,3)**pool.bit_count())
