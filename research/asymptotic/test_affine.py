"""Finite checks for AFFINE, LIST_TRANSFER and DEPTH_PROFILE."""
from functools import lru_cache
from math import inf
from unittest import TestCase
from test_ternary_runs import layer, fits


def tails(words, n):
    masks = {sum(1 << i for i, w in enumerate(words) if w & q)
             for q in range(1, 1 << n)}

    @lru_cache(None)
    def solve(f, height, threshold):
        if height < 0 or f.bit_count() > 1 << height:
            return inf
        if f.bit_count() == 1:
            return int(threshold <= 0)
        return min(solve(a, height-1, threshold-1) +
                   solve(f ^ a, height-1, threshold-1)
                   for a in {f & m for m in masks} - {0, f})

    return lambda H, h: solve((1 << len(words))-1, H, h)


@lru_cache(None)
def height(k, g, sizes=()):
    n = k+g+len(sizes)
    pools = [((1 << r)-1) << sum(sizes[:i]) for i, r in enumerate(sizes)]
    assert sum(sizes) <= n
    words = [w for w in layer(n, k+len(sizes)) if all(w & p for p in pools)]
    return next(h for h in range(n+1) if fits(words, n, h))


class Checks(TestCase):
    def test_profiles(self):
        for f in range(1, 16):
            words = [x for x in range(4) if f >> x & 1]
            F = tails(words, 2)
            for n, A in [(2, [1, 2]), (2, [0, 1, 3]), (3, [1, 2, 4]),
                         (2, [0, 1, 2, 3])]:
                P = tails([x+(a << 2) for x in words for a in A], n+2)
                for H in range(1, n+3):
                    for h in range(H+2):
                        self.assertGreaterEqual(P(H, h),
                            (len(A)-1)*F(H-1, h-1)+F(H, h))

    def test_augment(self):
        for sizes in [(2,), (3,), (4,), (2, 2), (2, 3), (3, 3)]:
            for k in range(1, 6):
                for g in range(1, 8-k-len(sizes)):
                    if sum(sizes) > k+g+len(sizes):
                        continue
                    h = height(k, g, sizes)
                    for j in range(len(sizes)):
                        new = list(sizes)
                        new[j] += 1
                        self.assertLessEqual(height(k, g+1, tuple(new)), h+1)

    def test_single(self):
        # One base defective has exact ordinary height by binary search.
        for g in range(3, 6):
            for r in (3, 4):
                t = g.bit_length()
                if height(1, g, (r,)) == t+1:
                    self.assertLessEqual(height(1, g+2, (r,)), t+2)
        # k=2,g=5 is the first saving in this row (21 inputs).
        self.assertEqual(height(2, 5), 5)
        self.assertEqual(height(2, 5, (3,)), 6)
        self.assertLessEqual(height(1, 5, (3,)), 4)

    def test_affine(self):
        self.assertGreater(3125**5, 256**5 * 2**18)
        for e in (4, 7, 9):  # thousandths
            seen = set()
            terminal = set()

            def visit(parts, J, T, b, z):
                key = parts, J, T, b, z
                if key in seen:
                    return
                seen.add(key)
                E = sum(parts)
                self.assertTrue(T-b <= E <= 3 and z <= 2*b <= 2*T)
                self.assertTrue(not J or len(parts) >= 2)
                slack = 400*T+(300-e)*z-1000*b
                if b and b == T:
                    self.assertLess(slack, 0)
                if slack < 0:
                    return
                self.assertLessEqual(b*e, 200*E)
                if E == 3:
                    terminal.add((parts, J))
                    self.assertLess(slack+400*J, 2000)
                    if not J and slack >= 1000:
                        self.assertEqual((T-b, z), (3, 2*b))
                        self.assertLess(slack+2*(300-e), 2000)
                    return
                self.assertLess(slack, 1000)
                self.assertTrue(not J or parts == (1, 1))
                # Triple with zero, one, or two private contacts.
                visit(tuple(sorted(parts+(1,))), J, T+1, b, z)
                for i in range(len(parts)):
                    new = list(parts)
                    new[i] += 1
                    visit(tuple(sorted(new)), J, T+1, b, z)
                if len(parts) == 2 and not J:
                    visit((3,), 0, T+1, b, z)
                    visit(parts, 1, T, b, z)
                if T >= 2:
                    for j in (1, 2):
                        visit(parts, J, T, b+1, z+j)
                        for i in range(len(parts)):
                            new = list(parts)
                            new[i] -= 1
                            visit(tuple(sorted(x for x in new if x)), 0, T, b+1, z+j)

            visit((), 0, 0, 0, 0)
            self.assertEqual(len(terminal), 5)
