"""Independent split counts for SEVENTH.md by forward dynamic programming."""
from collections import defaultdict
from unittest import TestCase

# Each old pool occurs in three entries across these lists.
# A pair of letters represents one position common to its two pools.
MATCHING = 'AB CD A A B B C C D D E E E F F F'.split()
ADJACENT = 'AB BC A A B C C D D D E E E F F F'.split()


def split(items, query):
    # Track defective count, set of already hit pools, and seventh answer.
    dp = {(0, frozenset(), False): 1}
    for i in range(26):
        labels = frozenset(items[i]) if i < len(items) else frozenset()
        nxt = defaultdict(int, dp)  # item i is good
        for (weight, hits, answer), n in dp.items():
            if weight < 8:
                nxt[weight + 1, hits | labels, answer or i in query] += n
        dp = nxt
    return tuple(dp[8, frozenset('ABCDEF'), answer] for answer in [False, True])


class Counts(TestCase):
    def test_root_counts(self):
        for items, expected in [(MATCHING,107920), (ADJACENT,101088)]:
            self.assertTrue(all(sum(x in item for item in items)==3 for x in 'ABCDEF'))
            self.assertEqual(split(items,set()), (expected,0))

    def test_four_surviving_types(self):
        # A private, B private, D private and first fresh are 2, 4, 7 and 16.
        for query, expected in [
                ({2,16,17}, (44388,56700)), ({4,7}, (45030,56058)),
                ({4,16,17}, (49113,51975)), ({16,17,18,19}, (43740,57348))]:
            self.assertEqual(split(ADJACENT,query),expected)

    def test_reused_witness(self):
        self.assertEqual(split(MATCHING,{2,16,17}), (47629,60291))
        self.assertEqual(split(ADJACENT,{7,16,17}), (40797,60291))
