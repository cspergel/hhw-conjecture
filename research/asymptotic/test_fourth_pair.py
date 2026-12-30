"""Exact supporting inequalities for FOURTH_PAIR.md. Standard library."""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
from unittest import TestCase
from test_marked_return import I, W, mu
from test_three_contact_limit import slope

Z = F(33,200)
LABELS = "xbcytu"
PROBES = (9,18,36)
P = (459,246,123,172)
# A tapped pair (or larger subset) may be accompanied by k outside bits.
CLOSE = {
    1: [('xb',0),('xc',0),('xy',0),('x',2),('b',3),('c',3),
        ('bc',2),('y',3),('by',2),('cy',2),('bcy',1),('',5)],
    2: [('xb',0),('xy',0),('bt',0),('yt',0),('xc',1),('bc',1),
        ('y',2),('by',1),('cy',1),('bcy',0),('t',2),('xt',1),
        ('ct',1),('xct',0),('x',3),('b',3),('c',4),('',6)],
    3: [(''.join(pair),0) for pair in combinations(LABELS,2)] +
       [(x,4) for x in 'xbc'] + [(x,5) for x in 'ytu'] + [('',10)]
}


def families(j):
    for code in range(1,1<<(1<<j)):
        S = [i for i in range(1<<j) if code>>i & 1]
        if all(i | (1<<v) in S for i in S for v in range(j)):
            yield S


def shift(a):
    return [sum(c*comb(i,k)*Z**(i-k) for i,c in enumerate(a) if i>=k)
            for k in range(len(a))]


def residual(j,pads):
    # 1000 times the target minus all earlier miss terms, at fixed pads.
    a=[2682,5828,0]
    if not pads&1:
        a[0]-=4*P[0]
        a[1]-=4*P[0]
    for w in range(1,8):
        word=w|(pads<<3)
        for i in range(j):
            if not word&PROBES[i]:
                if i:
                    a[w.bit_count()-1]-=(2<<i)*P[i]
                break
    return a


def gap(j,S,mask,k):
    # Enumerate the extra bits by weight. Multiply the input by (1+z)^k.
    g=[0]*(j+3+k)
    for pads in S:
        for h in range(k+1):
            n=comb(k,h)
            off=pads.bit_count()+h
            for i,c in enumerate(residual(j,pads)):
                g[off+i]-=n*c
            for w in range(1,8):
                word=w|(pads<<3)
                if all(word&m for m in PROBES[:j]) and (h or word&mask):
                    g[off+w.bit_count()-1]+=n*(2<<j)*sum(P[j:])
    return g


class Fourth(TestCase):
    def test_support(self):
        assert __debug__
        self.assertEqual(sum(P),1000)
        self.assertLess(slope(Z),mu.a-1)
        z=I(Z)
        m=1+z
        T=W+(mu-1)*z.log()
        low=(4*m*(m*m+m+1)/(4+3*z)).log()-T
        self.assertGreater(low.a,F('.001'))
        for term,bound in [(2-mu,'2.682'),((mu-1)/z,'5.828')]:
            self.assertLess((T+term.log()).b+F('.001'),I(bound).log().a)

    def test_prefix(self):
        for j in [1,2,3]:
            for pads in range(1<<j):
                a=residual(j,pads)
                self.assertGreater(shift(a)[0],0)
                self.assertGreaterEqual(min(shift(a)),0)
                # No dependence on later pad bits.
                for extend in range(8):
                    self.assertEqual(a,residual(j,pads | (extend<<j)))

    def test_closures(self):
        count=0
        for j,rows in CLOSE.items():
            sets=list(families(j))
            self.assertEqual(len(sets),[0,2,5,19][j])
            for name,k in rows:
                mask=sum(1<<LABELS.index(x) for x in name)
                self.assertLess(mask,8<<j)
                for S in sets:
                    count+=1
                    self.assertGreaterEqual(min(shift(gap(j,S,mask,k))),0,(j,name,k,S))
        self.assertEqual(count,2*12+5*18+19*22)

    def test_limits(self):
        # With the same allocations, a forced singleton does not suffice.
        for i in range(6):
            self.assertTrue(any(shift(gap(3,S,1<<i,0))[0]<0
                                for S in families(3)))


    def test_interruptions(self):
        for j,num in [(1,114),(2,118),(3,151)]:
            for S in families(j):
                a=check_escape(j,S,num,100)
                for i in range(8):
                    l=Z+F(i,4)
                    self.assertGreaterEqual(min(segment(a,l,l+F(1,4))),0)
                self.assertGreaterEqual(min(ray(a,Z+2)),0)


def check_escape(j,S,num,den):
    a=[0]*(j+3)
    for i in S:
        b=i.bit_count()
        for k,v in enumerate(residual(j,i)):a[b+k]-=den*v
        for w in range(1,8):
            if all((w|(i<<3))&e for e in PROBES[:j]):
                a[b+w.bit_count()-1]+=num*(1<<j)*sum(P[j:])
    return a

def ray(a,z):
    return [sum(c*comb(i,k)*z**(i-k) for i,c in enumerate(a) if i>=k)
            for k in range(len(a))]
def segment(a,l,r):
    d=len(a)-1
    p=ray(a,l)
    return [sum(p[i]*(r-l)**i*comb(d-i,j-i) for i in range(j+1)) for j in range(d+1)]


class Interleaving(TestCase):
    def test_coupled(self):
        # Alternate the two sets of probes until both have stopped
        # or reached three hits. Choose each final pair from the
        # other triple's index of first miss. Include cross-pad clauses.
        for z in [Z,F(1,4),F(1,2),F(1),F(3)]:
            def masses(i,mask):
                out=[0]*4
                if not i&1:
                    out[0]=4*459*(1+z)
                for w in range(1,8):
                    word=i*8+w
                    if not word&9:
                        continue
                    if not word&18:
                        out[1]+=984*z**(w.bit_count()-1)
                    elif not word&36:
                        out[2]+=984*z**(w.bit_count()-1)
                    elif word&mask:
                        out[3]+=2752*z**(w.bit_count()-1)
                return out
            masks=[3,10,48,6]
            data=[[masses(i,m) for m in masks] for i in range(8)]
            for clauses in [[9,18,36],[17,33,14],[42],[5,24,10,33]]:
                base=after=0
                for x,y in product(range(8),repeat=2):
                    if not all((x+8*y)&e for e in clauses):
                        continue
                    weight=z**(x.bit_count()+y.bit_count())
                    base+=weight*(2682+5828*z)**2
                    after+=weight*sum(data[x][b][a]*data[y][a][b]
                                      for a,b in product(range(4),repeat=2))
                self.assertGreaterEqual(after,base)
