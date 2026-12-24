"""Replay U_CHAIN witnesses on physical assignments."""
from unittest import TestCase
from test_pair_tree import all_bits, assignments, route, tree
from test_miss_counts import count

live = all_bits ^ 28672
pools = (7, 56, 448, 3584, 32769)
double = pools + (65544,)
reduced = live ^ 65544 ^ 16
rows = (7, 32769, 448, 3584)


class Chain(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.policy = tree('u_17524.txt', reduced, 7, rows, 15, 17524)

    def test_first_pair(self):
        paths = set()
        hits = 0
        for x in assignments(live, 8, pools):
            if x & 65544:
                hits += 1
                continue
            self.assertTrue(x & 48)
            path = ('H' + route(self.policy, x ^ 16) if x & 16 else
                    'M' + route(self.policy, x ^ 32))
            self.assertLessEqual(len(path), 16)
            self.assertNotIn(path, paths)
            paths.add(path)
        self.assertEqual((len(paths), hits), (30593, 39616))
        self.assertEqual(count(23, 8, double), hits)

    def test_later_misses(self):
        for q in (32770, 163840):
            source = live ^ q ^ 1
            perm = {8: 1, 16: 2, 32: 4, 65536: 32768}
            for i in range(6, 12):
                perm[1 << i] = 1 << i
            def spare(mask):
                return [1 << i for i in range(26) if mask >> i & 1]
            perm.update(zip(spare(source ^ sum(perm)), spare(reduced ^ sum(perm.values()))))
            self.assertEqual(set(perm), set(spare(source)))
            self.assertEqual(set(perm.values()), set(spare(reduced)))
            paths = set()
            for x in assignments(live ^ q, 8, double):
                self.assertTrue(x & 1)
                y = sum(b for a, b in perm.items() if a & x)
                self.assertTrue(all(y & r for r in rows))
                paths.add(route(self.policy, y))
            self.assertEqual(len(paths), 17524)
            self.assertEqual(count(23, 8, double + (q,)), 22092)

    def test_cross_hit(self):
        tree('u_20991.txt', live, 8, double + (18,), 15, 20991)
        self.assertEqual(count(23, 8, double + (18,)), 20991)
