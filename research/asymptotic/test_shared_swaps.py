"""Finite checks for SHARED_SWAPS.md."""
from functools import lru_cache
from itertools import combinations, product
from math import comb
from unittest import TestCase


def lower_check(groups,edges):
    # Each domain stores its possible good labels as bit masks.
    n=sum(len(g) for g in groups)
    words=[sum(v) for v in product(*groups)
           if all(not (sum(v)&e==e) for e in edges)]
    goal=n-len(groups)-7*len(edges)//9
    queries={sum(1<<j for j,w in enumerate(words) if q&w==q)
             for q in range(1,1<<n)}
    @lru_cache(None)
    def solves(state,h):
        if state.bit_count()<=1:
            return True
        if h<=0 or state.bit_count()>1<<h:
            return False
        for q in queries:
            yes,no=state&~q,state&q
            if yes and no and solves(yes,h-1) and solves(no,h-1):
                return True
        return False
    assert not solves((1<<len(words))-1,goal-1)
    solves.cache_clear()


class Shared(TestCase):
    def test_constants(self):
        for q in range(1,17):
            a=max((q+2)*2**(q-1),max(comb(q,j)*2**(q-j) for j in range(q+1)))
            self.assertGreaterEqual(a**7,2**(9*q+2))
        self.assertGreater(3**51,18**3*2**68)
        self.assertGreater(54**3,19**3*16)

    def test_exact(self):
        for sizes in [(2,2),(2,3),(3,3),(2,2,2),(3,2,2),(4,2,2),(3,3,2)]:
            groups=[tuple(1<<(sum(sizes[:i])+j) for j in range(s))
                    for i,s in enumerate(sizes)]
            pairs=[a|b for x,y in combinations(groups,2)
                   for a in x[1:] for b in y[1:]]
            for k in range(min(4,len(pairs))+1):
                for edges in combinations(pairs,k):
                    lower_check(groups,edges)

    def test_binary(self):
        # Every matching between option labels on up to four binary
        # groups. Both values at every vertex occur in a solution.
        for n in range(1,5):
            pairs=[(a,b) for a,b in combinations(range(2*n),2) if a//2!=b//2]
            for k in range(n+1):
                for edges in combinations(pairs,k):
                    if len(set(v for e in edges for v in e))<2*k:
                        continue
                    options=set()
                    for choices in product(*[(2*i,2*i+1) for i in range(n)]):
                        if all(a not in choices or b not in choices for a,b in edges):
                            options.update(choices)
                    self.assertEqual(options,set(range(2*n)))
