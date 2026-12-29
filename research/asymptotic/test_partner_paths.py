"""Exact local checks for PARTNER_PATHS.md. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
from unittest import TestCase
from test_path_crossings import t, mul

M,H=t.data[t.path(2)]
split=F('.9446')
a=t.weights(t.path(2),3)


def val(c,w):
    return sum(x*w**i for i,x in enumerate(c))


def D(c):
    return tuple(i*x for i,x in enumerate(c))


class Partner(TestCase):
    def test_left(self):
        w=split*t.P/t.Q
        self.assertLess(val(D(a),w),M*val(a,w))
        self.assertGreater(H+M*t.lg(1/split)+t.lg(t.Q**3*val(a,w)),F('.0001'))

    def test_join(self):
        for m,z,margin in [(2,F(1),F('.008')),(4,split,F('.08'))]:
            w=z*t.P/t.Q
            d=t.weights(t.path(m),m+1)
            c=t.weights(t.path(m+3),m+4)
            # Independent decomposition by the two good endpoints.
            neg=t.chain_counts(False,m,1,0)[0]
            lost=mul((0,1,1,0),neg)
            self.assertEqual(tuple(i-j for i,j in zip(mul(a,d),lost)),c)
            gain=1+H+M*t.lg(1/z)+t.lg(t.Q**3*val(c,w)/val(d,w))
            self.assertGreater(gain,margin)
            sign=[x-y-M*u for x,y,u in zip(mul(D(c),d),mul(c,D(d)),mul(c,d))]
            for j in range(len(sign)):
                self.assertGreater(sum(sign[i]*comb(i,j)*w**(i-j)
                                       for i in range(j,len(sign))),0,(m,j))

    def test_keep(self):
        R,K=t.data[t.path(5)]
        self.assertEqual((R,K),(F('3.63'),F('5.288')))
        w=t.P/t.Q
        self.assertLess(val(D(a),w),(R-M)*val(a,w))
        bound=1+H-K-(R-M)*t.lg(1/split)-t.lg(t.Q**3*val(a,w*split))
        self.assertGreater(bound,F('.016'))

# Vertices are bit masks. Return sufficient comparisons against P4 or
# the special detached P2. Limit the adjoining block to five vertices.
def witness(edges,y=1):
    def near(x):
        return [e for e in edges if e&x]
    def others(x):
        return [e for e in near(x) if not e&y]
    def pick(e):
        return e&-e
    nb=[e^y for e in near(y) if e.bit_count()==2]
    for b,c in combinations(nb,2):
        ext=others(b|c)
        if len(ext)<=2:
            block=y|b|c
            for e in ext:
                if e&~(b|c):
                    block|=pick(e&~(b|c))
            return 4,block
    for b in nb:
        ext=others(b)
        if not ext:
            return 4,y|b
        if len(ext)!=1:
            continue
        rest=ext[0]^b
        if rest.bit_count()>=2:
            u=pick(rest)
            return 4,y|b|u|pick(rest^u)
        u=rest
        if len(near(y))==len(near(u))==1 and len(near(b))==2:
            return 2,y|b|u
        for e in others(u):
            if e&b or e.bit_count()!=2:
                continue
            v=e^u
            more=[a for a in others(v) if a!=e]
            if len(more)<=1:
                return 4,y|b|u|v|(pick(more[0]^v) if more else 0)


class Fibers(TestCase):
    def test_graphs(self):
        # Every simple graph on five vertices, every exterior word.
        pairs=[i for i in range(32) if i.bit_count()==2]
        for mask in range(1<<len(pairs)):
            edges=[e for j,e in enumerate(pairs) if mask>>j&1]
            self.verify(edges)
        # Add one arbitrary wider clause, including redundant clauses.
        for e in range(32):
            if e.bit_count()>=3:
                for mask in range(1<<len(pairs)):
                    self.verify([e]+[a for j,a in enumerate(pairs) if mask>>j&1])

    def verify(self,edges):
        ans=witness(edges)
        if not ans:
            return
        m,block=ans
        size=block.bit_count()
        self.assertLessEqual(size,5)
        for x in range(32):
            if x&block:
                continue
            allw=[0]*(size+1)
            good=[0]*(size+1)
            for word in range(32):
                if word&~block or not all(e&(word|x) for e in edges):
                    continue
                k=word.bit_count()
                allw[k]+=1
                good[k]+=int(not word&1)
            if not sum(allw):
                continue
            neg,hit=t.chain_counts(False,m,1,0)
            d=tuple(i+j for i,j in zip(neg,hit))
            if m==2:
                self.assertEqual(tuple(allw),d)
            # All polynomial coefficients certify the comparison here.
            self.assertTrue(all(i>=j for i,j in zip(mul(neg,allw),mul(d,good))),
                            (edges,block,x))

    def test_families(self):
        for m in range(1,50):
            for i in range(m+1):
                mode,block=witness(t.path(m),1<<i)
                self.assertEqual(mode,2 if m==2 and i in (0,m) else 4)
                self.assertLessEqual(block.bit_count(),5)
                if m>=2:
                    self.assertEqual(witness(t.path(m)+(1+(1<<m),),1<<i)[0],4)
