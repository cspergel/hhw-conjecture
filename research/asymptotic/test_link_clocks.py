"""Linked block counting, deletion prices and five-choice products."""
from itertools import product
from unittest import TestCase
from test_stars_reserve import blocks as base, sizes as lengths, log
blocks=base.copy()
sizes=lengths.copy()
from test_slot_mass import entropy

from fractions import Fraction as Q
from itertools import combinations
def poly(rows):
    labels=set().union(*rows)
    return [sum(all(set(c)&r for r in rows) for c in combinations(labels,j))
            for j in range(len(labels)+1)]
def add():
    for a in range(3):
        for b in range(a+1):
            rows=[{0,1,2},{3,4,5},{0,3}]
            for j in [1,2][:a]+[4,5][:b]:
                rows.append({j,6+2*j,7+2*j})
            blocks.append(poly(rows))
            sizes.append(len(rows))
add()



def margin(R,i,B,Z,P=None):
    c=Q(142-33*R,100)
    m=blocks[i]
    b=c*B
    a=(c-b)/sizes[i]
    z=Q(Z,1000)
    u=1+R-3*b-a*(len(m)-1)
    left=1
    v=c-Q(2399,1000)-Q(3005,10000)*R
    types=[(a,m)]
    if P is not None:
        p=Q(P,100)
        left-=b*(1+p)
        v+=2*b+b*entropy(p,1-p)
    else:
        types.append((b,[0,3,3,1]))
    for count,poly in types:
        H=sum(x*z**j for j,x in enumerate(poly))
        for j,x in enumerate(poly):
            if x and count:
                q=x*z**j/H
                v+=count*q*log(x/q)
                left-=count*q*j
    assert 0<left<u
    return (v+entropy(left,u-left))/c



def legal_masks():
    # Two centers and four leaves on six real items.
    states=[(1<<x)|(1<<y) for x,y in [(0,3),(0,4),(0,5),(1,3),(2,3)]]
    return sorted({sum(1<<j for j,w in enumerate(states) if not w&q)
                   for q in range(64)}-{0})


def greedy(n):
    masks=legal_masks()
    words=list(product(range(5),repeat=n))
    rectangles=[sum(1<<i for i,w in enumerate(words)
                    if all((m>>x)&1 for m,x in zip(t,w)))
                for t in product(masks,repeat=n)]
    def check(s,h):
        if s.bit_count()==1:
            return 1
        if h:
            for r in rectangles:
                a=s&r
                b=s^a
                if a and b and max(a.bit_count(),b.bit_count())<=1<<(h-1):
                    return check(a,h-1)+check(b,h-1)
        raise AssertionError((n,s,h))
    return check((1<<len(words))-1,(len(words)-1).bit_length())


class LinkClocks(TestCase):
    def test_greedy(self):
        for n in range(1,4):
            self.assertEqual(greedy(n),5**n)

    def test_density(self):
        factors=[Q(i,d) for d in (4,5) for i in range(1,d)]
        possible=set()
        for n in range(1,4):
            for seq in product(factors,repeat=n):
                p=Q(1)
                for q in seq:
                    p*=q
                if Q(12,25)<p<Q(13,25):
                    possible.add(seq)
        self.assertEqual(possible,{(Q(1,2),),(Q(4,5),)*3})
        self.assertLess(Q(4,5)**4,Q(12,25))
        for m in range(1,37):
            h=(7*m+2)//3
            self.assertLessEqual(5**m,2**h)
            if 5**m<=2**(h-1):
                self.assertGreater(26*5**m,25*2**(h-1))

    def test_corners(self):
        f=Q(42,100)
        for R in (2,4):
            for i in [0,1,2,*range(6,12)]:
                for B,z in [(0,285),(f,247)]:
                    self.assertGreater(margin(R,i,B,z if R==2 else 234),0)
                for P,z,g,j,h in [(20,255,215,359,101),(24,242,263,309,154)]:
                    for B in (f,1):
                        goal=Q(1000-g,10**6)*(j*B+h*(1-B))
                        self.assertGreater(margin(R,i,B,z if R==2 else 234,P),goal)
        for i in [0,1,2,6,7,8,9,10,11]:
            self.assertGreater(margin(4,i,1,234),0)

    def test_debt(self):
        # D, E, deleted rows, tests, links charged.
        for d,e,h,c,l in [(1,0,2,1,0),(2,0,4,1,0),(3,0,6,1,2),
                          (2,0,3,2,0),(1,1,2,1,0),(1,2,2,1,0),
                          (2,1,4,1,1),(2,2,4,1,1),(2,2,3,2,1),
                          (3,2,6,1,2)]:
            self.assertLessEqual(23990*d+3005*e,10000*(h+c)+3990*l)
            self.assertLessEqual(e,2*d)
