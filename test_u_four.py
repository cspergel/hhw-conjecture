"""Independent replay of the disjoint-core reduction in U_FOUR.md."""
from collections import Counter
from unittest import TestCase
from test_pair_tree import all_bits, assignments, tree, route
from test_u_five import five_policy
from test_miss_counts import count

blocks = (448, 3584, 28672)
live = all_bits ^ blocks[2]


def swap_triples(x, i, j):
    lo, hi = sorted((i, j))
    d = 3*(hi-lo)
    return ((x & ~(blocks[lo] | blocks[hi])) |
            ((x & blocks[lo]) << d) | ((x & blocks[hi]) >> d))


def individuals(x, mask):
    # Fixed total weight determines the last live bit.
    return ''.join('H' if x >> i & 1 else 'M'
                   for i in range(26) if mask >> i & 1)[:-1]


class Disjoint(TestCase):
    def test_reduction(self):
        full = five_policy()
        a = live ^ 32769 ^ 2
        b = live ^ blocks[1] ^ 32768
        four_miss = tree('u_29142.txt', a, 7, (56,448,3584), 16, 29142)
        three = tree('u_21096.txt', b, 7, (7,56,448), 16, 21096)
        target = set(assignments(live, 8, (7,56,448,3584,32769)))
        self.assertEqual(len(target), 70209)
        pending = {p:set() for p in ('HHM','HMH','MHH')}
        done = set()
        counts = Counter()

        for x in assignments(all_bits, 8, (7,56)):
            p = ''.join('H' if x & pool else 'M' for pool in blocks[:2])
            if p == 'MM':
                # Stop the schedule after two misses.
                tail = individuals(x, all_bits ^ 448 ^ 3584)
            else:
                p += 'H' if x & blocks[2] else 'M'
                if p == 'HHH':
                    tail = full(x)
                elif p.count('H') == 2:
                    y = swap_triples(x, p.index('M'), 2)
                    if y & 32769:
                        self.assertNotIn(y,pending[p])
                        pending[p].add(y)
                        continue
                    tail = ('MH' + route(four_miss, y & a) if y & 2 else
                            'MM' + route(four_miss, y & a & ~4))
                else:
                    y = swap_triples(x, p.index('H'), 0)
                    if y & 98304:
                        tail = ('HH' + route(three, y & b) if y & 32768 else
                                'HM' + route(three, y & b & ~65536))
                    else:
                        tail = 'M' + individuals(y, live ^ 3584 ^ 98304)
            path = p + tail
            self.assertLessEqual(len(path),21)
            self.assertNotIn(path,done)
            done.add(path)
            counts[p] += 1

        for prefix, found in pending.items():
            self.assertEqual(found, target)
            self.assertEqual(21-len(prefix+'H'),17)
            self.assertFalse(any(path.startswith(prefix+'H') for path in done))
        self.assertEqual(len(done) + sum(map(len,pending.values())),707617)
        self.assertEqual(counts,dict(MM=80353,HMM=61884,MHM=61884,
                                     HHM=50238,HMH=50238,MHH=50238,HHH=142155))

    def test_counts(self):
        rows = (7,56,448,3584)
        self.assertEqual(count(23,8,rows),120447)
        self.assertEqual(count(21,8,rows),65097)
        self.assertEqual(count(23,8,rows+(9,)),81827)
        self.assertEqual(count(21,8,(5,9,56,448,3584)),38620)
        self.assertEqual(count(23,8,rows+(9,32832)),46958)

    def test_target_counts(self):
        p = (7,56,448,3584,32769)
        self.assertEqual(count(23,8,p),70209)
        for q,n in [(458752,40905),(98304,41067),(65544,39616)]:
            self.assertEqual(count(23,8,p+(q,)),n)
        # Test 98304 misses. Position 1 is forced and discharges 7.
        self.assertEqual(count(20,7,(56,448,3584)),29142)

    def test_extension_miss(self):
        rows = (56,448,3584)
        t = tree('u_29142.txt',live ^ 32769 ^ 2,7,rows,16,29142)
        paths = set()
        for x in assignments(live ^ 98304,8,(7,32769,*rows)):
            self.assertTrue(x & 1)
            y = (x & ~3) | (65536 if x & 2 else 0)
            path = route(t,y)
            self.assertNotIn(path,paths)
            paths.add(path)
        self.assertEqual(len(paths),29142)
