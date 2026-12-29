"""Directed arithmetic for CROSS_GATE.md and PADDED_LIMIT.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_pending import P,Q,lg
from test_switch_exit import E

s,z,u=F('.68'),F('.16'),F('.54')
mu=F('.5')+4*P
m=(mu-s*(1+z))/(1-s)
D=F('1.56')
extra=F('.125')
# Upper bound for the original triple debt.
W=-(mu+4*E)*lg(P)-(3-mu)*lg(Q-E)-1


def h(x):
    return -x*(-lg(1/x))-(1-x)*(-lg(1/(1-x)))


def entropy_low(masses,counts):
    total=0
    for x,n in zip(masses,counts):
        # Errors in the two variable probabilities are below 17E.
        assert x>20*E and n>=1
        total+=(x-20*E)*lg(n/(x+20*E))
    return total


class Gate(TestCase):
    def test_entry(self):
        self.assertGreater(1+lg(1-u)+extra,F('.004'))
        self.assertGreater(1+h(s)+s*(1+h(z)+lg(u))+
                           (1-s)*(D+lg(1-u))-W,F('.002'))
        self.assertGreater(2*h((m-1)/2)-D,F('.035'))
        self.assertTrue(F('1.48')<m<m+13*E<F('1.49'))

    def test_cross(self):
        for forced,bit in product([False,True],[1,2,4]):
            counts=[0]*5
            for a,b in product(range(1,8),repeat=2):
                if forced and not a&1:
                    continue
                if a&bit or b&1:
                    counts[a.bit_count()+b.bit_count()-2]+=1
            target=mu+(m if forced else mu)
            tail=list(map(F,['.12682','.01313','.00049'] if forced
                            else ['.07741','.00734','.00027']))
            three=target-2-sum((i+2)*t for i,t in enumerate(tail))
            masses=[1-three-sum(tail),three]+tail
            score=1+entropy_low(masses,counts)-W-(D if forced else W+extra)
            self.assertGreater(score,F('.005') if forced else F('.069'))


class Limit(TestCase):
    def test_leaf_bounds(self):
        totals=[0]*4
        for r,v,z3 in product([False,True],repeat=3):
            mass=F(20 if r else 80,100)*F(31 if v else 69,100)*F(28 if z3 else 72,100)
            for word in range(1,8):
                if not (r or word&1):
                    if word==4:
                        continue  # one orientation after projection
                    leaf=0
                elif v or word&2:
                    leaf=1
                elif z3 or word&4:
                    leaf=2
                else:
                    leaf=3
                w=word.bit_count()
                totals[leaf]+=mass*(8 if leaf<2 else 16)*(P+E)**w*Q**(3-w)
        for value,cap in zip(totals,['.98886','.98420','.98818','.99361']):
            self.assertLess(value,F(cap))
        self.assertLess(-lg(1/F('.99361')),F('-.009'))
