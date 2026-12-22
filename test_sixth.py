"""Local checks for SIXTH.md, including an upper strategy validated on every input."""
from functools import cache
from itertools import combinations
from unittest import TestCase

from test_forest_prefix import count, excluded, reduce_state, representatives


def shape(n, edges, pairs=()):
    """Encode each edge by a shared bit. Complete each pool with private bits."""
    pools = [0] * n
    for j, (u, v) in enumerate(edges):
        pools[u] |= 1 << j
        pools[v] |= 1 << j
    i = len(edges)
    for v in range(n):
        while pools[v].bit_count() < (2 if v in pairs else 3):
            pools[v] |= 1 << i
            i += 1
    return tuple(pools)


@cache
def choose(k, n, p, budget):
    # Generate an upper strategy. Failure of a lower-bound check alone
    # never counts as a certificate. replay() tests the resulting decisions.
    total = count(k, n, p)
    half = 1 << (budget - 1)
    for q in representatives(k, n, p, max(1, total - half)):
        m = n - q.bit_count()
        miss = reduce_state(tuple(x & ~q for x in p))
        zeros = count(k, m, miss)
        if zeros > half or zeros == total:
            continue
        hit = reduce_state(p + (q,))
        if (not excluded(k, m, miss, budget - 1, budget - 1)
                and not excluded(k, n, hit, budget - 1, budget - 1)):
            return q
    raise AssertionError((k, n, p, budget))


def replay(bits):
    # A list of original positions, with None denoting a known zero.
    live = list(range(23))
    k, pools, path = 5, (7,), []

    def ask(q):
        assert len(path) < 15
        answer = any(live[i] in bits for i in range(len(live)) if q >> i & 1)
        path.append('1' if answer else '0')
        return answer

    while count(k, len(live), pools) > 1:
        small = next((x for x in pools if x.bit_count() <= 2
                      and all(not x & y for y in pools if x != y)), None)
        removed = 0
        if small is not None:
            first = small & -small
            removed = first
            if small != first and not ask(first):
                removed = small ^ first  # the partner is now known defective
                live[first.bit_length() - 1] = None
            k -= 1
            pools = tuple(x for x in pools if x != small)
        else:
            q = choose(k, len(live), pools, 15 - len(path))
            if ask(q):
                pools += (q,)
            else:
                removed = q
                pools = tuple(x & ~q for x in pools)

        # reduce_state packs positions from the inclusion-minimal pools first.
        minimal = [x for x in set(pools) if not any(y != x and y & x == y for y in pools)]
        survivors = [i for i in range(len(live)) if not removed >> i & 1]
        survivors.sort(key=lambda i: not any(x >> i & 1 for x in minimal))
        live = [live[i] for i in survivors]
        pools = reduce_state(pools)
    return ''.join(path)


class Sixth(TestCase):
    @classmethod
    def tearDownClass(cls):
        for f in (choose, count, excluded):
            f.cache_clear()

    def test_five_connected(self):
        cases = [
            ([(0,1),(0,2),(0,3),(0,4)], 232641, 5),
            ([(0,1),(0,2),(0,3),(1,4)], 240305, 6),
            ([(0,1),(0,2),(1,3),(2,4)], 247676, 5),
            ([(0,1),(0,2),(3,4)], 227369, 7),
        ]
        for edges, total, d in cases:
            p = shape(5, edges)
            self.assertEqual(count(8, 26, p), total)
            self.assertTrue(excluded(8, 26, p, 18, d))

    def test_projections(self):
        self.assertTrue(excluded(7, 24, (7,56,448,3584), 16, 6))
        self.assertTrue(excluded(7, 25, (3,6,12,112), 16, 7))
        for p in [(7,25,224), (7,25,98)]:
            self.assertTrue(excluded(6, 24, p, 15, 6))
        self.assertGreater(count(6, 23, (7,56)), 2**15)

    def test_triangle(self):
        e = [(0,1),(1,2),(0,2)]
        for attaches, pairs, d in [((), (), 7), ((0,), (), 3), ((0,0), (2,), 5), ((0,1), (2,), 6)]:
            p = shape(6, e + [(v, j+3) for j,v in enumerate(attaches)], pairs)
            self.assertTrue(excluded(8, 26, p, 17, d))
        for attaches in [(0,0),(0,1)]:
            p = shape(6, e + [(v, j+3) for j,v in enumerate(attaches)])
            self.assertGreater(count(8, 26, p), 2**17)

    def test_six_forests(self):
        # Each digit pair is an edge on the vertices 0 through 5.
        cases = [
            ("01 12 23 34 45", 0), ("01 02 03 04 05", 0),
            ("01 02 03 04 15", 0), ("01 02 03 14 15", 0),
            ("01 02 03 14 25", 0), ("01 02 03 14 45", 0),
            ("01 12 23 34", 0), ("01 02 03 04", 3), ("01 02 03 14", 0),
            ("01 02 03 45", 0), ("01 12 23 45", 0), ("01 12 34 45", 0),
            ("01 23 45", 0), ("01 12 34", 4), ("01 12 23", 7), ("01 02 03", 6)]
        for code, depth in cases:
            edges = [(int(i), int(j)) for i,j in code.split()]
            self.assertTrue(excluded(8, 26, shape(6, edges), 17, depth), code)

    def test_triple_upper(self):
        paths = sorted(replay(set(bits)) for bits in combinations(range(23), 5)
                       if bits[0] < 3)
        self.assertEqual(len(paths), 18145)
        self.assertEqual(max(map(len, paths)), 15)
        self.assertFalse(any(b.startswith(a) for a,b in zip(paths, paths[1:])))
