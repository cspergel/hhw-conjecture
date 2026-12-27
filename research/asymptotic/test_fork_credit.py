"""Finite checks for FORK_CREDIT. Independent unrestricted minimax."""
from fractions import Fraction as Q
from functools import cache
from unittest import TestCase

def minimax(n,c,u):
    # weights scaled by 100, bits are defectives
    pools=range(1,1<<n)
    a,b=100+2*u,100-u
    @cache
    def value(family):
        if len(family)==1:
            d=family[0].bit_count()
            return -a*d-b*(n-d)
        best=10**9
        splits=set()
        for query in pools:
            yes=tuple(x for x in family if x&query)
            if not yes or len(yes)==len(family) or yes in splits:continue
            splits.add(yes)
            no=tuple(x for x in family if not x&query)
            best=min(best,100+max(value(yes),value(no)))
        return best
    start=tuple(x for x in range(1<<n)
                if all(x&(3<<(3*i)) and x&(5<<(3*i)) for i in range(c)))
    return value(start)

class ForkCredit(TestCase):
    def test_carry_sign(self):
        from itertools import product
        # Nondecreasing prices may begin negative.
        for counts in product(range(6),repeat=4):
            prices=(-6,2,12,19)
            score=sum(g*(i-j) for g,i,j in zip(prices,(0,)+counts,counts))
            self.assertGreaterEqual(score+20*counts[-1],counts[-1])
        self.assertLess(Q(8,9)**20*2,Q(1,2))
        self.assertGreater(Q(8,9)**25*2**6,1)
        self.assertLess(Q(4,5)**10*8,1)

    def test_conditional_mass(self):
        # Old fork 01,02. Query pair 13 then arbitrary negative pool.
        # Compute the resulting conditional probabilities by enumeration.
        p=Q(9,50)
        q=1-p
        old={x:p**x.bit_count()*q**(4-x.bit_count()) for x in range(16)
             if x&3 and x&5}
        self.assertEqual(sum(old.values()),p+q*p*p)
        for no in range(16):
            neg=sum(m for x,m in old.items() if not x&no)
            self.assertLessEqual(neg/sum(old.values()),q**no.bit_count())
            # New edge 13 forces a three-edge path unless reduced.
            if no==1:
                hit=sum(m for x,m in old.items() if not x&no and x&10)
                self.assertEqual(hit/sum(old.values()),q*p*p/(p+q*p*p))

    def test_mixed_minimax(self):
        for n,c in [(3,1),(4,1),(5,1),(6,2)]:
            for u in [50,60,69,70]:
                self.assertGreaterEqual(minimax(n,c,u),-(150+u)*c)

    def test_arithmetic(self):
        for u in range(50,71):
            a,b,r=100+2*u,100-u,u-50
            self.assertEqual(a,200+2*r)
            self.assertGreaterEqual(300-a,r)
            self.assertGreaterEqual(100-b,r)
            self.assertGreaterEqual(100-2*b,r)
            self.assertGreaterEqual(2*b,3*r)
            self.assertLessEqual(3*r,100)
            self.assertGreaterEqual(200-r,0)

    def test_switch(self):
        # Rational enclosures, no floating logarithms.
        lo,hi=Q('0.18774760'),Q('0.18774761')
        self.assertGreater(8*(1-lo)**10,1)
        self.assertLess(8*(1-hi)**10,1)
        def mass(p):return p+(1-p)*p*p
        self.assertGreater(mass(lo)**10000 * 2**(24000-1916),1)
        self.assertLess(mass(hi)**10000 * 2**(24000-1917),1)

    def test_enlarged_mark(self):
        # The marked x,y,z component is isolated in the auxiliary clauses.
        # Try every possible nonempty outside family on three other bits.
        for mask in range(1,256):
            outside=[v for v in range(8) if mask>>v&1]
            states=[w|(v<<3) for v in outside for w in range(8) if w&3 and w&5]
            for j in range(3,6):
                extra=1<<j
                if all(x&(1|extra) for x in states):
                    self.assertTrue(all(x&extra for x in states))
