"""Certificate for the crossing-pair path alternative."""
from fractions import Fraction as Q
from itertools import combinations
from unittest import TestCase

from test_path_cost import low_log
from test_slot_mass import entropy
from test_stars_reserve import blocks, sizes, log


def margin(R,i,B,Z,P=None):
    c=Q(134-31*R,100)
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


def transition(rows,t):
    # Output defectives removed, goods removed, row drop, depth spent, debt count
    shared={x for x in set().union(*rows) if sum(x in r for r in rows)==2}
    if shared&t:
        return 1,0,2,1,0
    if len(t)>=3:
        return 0,0,-1,1,0
    touched=[r for r in rows if t&r]
    if not touched:
        return None
    if len(touched)==1:
        if len(t)==2 and t<=touched[0]:
            return 1,0,1,2,0
        if shared&touched[0]:
            return 1,len(t),2,1,0
        return 1,len(t),1,2,0
    if touched[0]&touched[1]:
        return 1,2,2,1,0
    return 1,0,1,1,1


class CrossingClocks(TestCase):
    def test_corners(self):
        for R in (2,4):
            for i in range(3):
                for f,z in [(0,[290,290,284][i]),(Q(13,25),[251,249,245][i])]:
                    self.assertGreater(margin(R,i,f,z if R==2 else 234),0)
                for P,g,j,h,z in [(20,215,382,127,[262,264,256][i]),
                                  (24,263,367,170,[248,246,236][i])]:
                    p=Q(P,100)
                    upper=sum(x*(low_log(1/x)+Q(1,16384)) for x in (p,1-p))
                    self.assertGreater(2*entropy(p/2,1-p/2)-upper,Q(g,1000))
                    for f in (Q(13,25),1):
                        target=(j*f+h*(1-f))*(1000-g)/10**6
                        self.assertGreater(margin(R,i,f,z if R==2 else 234,P),target)
        self.assertGreater(margin(4,0,1,230),0)

    def test_moves(self):
        triples=list(map(set,combinations(range(6),3)))
        queries=[set(t) for n in (1,2,3) for t in combinations(range(7),n)]
        seen=set()
        for n in range(4):
            for rows in combinations(triples,n):
                if any(sum(x in r for r in rows)>2 for x in range(6)):
                    continue
                for t in queries:
                    move=transition(rows,t)
                    if move is None:
                        continue
                    d,g,h,c,m=move
                    self.assertLessEqual(23990*d+3005*g,10000*(h+c)+3990*m)
                    self.assertLessEqual(g,2*d)
                    seen.add(move)
        self.assertEqual(len(seen),8)
