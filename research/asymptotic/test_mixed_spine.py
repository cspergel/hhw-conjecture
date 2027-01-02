"""Exact checks for MIXED_SPINE.md."""

import json
from pathlib import Path
import unittest
from fractions import Fraction as Q
from test_path_chains import one, x, w, u, L, R, power

D = Q("1.017")
H = Q("1.52")


def certificate(word, row, n):
    seq = list(map(int, word))
    V = x * (one + u) if n == 2 else x * (x * (one + u) + u)
    Z = x if n == 2 else x * u
    s = sum(seq)
    target = 100000 * V * power(w, s)
    price = 0 * one
    t = 0
    prev = 1
    for i, g in enumerate(seq, 1):
        price += row[i] * L**i * R ** (1 + (prev == 1) - t) * Z * power(w, s - t - g)
        V, Z = power(u, g) * V - Z, power(u, g - 1) * V - Z
        prev = g
        t += g
    price += row[-1] * L ** len(seq) * R ** (-s) * V
    return price - target


C = Q(".9999")
E = Q("1.011994")


class MixedSpine(unittest.TestCase):
    def test_tail(self):
        self.assertLessEqual((1 + E) / L, C)
        self.assertLess(D, R)
        self.assertLess(E, R)
        for f, (a, b) in enumerate([(52320, 54600), (41490, 70660), (18449, 87741)], 1):
            a, b = Q(a, 100000), Q(b, 100000)
            self.assertLessEqual(a + H * b * (E if f == 1 else 1), C * H)
            self.assertTrue(
                (
                    L * (a * one + b / R**f * (power(u, f + 1) - one)) - u * power(w, f)
                ).certified()
            )
            self.assertTrue((L * b * power(u, f) - R**f * power(w, f)).certified())

    def test_cover(self):
        table = json.loads(
            Path(__file__).with_name("mixed_spine.json").read_text(encoding="ascii")
        )
        pending = ["2", "3"]
        checked = set()
        cuts = [0] * 11
        while pending:
            word = pending.pop()
            k = len(word)
            if word not in ("2", "22", "222"):
                row = table[word]
                checked.add(word)
                self.assertEqual(len(row), k + 2)
                self.assertTrue(all(type(z) is int and z >= 0 for z in row))
                self.assertIn(row[0], (0, 1))
                cost = (
                    sum(v / C**i for i, v in enumerate(row[1:-1], 1))
                    + row[-1] * (H if row[0] else 1) / C**k
                )
                self.assertLessEqual(D * cost, 100000, word)
                for n in (2, 3):
                    self.assertTrue(certificate(word, row, n).certified(), (word, n))
                if row[0]:
                    cuts[k] += 1
                    continue
            self.assertLess(k, 10)
            pending.extend(word + digit for digit in "123")
        self.assertEqual(checked, set(table))
        self.assertEqual(cuts[1:], [0, 0, 4, 19, 25, 86, 111, 73, 22, 6])
