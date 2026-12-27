"""Rational checks for BACKGROUND_SOURCES. Bit one means defective."""
from fractions import Fraction as Q
from itertools import combinations
from functools import cache
from unittest import TestCase

edges=tuple((1<<i)|(1<<j) for i in range(2) for j in range(2,5))
@cache
def mass(pools):
    return sum(23**d.bit_count()*102**(7-d.bit_count())
               for d in range(128) if all(d&e for e in pools))

def product_hits(seq):
    # Count just selected hits, with other positive tests in the history.
    past=()
    v=Q(1)
    for pool,selected in seq:
        if selected:v*=Q(mass(past+(pool,)),mass(past))
        past+=(pool,)
    return v

class Background(TestCase):
    def test_constants(self):
        z=Q('.50954')
        for p,rate,target,vs in [
            (Q('.184'),Q(100,103)-Q('.408'),Q('.05'),('.5844','.606','.683','.658','.728')),
            (Q('.164'),Q(100,103),Q('.018'),('.560','.578','.657','.637','.700'))]:
            for (i,j),v in zip(((0,0),(0,1),(0,2),(1,0),(1,1)),vs):
                n=6-2*i-j
                lower=(p**(2-i)*Q('1.815')**j+(1-Q('.185')**2)*p**(3-i-j))/Q('1.151')**(i+j)
                self.assertGreater(lower,Q(v)**n)
                self.assertGreater(rate*n*Q('2.8')*(Q(v)-z)**2,target)

    def test_prior_background(self):
        # All nonempty single background pools touching an outside label.
        # Add a shared extra label 5 in every possible subset of the six hits.
        h=Q(mass(edges),mass(()))
        count=0
        for outside in range(64,128):
            for padded in range(64):
                queries=tuple(e|(32 if padded>>i&1 else 0) for i,e in enumerate(edges))
                hits=product_hits([(outside,False)]+[(a,True) for a in queries])
                self.assertGreaterEqual(hits,h)
                count+=1
        print('background histories',count)
        mass.cache_clear()

    def test_forks(self):
        # Enumerate starts on seven positions. Each fork uses a selected edge
        # and either another selected edge or a leg leaving the five vertices.
        forks=set()
        for a in edges:
            for b in edges+tuple((1<<i)|(1<<j) for i in range(5) for j in (5,6)):
                if a!=b and a&b:forks.add(tuple(sorted((a,b))))
        starts=[(f,) for f in forks]+[(f,g) for f,g in combinations(forks,2)
                                     if not (f[0]|f[1])&(g[0]|g[1])]
        p=Q(23,125)
        F=p+(1-p)*p*p
        for start in starts:
            initial=sum(start,())
            j=sum(e not in edges for e in initial)
            v=product_hits([(e,False) for e in initial]+[(e,True) for e in edges if e not in initial])
            self.assertGreaterEqual(v,(p*p*(2*p-p*p)**j+(1-p*p)*p**3)/F**len(start))
        print('incoming fork configurations',len(starts))
        mass.cache_clear()

    def test_interleaved_failure(self):
        seq=[(edges[0]|32,True),(96,False)]+[(e,True) for e in edges[1:]]
        product=product_hits(seq)
        h=Q(mass(edges),mass(()))
        self.assertTrue(Q('.02747')<product<Q('.02748')<Q('.03987')<h<Q('.03988'))
        # With padding 5 good, the outside label 6 witnesses the other hit.
        self.assertTrue(all((3|64)&e for e,_ in seq))

