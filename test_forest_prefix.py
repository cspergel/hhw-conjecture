"""Local lower bounds for FOREST_PREFIX.md. Python 3.10+, standard library."""
from functools import cache
from math import comb
from unittest import TestCase


@cache
def count(k, n, pools):
    """Inclusion-exclusion. Only union sizes matter, even with holes in labels."""
    if k < 0 or k > n:
        return 0
    if not pools:
        return comb(n, k)
    a = pools[-1]
    return count(k, n, pools[:-1]) - count(
        k, n - a.bit_count(), tuple(x & ~a for x in pools[:-1]))


def representatives(k, n, pools, minimum):
    groups = {}
    for i in range(n):
        key = tuple(j for j, x in enumerate(pools) if x >> i & 1)
        choices = groups.setdefault(key, [0])
        choices.append(choices[-1] | (1 << i))
    # Once a partial query hits too often, adding any items only worsens it.
    classes = list(groups.values())

    def extend(start, q):
        for j in range(start, len(classes)):
            for add in classes[j][1:]:
                r = q | add
                m = n - r.bit_count()
                miss = tuple(x & ~r for x in pools)
                if m < k or count(k, m, miss) < minimum:
                    break
                yield r
                yield from extend(j + 1, r)
    yield from extend(0, 0)


def reduce_state(pools):
    keep = []
    for x in sorted(set(pools), key=int.bit_count):
        if not any(y & x == y for y in keep):
            keep.append(x)
    # Relabel ALL live constrained positions densely after misses/contractions.
    active = sorted({i for x in keep for i in range(x.bit_length()) if x >> i & 1})
    return tuple(sum(1 << j for j, i in enumerate(active) if x >> i & 1)
                 for x in keep)


@cache
def excluded(k, n, pools, budget, depth):
    """True certifies impossibility. False is inconclusive."""
    assert all(0 < a < 1 << n for a in pools)
    total = count(k, n, pools)
    if total <= 1:
        return False
    if total > 1 << budget:
        return True
    for x in pools:
        if x.bit_count() <= 2 and all(not x & y for y in pools if y != x):
            rest = reduce_state(tuple(y for y in pools if y != x))
            return excluded(k - 1, n - 1, rest, budget + 1 - x.bit_count(), depth)
    if depth == 0:
        return False
    cap = 1 << (budget - 1)
    for q in representatives(k, n, pools, max(1, total - cap)):
        if not q:
            continue
        m = n - q.bit_count()
        if m < k or comb(m, k) < total - cap:
            continue
        miss = tuple(x & ~q for x in pools)
        z = count(k, m, miss)
        if not z or z == total or max(z, total - z) > cap:
            continue
        children = [(m, reduce_state(miss)), (n, reduce_state(pools + (q,)))]
        # Try short witnesses on either side first.
        if not any(excluded(k, size, p, budget - 1, d)
                   for d in dict.fromkeys([min(depth - 1, 1), depth - 1]) for size, p in children):
            return False
    return True


class Prefix(TestCase):
    def test_short_obstructions(self):
        self.assertTrue(excluded(6, 24, (7, 56), 16, 7))
        self.assertTrue(excluded(7, 24, (7, 56, 448), 17, 7))

    def test_isolated_miss(self):
        for pools in [(7, 25, 224), (7, 25, 98), (7, 9, 104)]:
            self.assertTrue(excluded(7, 24, pools, 17, 7))

    def test_negative_controls(self):
        self.assertFalse(excluded(6, 24, (7, 56), 16, 1))
        self.assertFalse(excluded(7, 24, (7, 56, 448), 17, 1))
        self.assertFalse(excluded(2, 7, (7,), 4, 7))  # REPLAY
        self.assertEqual(reduce_state((0b110000, 0b1100000000)), (3, 12))
        self.assertEqual(count(6, 24, (7, 56)), 44632)
        self.assertEqual(count(7, 24, (7, 56, 448)), 86301)
