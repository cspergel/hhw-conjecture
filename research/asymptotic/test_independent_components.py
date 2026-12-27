"""Exact finite checks of the four-component extraction."""
from itertools import combinations, product
from unittest import TestCase

def satisfied(x,edges):
    return all(x&e for e in edges)

class Components(TestCase):
    def test_four_vertices(self):
        mandatory={3,6,12}
        other=sorted(set(range(1,16))-mandatory)
        seen=set()
        for m in range(1<<len(other)):
            es=mandatory|{v for i,v in enumerate(other) if m>>i&1}
            if any(a&b==a for a in es for b in es if a!=b):continue
            triangles=[t for t in combinations(es,3) if
                       (t[0]|t[1]|t[2]).bit_count()==3]
            if triangles:
                t=triangles[0]
                outside=15^(t[0]|t[1]|t[2])
                self.assertEqual(outside.bit_count(),1)
                for x in range(16):
                    self.assertEqual(satisfied(x|outside,es),satisfied(x,t))
                seen.add('triangle')
            else:
                self.assertIn(es,[mandatory,mandatory|{9}])
                seen.add('cycle' if 9 in es else 'path')
        self.assertEqual(len(seen),3)

    def test_independent_count(self):
        for n,edges in [(3,[7]),(3,[3,5,6]),(4,[3,6,12]),(4,[3,6,12,9])]:
            good=[x for x in range(1<<n) if satisfied(x,edges)]
            reservoir=2*n+4
            total=2*n+2
            for x,y in product(good,repeat=2):
                remaining=total-x.bit_count()-y.bit_count()
                self.assertTrue(2<=remaining<=reservoir-2)
                self.assertGreater(len(list(combinations(range(reservoir),remaining))),0)

    def test_crossings(self):
        # Three supports, one outside label. All single additional requirements.
        sets=[7,56,448]
        for p in range(1,1024):
            incident=[s for s in sets if s&p]
            for mask in range(8):
                keep=[s for i,s in enumerate(sets) if mask>>i&1]
                if len(incident)>=2 and all(s in keep for s in incident[:2]):continue
                if sum(bool(s&p) for s in keep)>=2:
                    self.assertTrue(p&~sum(keep))
