"""Independent finite checks for SIDE_RESIDUALS.md."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement, product
from collections import Counter
from unittest import TestCase

class Residuals(TestCase):
    def test_wide(self):
        z=Q('.50954')
        for j,c in [(164,4),(169,30),(174,37),(176,67),(184,150)]:
            p=Q(j,1000)
            q=1-p
            threshold=Q(c,10000)
            self.assertGreater(1-q**5-z,0)
            self.assertGreater((1-q**5-z)**2,threshold)
            # For a <= z both deviations are bounded below by the
            # comparison at z. Otherwise enclose a in width .001.
            def cost(a,b):
                return (a-z)**2+max(0,1-q**3*(1-p/b)-z)**2
            lower=min(cost(z+Q(t,1000),z+Q(t+1,1000)) for t in range(491))
            self.assertGreater(lower,threshold)
            print('width four after selected hit',j,'lower millionths',int(lower*10**6))

    def test_patterns(self):
        # Assign up to three positive sources on two extras and four
        # side labels. Include initial edges (possibly missing their X).
        extras={0,1}
        side={2,3,4,5}
        counts=Counter()
        for pattern in product([False,True],repeat=4):
            live={v for v,b in zip(sorted(side),pattern) if b}
            clauses=[frozenset(c) for size in (2,3)
                     for c in combinations(sorted(extras|side),size)
                     if live.intersection(c) and (extras.intersection(c) or size==2)]
            for sources in combinations_with_replacement(clauses,3):
                final=[c&live for c in sources]
                if any(a<=b or b<=a for a,b in combinations(final,2)):
                    counts['unused']+=1
                    continue
                pairs=[e for e in final if len(e)==2]
                degree=Counter(v for e in pairs for v in e)
                # Each bare fork edge meets exactly one other edge.
                if any(sum(bool(e&f) for f in pairs)!=2 for e in pairs):
                    counts['surplus']+=1
                    continue
                occurrence=Counter(v for c in sources for v in c)
                for c,e in zip(sources,final):
                    if len(e)==1:
                        leaf,=e
                        if len(c)==3:
                            self.assertIn(len(c&extras),(1,2))
                    else:
                        self.assertEqual(sorted(degree[v] for v in e),[1,2])
                        leaf,=[v for v in e if degree[v]==1]
                        if len(c)==3:self.assertEqual(len(c&extras),1)
                    self.assertEqual(occurrence[leaf],1)
                counts['private']+=1
        self.assertEqual(set(counts),{'unused','surplus','private'})
        print('side residual triples',dict(counts))

