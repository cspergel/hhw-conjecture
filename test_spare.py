"""Constructive upper bounds after disjoint positive triples, not at the root."""
from itertools import combinations, product
from unittest import TestCase


def one_hot_guess(ask, rows):
    """Guess one item per positive triple, spending at most five tests for three.

    The guarantees concern one-hot inputs, but all branches are defined even
    when several members of some row are defective. Items are integer labels.
    """
    if len(rows) < 3:
        return [x if ask(x) else y if ask(y) else z for x, y, z in rows]
    A, B, C = rows
    if not ask(A[0], B[0]):
        a = A[1] if ask(A[1]) else A[2]
        b = B[1] if ask(B[1]) else B[2]
        return [a, b] + one_hot_guess(ask, [C])
    if not ask(A[1], C[0]):
        if ask(B[0]):
            a, b = (A[0] if ask(A[0]) else A[2]), B[0]
        else:
            a, b = A[0], (B[1] if ask(B[1]) else B[2])
        return [a, b, C[1] if ask(C[1]) else C[2]]
    if ask(A[0]):
        return [A[0]] + one_hot_guess(ask, [B]) + [C[0]]
    if ask(C[0]):
        return [A[1] if ask(A[1]) else A[2], B[0], C[0]]
    return [A[1], B[0], C[1] if ask(C[1]) else C[2]]


def residual_bound(m, s):
    """m hit triples, s extra defectives, 3s items outside the triples."""
    base = 5*(m//3) + 2*(m % 3)
    if s == 0:
        return base
    width = max(1, (2*m + 4*s - 1)//(4*s))
    levels = (width-1).bit_length()
    return base + 10*s + 8*s*levels


def solve(ask, m, s):
    """Identify the whole assignment via OR answers after m disjoint hits."""
    rows = [tuple(range(3*i, 3*i+3)) for i in range(m)]
    batches = []
    unguessed = []
    for start in range(0, m, 3):
        group = rows[start:start+3]
        guesses = one_hot_guess(ask, group)
        rest = [x for row, a in zip(group, guesses) for x in row if x != a]
        batches.append((guesses, rest))
        unguessed.extend(rest)

    found = set()

    def split(items):
        if not ask(*items):
            return
        if len(items) == 1:
            found.add(items[0])
        else:
            mid = len(items)//2
            split(items[:mid])
            split(items[mid:])

    if s:
        # At most s corrupted batches contain at most 3s+s defectives.
        # At most 4s positive pools per level can therefore create children.
        width = max(1, (len(unguessed)+4*s-1)//(4*s))
        for i in range(0, len(unguessed), width):
            split(unguessed[i:i+width])

    for guesses, rest in batches:
        if found.isdisjoint(rest):
            found.update(guesses)
        else:
            found.update(x for x in guesses if ask(x))
    found.update(x for x in range(3*m, 3*(m+s)) if ask(x))
    return found


def play(m, s, defectives):
    tests = 0

    def ask(*items):
        nonlocal tests
        tests += 1
        if not items or min(items) < 0 or max(items) >= 3*(m+s):
            raise ValueError('Invalid pool')
        return not defectives.isdisjoint(items)

    return solve(ask, m, s), tests


class SpareTests(TestCase):
    def test_one_hot(self):
        depths = []
        for assignment in product(range(3), repeat=3):
            truth = {3*i+x for i, x in enumerate(assignment)}
            guess, depth = play(3, 0, truth)
            self.assertEqual(guess, truth)
            depths.append(depth)
        self.assertEqual(len(depths), 27)
        self.assertEqual(max(depths), 5)
        self.assertGreater(len(depths), 2**4)

    def test_spare_layers(self):
        for m, s in [(0, 2), (1, 1), (2, 2), (3, 1), (3, 2), (4, 1),
                     (5, 0), (6, 1), (7, 1)]:
            count = 0
            for choice in combinations(range(3*(m+s)), m+s):
                truth = set(choice)
                if len({x//3 for x in truth if x < 3*m}) != m:
                    continue
                guess, depth = play(m, s, truth)
                self.assertEqual(guess, truth)
                self.assertLessEqual(depth, residual_bound(m, s))
                count += 1
            self.assertGreater(count, 0)

    def test_large_prefix(self):
        # Sparse corruptions in distant batches and one free defective.
        m, s = 3000, 5
        truth = set(range(0, 3*m, 3)) | {1, 2, 1000, 8999, 9001}
        guess, depth = play(m, s, truth)
        self.assertEqual(guess, truth)
        self.assertLessEqual(depth, residual_bound(m, s))
        self.assertLess(m+residual_bound(m, s), 3*(m+s)-1)


if __name__ == '__main__':
    import unittest
    unittest.main()
