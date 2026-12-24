"""Independent lower bound by exact inclusion-exclusion and isolated pairs."""
from functools import lru_cache
from math import comb
from unittest import TestCase


def clean(rows):
    kept = []
    for x in sorted(rows, key=int.bit_count):
        if all(x & y != y for y in kept):
            kept.append(x)
    return tuple(sorted(kept))


@lru_cache(maxsize=250000)
def count(n, k, rows):
    if not rows:
        return comb(n, k)
    x, rest = rows[0], rows[1:]
    miss = count(n-x.bit_count(), k, tuple(y & ~x for y in rest))
    return count(n, k, rest) - miss


def normalize(n, k, rows, height):
    if n == k:  # A feasible all-defective child is already a singleton.
        return n, k, (), height
    rows = clean(rows)
    keep = []
    for x in rows:
        if 1 <= x.bit_count() <= 2 and all(y == x or not x & y for y in rows):
            if k <= 0 or n <= k:
                raise ValueError("Invalid contraction")
            n -= 1
            k -= 1
            height -= x.bit_count()-1
        else:
            keep.append(x)
    # Renumber only occupied columns. All other live items are free.
    cols = []
    for i in range(max(keep, default=0).bit_length()):
        col = tuple((x >> i) & 1 for x in keep)
        if any(col):
            cols.append(col)
    cols.sort()
    if len(cols) > n:
        raise ValueError("Too many columns")
    rows = tuple(sorted(sum(c[j] << i for i, c in enumerate(cols))
                        for j in range(len(keep))))
    return n, k, rows, height


def moves(n, k, rows, total, cap):
    groups = {}
    for i in range(n):
        col = tuple((x >> i) & 1 for x in rows)
        groups[col] = groups.get(col, 0) | (1 << i)
    groups = list(groups.values())

    def extend(start, q):
        for i in range(start, len(groups)):
            x, u = groups[i], q
            while x:
                u |= x & -x
                x &= x-1
                rest = tuple(y & ~u for y in rows)
                z = count(n-u.bit_count(), k, rest)
                if not z or total-z > cap:
                    break
                if z <= cap and z < total:
                    yield u, z, rest
                yield from extend(i+1, u)
    return extend(0, 0)


@lru_cache(maxsize=200000)
def excluded(n, k, rows, height, depth):
    total = count(n, k, rows)
    if total <= 1:
        return False
    if height <= 0 or total > 1 << height:
        return True
    if not depth:
        return False
    cap = 1 << (height-1)
    choices = sorted(moves(n, k, rows, total, cap), key=lambda m: abs(2*m[1]-total))
    for q, z, rest in choices:
        miss = normalize(n-q.bit_count(), k, rest, height-1)
        hit = normalize(n, k, rows+(q,), height-1)
        first, second = (miss, hit) if z >= total-z else (hit, miss)
        if not excluded(*first, depth-1) and not excluded(*second, depth-1):
            return False
    return True


class LowerBound(TestCase):
    def test_singleton_miss(self):
        self.assertTrue(excluded(26, 9, (), 23, 6))

    def test_pair_restriction(self):
        self.assertTrue(excluded(26, 8, (), 22, 10))
