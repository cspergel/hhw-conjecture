"""Exact product adversary checks. No external dependencies."""
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations
from unittest import TestCase


@lru_cache(None)
def height(s):
    if len(s) == 1:
        return 0
    return 1 + min(max(height(a), height(b)) for a,b in splits(s)
                   if a and b)


def splits(s):
    for q in range(1 << max(s).bit_length()):
        yield (tuple(x for x in s if x&q),
               tuple(x for x in s if not x&q))


def types():
    # p+,p- below are retained factors in 2^height, or zero if impossible.
    out = set()
    for d in range(1,5):
        base = [i for i in range(32) if i.bit_count() == d]
        for k in range(1, len(base)+1):
            for s in combinations(base,k):
                h = height(s)
                for a,b in splits(s):
                    u,v = [F(2**height(t), 2**h) if t else F(0) for t in (a,b)]
                    out.add((u,v))
    return out


def orientation_counts():
    words = [sum(1 << (2*i+((v>>i)&1)) for i in range(3)) for v in range(8)]
    out = set()
    for k in range(1,9):
        for a in combinations(words,k):
            free = [3 << (2*i) for i in range(3)
                    if all(x ^ (3 << (2*i)) in a for x in a)]
            for q in range(64):
                out.add((F(sum(bool(x&q) for x in a),k),
                         sum(bool(q&m) for m in free)))
    return out


def sharp_tree(x,y,i):
    # Transcript on two orientations and a single defective i in 0..4.
    def code(t,n):
        return format(t, '0%db' % n)
    if not (x or y):
        return '0'+code(i,3)
    if x and i:
        return '10'+str(y)+code(i-1,2)
    if i:
        return '111'+code(i-1,2)
    if x:
        return '1101'+str(y)
    return '1100'


class MixedRank(TestCase):
    def test_product_moves(self):
        exterior = types()
        counts = orientation_counts()
        self.assertIn((F(1,4),F(1,2)),exterior)
        for p,k in counts:
            if k:
                self.assertGreaterEqual(p,1-F(1,2**k))
            for u,v in exterior:
                # Factors include one real depth. Orientations alone may
                # be restricted when the exterior query always misses.
                hit = 2*p
                ext = 2*u
                miss = 2*(1-p)*v
                best = max(hit,ext,miss)
                if k:
                    self.assertGreaterEqual(best,2-F(2,2**k))
                if best < 1:
                    self.assertTrue(0 < p < F(1,2))
                    self.assertTrue(0 < u <= F(1,4))
                    self.assertEqual(v,F(1,2))
                    self.assertGreaterEqual(best,F(2,3))
                    self.assertEqual(best == F(2,3),p == F(1,3))
                for t in (F(1),F(5,4),F(3,2),F(2)):
                    # Weight a genuine exceptional miss by t.
                    factor = t if 0 < u < F(1,2) and v == F(1,2) else 1
                    self.assertGreaterEqual(max(hit,ext,miss*factor),2*t/(2+t))

    def test_actual_or_tree(self):
        rows = []
        for x in range(2):
            for y in range(2):
                for i in range(5):
                    word = (1<<x) | (4<<y) | (16<<i)
                    rows.append((word,sharp_tree(x,y,i)))
        self.assertEqual(len({s for _,s in rows}),20)
        self.assertEqual(max(len(s) for _,s in rows),5)
        self.assertEqual(height(tuple(16<<i for i in range(5))),3)
        prefixes = {s[:j] for _,s in rows for j in range(len(s))}
        for pre in prefixes:
            group = [(w,s) for w,s in rows if s.startswith(pre)]
            self.assertTrue(all(len(s)>len(pre) for _,s in group))
            queries = [q for q in range(512) if all(
                int(s[len(pre)]) == bool(w&q) for w,s in group)]
            self.assertTrue(queries,pre)
            if pre == '':
                self.assertIn(2|8,queries)
            if pre == '1':
                self.assertIn(1|16,queries)
