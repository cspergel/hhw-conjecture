"""Local restrictions and terminal arithmetic for THREE_HITS.md."""
from itertools import combinations, product
from math import comb
import unittest
from test_three_levels import cap


def words(labels, clauses):
    for i in range(len(labels)+1):
        for choice in combinations(labels, i):
            x = set(choice)
            if all(x.intersection(c) for c in clauses):
                yield x


def count_goods(labels, clauses, g):
    return sum(len(x) == len(labels)-g for x in words(labels, clauses))


class ThreeHits(unittest.TestCase):
    def test_terminal(self):
        for labels, extra, expected in [('e', [], 6), ('ef', ['ef'], 11),
                                        ('efg', ['efg'], 18)]:
            g = 3 if len(labels)<3 else 4
            n = 4+len(labels)
            self.assertEqual(count_goods('abcd'+labels, ['abc','ad']+extra,g), expected)
            self.assertGreaterEqual((expected-1).bit_length(), n-2)
        for v in range(4,100):
            self.assertGreater(comb(v,2)-v//2-(v-3),1)

    def test_link_restrictions(self):
        for join in (False, True):
            labels = 'abcdef' if join else 'abcd'
            old = ['abc','ad'] + (['def'] if join else [])
            for good in (['bc','bg'] if join else ['bc','bd','cd','bg','dg']):
                for x in words(labels+'g',['def'] if join else []):
                    if 'a' in x and not x.intersection(good):
                        self.assertTrue(all(x.intersection(q) for q in old))
            for x in words(labels,old):
                self.assertGreaterEqual(len(x),1+int(join))
            # Pivot and private singleton. The opposite side survives.
            for good in ('b','c') if join else ('b','c','d'):
                for x in words(labels,['def'] if join else []):
                    if 'a' in x and good not in x:
                        self.assertTrue(all(x.intersection(q) for q in old))
            # All private contacts up to symmetry between opposite sides.
            for y in ('b','c') if join else ('b','c','d'):
                pivot = 'd' if join else 'a'
                triple = 'def' if join else 'abc'
                retired = set('def'+y if join else 'abcd')
                self.assertEqual(len(retired),4)
                for x in words(labels,[]):
                    if x & retired != {pivot,y}:
                        continue
                    self.assertTrue(all(x.intersection(q) for q in old))
                    self.assertIn(pivot,triple)
                    self.assertNotEqual(y,pivot)

    def test_costs(self):
        # Removed active vertices, removed defects, released premium,
        # binary blocks added, links deleted.
        def move(v, k, premium, binary, links):
            return v-3*k+premium, -v+binary+links
        self.assertEqual(move(2,1,1,0,1),(0,-1))
        for r in (0,2):
            dr, delta = move(3,1,1,0,1)
            self.assertEqual(1+delta+cap(r+dr)-cap(r),0)
        self.assertEqual(move(4,2,2,0,1),(0,-3))
        self.assertEqual(move(4,2,1,0,1),(-1,-3))
        for donor in [(1,0,0,0,0),(2,1,2,1,0),(3,1,1,1,0),(3,1,1,0,1)]:
            dr, change = move(*donor)
            self.assertEqual(dr,1)
            self.assertGreaterEqual(1+change-3,-4)
        for r in range(1,50):
            self.assertGreaterEqual(1-3+cap(r-1)-cap(r),-3)

    def test_small_states(self):
        # Free, pair, isolated triple, pendant, join.
        for f,b,h,p,j in product(range(12),range(8),range(6),range(4),range(4)):
            v = f+2*b+3*h+4*p+6*j
            for g in range(1,min(v,8)):
                r = 2*v-3*g-2*b-h-p-2*j
                if r<0:
                    continue
                self.assertGreater(v-g,b+h+p+2*j)
                if p and r==0:
                    self.assertTrue(f or b or h or p+j>1)
                    if g<=4:
                        self.assertIn((g,f,b,h,p,j),[(3,1,0,0,1,0),
                                                     (3,0,1,0,1,0),(4,0,0,1,1,0)])
                if g==3 and f>=3 and not r:
                    self.assertEqual(p+j,0)


if __name__ == '__main__':
    unittest.main()
