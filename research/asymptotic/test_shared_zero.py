"""Exact price and removal checks for SHARED_ZERO.md."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase

z=Q('.50954')
s=1-z
c=Q('2.88')
share=Q('.003')
rate=Q(100,103)-share
short=rate-295*Q('.0012')

def charge(p):
    q=1-p
    a=1-q**4
    b=1-q*q*(1-1/(1+q+q*q))
    w=(1/(2-p)-z)**2
    return (a-z)**2+(b-z)**2+2*w

class SharedZero(TestCase):
    def test_coefficient(self):
        # ln 2 = 2 atanh(1/3), bounding the tail geometrically.
        x=Q(1,3)
        upper=2*(x+x**3/3+x**5/(5*(1-x*x)))
        self.assertLess(c*upper,2)
        A=Q('2.465')
        B=295*c
        self.assertLess(2-A*z+A*A/(4*B),Q('.746'))
        self.assertLess(3-A*z-24*(z-Q('.4571'))+(A+24)**2/(4*B),Q('.746'))
        for k in range(4,8):
            h=1-Q('.816')**k
            lhs=(k if k<7 else 4+24*Q('.816'))-A*h-B*(h-z)**2
            self.assertLess(lhs,Q('.746'))
        for a in (short,rate):
            self.assertLess(a*(1+share),a+share)

    def test_prices(self):
        p=Q('.164')
        q=1-p
        self.assertGreater(1-q**4,z)
        self.assertGreater(1-q*q*(1-1/(1+q+q*q)),z)
        self.assertLess(2*(1/Q('1.8158')-z)**2,Q('.006'))
        self.assertGreater(1/(1+Q('.1842')*q)-z,Q('.078'))
        self.assertGreater(1-q*q*(1-1/(2-p))-z,Q('.123'))
        self.assertGreater(c*rate*charge(p),Q('.018'))
        self.assertGreater(c*short*charge(Q('.184')),Q('.025'))
        self.assertLess(Q('2.8')*(rate-Q('.372'))*charge(Q('.184')),Q('.025'))
        for left,a in [(p,rate),(Q('.184'),short)]:
            print('shared zero lower millionths',int(c*a*charge(left)*10**6))

    def test_two_singletons(self):
        # Two residual singleton leaves with up to three clearing
        # companions each. Integer order represents sequential zeros.
        from itertools import combinations
        subsets=[set(x) for k in (1,2,3) for x in combinations(range(6),k)]
        counts=[0,0]
        for a,b in product(subsets,repeat=2):
            late=max(a),max(b)
            counts[late[0]==late[1]]+=1
            for i in set(late):
                clauses=[e for e in (a,b) if max(e)==i]
                self.assertTrue(all({j for j in e if j>=i}=={i} for e in clauses))
        self.assertEqual(sum(counts),1681)
        print('distinct and coincident removals',counts)

    def test_isolation_after_zero(self):
        # Clause {D,X,R,L}, plus arbitrary positive contacts of D
        # with external bits U,V. Condition D good and enumerate the
        # chance of a subsequent hit on X,U,V.
        for p in (Q('.164'),Q('.184'),Q('.1842')):
            q=1-p
            for ext in range(8):
                clauses=[7]+[m for j,m in enumerate((8,16,24)) if ext>>j&1]
                for zero in (0,2,4,6):
                    den=hit=first=0
                    for x in range(32):
                        if x&zero or not all(x&m for m in clauses):continue
                        v=p**x.bit_count()*q**(5-x.bit_count())
                        den+=v
                        if x&1:first+=v
                        if x&25:hit+=v
                    self.assertEqual(first/den,p/(1-q**(3-zero.bit_count())))
                    self.assertGreaterEqual(hit/den,1-q*q*(1-p/(1-q**3)))

