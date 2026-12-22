"""Research tests for TRIPLE_MENU.md. No search on the full cores."""
from itertools import product, permutations
from unittest import TestCase
from test_forest_prefix import count, excluded, reduce_state
from test_seventh_counts import split
from test_six_widths import layout
from test_seventh import types, MATCH, PATH
from test_isolated_four import menu as enlarged_menu

p = layout([3]*6, True)
items = 'A A AB B B C C C D D D E E E F F F'.split()
direct = {'2':-4, '6':4, 'C0':-5, 'C4':4, 'CD2':1, 'A0':-3,
          'A4':5, 'AC2':5, 'ACD0':2, 'AB2':6, 'AB3':2, 'ABC0':6, 'ABC1':2}
left = set('3 4 5 C1 C2 CD0 A1 A2 A3 AC0 AB0 AB1'.split())


def menu():
    for a, d, j in product(range(3), range(5), range(10)):
        old = 'AB'[:a]+'CDEF'[:d]
        q = {items.index(x) for x in old} | set(range(17, 17+j))
        if not q:
            continue
        mask = sum(1 << i for i in q)
        m = 26-len(q), reduce_state(tuple(x & ~mask for x in p))
        h = 26, reduce_state(p+(mask,))
        yield old+str(j), q, m, h


def signature(pools):
    return sorted(sum(1 << j for j, x in enumerate(pools) if x >> i & 1)
                  for i in range(26))


class TripleMenu(TestCase):
    def test_menu(self):
        entries = list(menu())
        self.assertEqual(len(entries), 149)
        seen = set()
        for k, q, m, h in entries:
            z, t = split(items, q)
            self.assertEqual(z+t, 86805)
            self.assertEqual((count(8, *m), count(8, *h)), (z,t), k)
            if max(z,t) <= 65536:
                seen.add(k)
        self.assertEqual(len(seen), 28)
        self.assertEqual(seen, set(direct) | left | {'C3','CD1','AC1'})

    def test_transfer(self):
        previous = {
            'C3': next(h for k,q,m,h in enlarged_menu() if k == 'C2'),
            'CD1': next(h for k,m,h in types(MATCH) if k == (3,'1')),
            'AC1': next(h for k,m,h in types(PATH) if k == (3,'1')),
        }
        for k,q,m,h in menu():
            if k in previous:
                n, pools = previous[k]
                self.assertEqual(n, h[0])
                target = signature(h[1])
                self.assertTrue(any(signature(order) == target
                                    for order in permutations(pools)), k)

    def test_direct(self):
        for k,q,m,h in menu():
            if k in direct:
                d = direct[k]
                child = m if d < 0 else h
                self.assertTrue(excluded(8, *child, 16, abs(d)), k)
                count.cache_clear()
                excluded.cache_clear()
    def test_eighth(self):
        # After fixing a shared point, use the five-triple lemma in SEVENTH.
        # After choosing a private pair, check the six surviving pools.
        from test_sixth import shape
        self.assertTrue(excluded(7,25,layout([3]*6,True),14,7))
        self.assertTrue(excluded(7,25,layout([3]*5+[5],False),14,4))
        for edges in [[(0,1),(2,3)], [(0,1),(1,2)], [(0,1),(1,2),(2,0)]]:
            self.assertGreater(count(7,25,shape(6,edges)),16384)
        gaps = []
        for key,q,m,(_,pools) in menu():
            if key not in left or len(q) < 3:
                continue
            self.assertEqual(len(pools),7)
            self.assertLessEqual(max(sum(x>>i & 1 for x in pools)
                                     for i in range(26)),2)
            self.assertTrue(all((x&y).bit_count() <= 1
                                for i,x in enumerate(pools) for y in pools[:i]))
            for x in pools:
                rest = [y for y in pools if y != x]
                degree = sum(bool(x&y) for y in rest)
                if x.bit_count()-degree < 2:
                    continue
                edges = sum(bool(y&z) for i,y in enumerate(rest) for z in rest[:i])
                if not edges and max(y.bit_count() for y in rest) < 5:
                    gaps.append((key,x))
        self.assertEqual(gaps,[(k,x) for k in ['3','4'] for x in p[:2]])
