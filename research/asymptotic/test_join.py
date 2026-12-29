"""Small labeled comparisons for verify_join.py."""
from itertools import product
from unittest import TestCase
from test_pending import dim,weights,binomial
from test_narrow import inventory,conv
from verify_join import joints,setup,rem,project,projection


class Join(TestCase):
    def test_graph(self):
        with inventory():
            pairs=joints()
            self.assertEqual(len(pairs),1657)
            for i in [0,1,2,56,57,1652,1653,1654,1655,1656]:
                graph,_,_=setup(pairs[i])
                n=dim(graph)
                self.assertEqual(rem(pairs[i],0),weights(graph,n))
                for mask in range(1,1<<n):
                    if any(mask&g==g for g in graph):
                        continue
                    neg=rem(pairs[i],mask)
                    residual=tuple(g&~mask for g in graph)
                    exact=weights(residual,n-mask.bit_count())+(0,)*mask.bit_count()
                    self.assertEqual(neg,exact)
                    links=projection(graph,mask)
                    if links:
                        minimal={x for x in residual if not any(x!=y and x&y==y for y in residual)}
                        isolated={x for x in minimal if x.bit_count()==2 and
                                  all(x==y or not x&y for y in minimal)}
                        rest=weights(tuple(minimal-isolated),n-mask.bit_count()-2*links)
                        self.assertEqual(links,len(isolated))
                        reduced=conv(rest,binomial(links))
                        pred=(0,)*links+tuple(x<<links for x in reduced)+(0,)*mask.bit_count()
                        self.assertEqual(project(neg,links),pred)

    def test_pairs(self):
        for b,j in product(range(1,6),range(7)):
            raw=binomial(j)
            coded=raw
            for _ in range(b):
                raw=conv(raw,(0,2,1))
                coded=conv(coded,(0,2,2))
            self.assertEqual(project(raw,b),coded)
