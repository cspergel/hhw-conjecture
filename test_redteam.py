"""Independent attacks on the first-contact lemma and its proof constants."""
from functools import lru_cache
from fractions import Fraction as F
from unittest import TestCase


def exact_depth(n, family):
    """Feasibility by height, with all OR queries and no adversary rules."""
    patterns = []
    for query in range(1, 1 << n):
        patterns.append(sum(1 << i for i, x in enumerate(family) if not x & query))
    patterns = set(patterns)

    @lru_cache(None)
    def fits(state, height):
        count = state.bit_count()
        if count <= 1:
            return True
        if count > 1 << height:
            return False
        possible = {state & q for q in patterns} - {0, state}
        for child in sorted(possible, key=lambda a: abs(2*a.bit_count()-count)):
            other = state ^ child
            if max(child.bit_count(), other.bit_count()) > 1 << (height-1):
                continue
            if fits(child, height-1) and fits(other, height-1):
                return True
        return False

    for height in range(n+1):
        if fits((1 << len(family))-1, height):
            return height
    raise AssertionError(family)


def worst_square(family, marked, p):
    """Exact maximum of S**2 over all exterior laws, by Cauchy-Schwarz.

    Inside each exterior assignment all admissible marked strings have
    the same weight because their total number of ones is fixed.
    """
    n = 3*marked
    counts = {}
    for x in family:
        key = x >> n
        k = (x & ((1 << n)-1)).bit_count()
        old_k, c = counts.get(key, (k, 0))
        assert old_k == k
        counts[key] = (k, c+1)
    return sum(c*c * p**k * (1-p)**(n-k) for k, c in counts.values()) / (1-(1-p)**3)**marked


def families():
    # All increasing exterior families through four outside items for one
    # mark and one outside item for two marks. Include full-count leaves.
    for marked, limit in [(1, 4), (2, 1)]:
        for outside in range(limit+1):
            n = 3*marked+outside
            for law in range(1, 1 << (1 << outside)):
                if any(law >> x & 1 and not law >> (x | (1 << i)) & 1
                       for x in range(1 << outside) for i in range(outside)):
                    continue
                groups = {}
                for x in range(1 << n):
                    if not law >> (x >> (3*marked)) & 1:
                        continue
                    if all(x & (7 << (3*i)) for i in range(marked)):
                        groups.setdefault(x.bit_count(), []).append(x)
                for family in groups.values():
                    yield n, marked, family


def check_weighted():
    count = 0
    for n, marked, family in families():
        limit = 1 << exact_depth(n, family)
        for p in (F(2051, 10000), F(2019, 10000)):
            ratio = worst_square(family, marked, p)/limit
            if ratio**200 * 2**(7*marked) > 1:
                raise AssertionError((n, family, p, limit))
        count += 1
    return count


class RedTeam(TestCase):
    def test_weighted(self):
        self.assertGreater(check_weighted(), 500)

    def test_negative_control(self):
        # With one isolated triple and exactly one defective, depth is 2.
        # An overclaim of one full extra bit per mark must fail.
        family = [1, 2, 4]
        self.assertGreater(2*worst_square(family, 1, F(2019, 10000)),
                           1 << exact_depth(3, family))


if __name__ == "__main__":
    print("Exact-depth families checked:", check_weighted())
