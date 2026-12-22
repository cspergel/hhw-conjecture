"""Research tests for ISOLATED_FOUR.md. A negative depth selects the miss."""
from itertools import product
from unittest import TestCase

from test_forest_prefix import count, excluded, reduce_state
from test_seventh_counts import split
from test_six_widths import layout

POOLS = layout([3, 3, 4, 3, 3, 3], True)
ITEMS = 'A A AB B B C C C C D D D E E E F F F'.split()
ROWS = {
    '3': (59481, -4), '4': (47439, 5),
    'D0': (64794, -1), 'D1': (53676, -5), 'D2': (43854, 5),
    'C1': (60264, -4), 'C2': (49221, 8), 'CD0': (44010, 5),
    'A1': (61047, -4), 'A2': (49383, 8), 'AD0': (44760, 6),
    'AC0': (50247, 8), 'AB0': (54351, -6), 'AB1': (43821, 4),
}


def menu():
    # Number of private endpoints, number from C, number of isolated triples.
    for a, c, d, fresh in product(range(3), range(2), range(4), range(9)):
        old = 'AB'[:a] + 'C'[:c] + 'DEF'[:d]
        q = {ITEMS.index(x) for x in old} | set(range(18, 18+fresh))
        if not q:
            continue
        mask = sum(1 << i for i in q)
        miss = 26-len(q), reduce_state(tuple(x & ~mask for x in POOLS))
        hit = 26, reduce_state(POOLS + (mask,))
        yield old + str(fresh), q, miss, hit


class IsolatedFour(TestCase):
    def test_coverage(self):
        self.assertEqual(count(8, 26, POOLS), 106731)
        seen = {}
        queries = list(menu())
        self.assertEqual(len(queries), 215)
        for key, q, miss, hit in queries:
            z, h = split(ITEMS, q)
            self.assertEqual((count(8, *miss), count(8, *hit)), (z, h), key)
            if max(z, h) <= 65536:
                seen[key] = z
        self.assertEqual(seen, {k: z for k, (z, _) in ROWS.items()})

    def test_children(self):
        for key, _, miss, hit in menu():
            if key not in ROWS:
                continue
            with self.subTest(key=key):
                z, d = ROWS[key]
                child = miss if d < 0 else hit
                self.assertEqual(count(8, *child), z if d < 0 else 106731-z)
                self.assertTrue(excluded(8, *child, 16, abs(d)))
            count.cache_clear()
            excluded.cache_clear()
