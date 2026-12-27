"""Local arithmetic and graph checks for STAR_CENTERS.md."""
from fractions import Fraction as Q
from itertools import combinations
from functools import cache
from unittest import TestCase

def options(edges,j):
    deg=[sum(i in e for e in edges) for i in range(6)]
    return {i for i in range(6) if sum(deg[k]==1 and tuple(sorted((i,k))) in edges
            for k in range(6))>=j}

@cache
def outcomes(edges,j):
    choices=options(edges,j)
    if not choices:return frozenset([edges])
    return frozenset(res for v in choices
                     for res in outcomes(tuple(e for e in edges if v not in e),j))

class Stars(TestCase):
    def test_products(self):
        for b,j,p in [(30,4,Q('.188')),(28,3,Q('.177')),(24,2,Q('.154'))]:
            self.assertLess((1-p)**100*2**b,1)
            self.assertLess((p+(1-p)*p**j)*8*(1-p)**2,1)
        self.assertLess(1,4*Q('.812')**3)
        self.assertLess(Q(1,9)+Q(8,729),Q(1,8))
        self.assertGreater(Q('.813')**10*8,1)
        self.assertGreater(Q('.187')+Q('.813')*Q('.187')**2,Q('.19'))
        self.assertGreater(Q('.19')**5*2**12,1)

    def test_rounding(self):
        for i in range(1001):
            u=Q(i,1000)
            w=Q('.70') if 700<i<=720 else Q('.76') if 720<i<760 else u
            for x in (-1,2):
                self.assertGreaterEqual((w-u)*x,-Q('.04'))
        for b in (Q('.30'),Q('.5')):
            rho=Q('.5')-b
            self.assertGreaterEqual(2*b-3*rho,0)
            self.assertLessEqual(3*rho,1)
            self.assertEqual(2+2*rho,3-2*b)

    def test_peeling(self):
        es=list(combinations(range(6),2))
        for mask in range(1<<len(es)):
            graph=tuple(e for i,e in enumerate(es) if mask>>i&1)
            last=set()
            for j in (2,3,4):
                finals=outcomes(graph,j)
                self.assertEqual(len(finals),1)
                result=set(next(iter(finals)))
                self.assertTrue(last<=result)
                last=result
                if j==2 and any(len(set(a+b))==3 for a,b in combinations(result,2)):
                    # A triangle or a path of three edges has a middle
                    # edge whose endpoints both have degree at least two.
                    self.assertTrue(any(all(sum(i in f for f in graph)>=2 for i in e)
                                        for e in graph))
        outcomes.cache_clear()
        print("all 32768 labeled six-vertex graphs, three thresholds")

    def test_projection_warning(self):
        star=tuple((0,i) for i in range(1,5))
        self.assertEqual(outcomes(star,4),{()})
        self.assertEqual(outcomes(star[:2],4),{star[:2]})
