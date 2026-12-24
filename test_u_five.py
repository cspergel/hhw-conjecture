"""Independent path and count checks for U_FIVE.md."""
from collections import Counter
from unittest import TestCase
from test_pair_tree import all_bits, assignments, tree, route, hit_policy, miss_policy, four
from test_miss_counts import count

five = (7, 56, 448, 3584, 28672)
extension = 98305


def five_policy():
    live = all_bits ^ extension ^ 2
    small = tree('u_30888.txt', live, 7, five[1:], 16, 30888)
    hit, miss = hit_policy(), miss_policy()

    def solve(x):
        if not x & extension:
            if x & 2:
                return 'MH' + route(small, x & live)
            return 'MM' + route(small, x & live & ~4)
        # 1 becomes 4, 2 and 4 become 1 and 2. The two new bits
        # become 8 and 16. Translate the four isolates together.
        y = ((x & 1) << 2 | (x & 6) >> 1 | (x & 98304) >> 12
             | (x & 32760) << 2 | (x & ~131071))
        return 'HH' + hit(y) if y & four else 'HM' + miss(y)

    return solve


class Five(TestCase):
    def test_paths(self):
        solve = five_policy()
        paths = Counter(solve(x) for x in assignments(all_bits, 8, five))
        self.assertEqual((len(paths),max(paths.values()),max(map(len,paths))),
                         (142155,1,18))
        self.assertEqual(Counter(p[:2] for p in paths),
                         dict(MM=24462,MH=30888,HM=39555,HH=47250))

    def test_counts(self):
        self.assertEqual(count(23,8,five+(32769,)),40905)
        self.assertEqual(count(23,8,five+(1146880,)),41553)
        edge = five+(229377,)
        self.assertEqual(count(26,8,edge),98685)
        self.assertEqual(count(22,8,edge),44955)
        self.assertEqual(count(26,8,edge+(3932160,)),53730)
        self.assertEqual(count(26,8,five+(1015808,)),98010)
        self.assertEqual(count(26,8,five+(1015808,32769)),53892)
