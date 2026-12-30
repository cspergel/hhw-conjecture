"""Exact comparisons and adaptive examples for PAD_RETURN.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_fourth_pair import PROBES, Z, families, ray, residual, segment, I, W, mu, slope

PRICE = F(49,25)


def gap(j, S, partner, price=PRICE):
    q = F(46 if j == 2 else 11, 100)
    a = [0]*6
    for pads in S:
        h = pads.bit_count()
        for k, c in enumerate(residual(j, pads)):
            a[h+k] -= c
        hit = bool(pads & partner)
        for w in range(1,8):
            v = w | (pads << 3)
            if not all(v & pair for pair in PROBES[:j]):
                continue
            if not hit:
                factor = q
            elif w & partner:
                continue
            else:
                factor = (1-q)*price
            a[h+w.bit_count()-1] += (2360 if j == 2 else 2752)*factor
    return a


def cut(rounds, fixed):
    # x,b,c,y,t,u are bits 0..5. Test b OR fresh v on each round.
    # After the first miss ask c and stop. No padding at an early stop.
    paths = set()
    for v in range(1 << (6+rounds)):
        if not (v & 8 and v & 7 and all(v & e for e in PROBES)):
            continue
        if fixed and v & 1:
            continue
        for j in range(rounds):
            if not v & (2 | (64 << j)):
                paths.add('H'*j + 'M' + ('H' if v & 4 else 'M'))
                break
        else:
            paths.add('H'*rounds)
    return paths


def kraft(paths):
    return sum(F(1, 2**len(path)) for path in paths)


class PadReturn(TestCase):
    def test_support(self):
        count = 0
        for j in (2,3):
            for partner in (1,2,4)[:j]:
                for S in families(j):
                    a = gap(j, S, partner)
                    self.assertGreaterEqual(min(segment(a, Z, F(1,3))), 0)
                    count += 1
                self.assertTrue(any(ray(gap(j, S, partner, price=1), Z)[0] < 0
                                    for S in families(j)))
        self.assertEqual(count, 67)

    def test_high_range(self):
        self.assertGreater(slope(F(1,3)), mu.b-1)
        z = I(F(1,3))
        m = 1+z
        gain = (4*m*(m*m+m+1)/(4+3*z)).log()-W-(mu-1)*z.log()
        self.assertGreater(gain.a, F('.001'))

    def test_adaptive_cut(self):
        for n in range(1,8):
            self.assertEqual(kraft(cut(n, False)), 1)
            paths = cut(n, True)
            self.assertEqual(paths, {'H'*j+'MH' for j in range(n)} | {'H'*n})
            self.assertEqual(kraft(paths), (1+F(1, 2**n))/2)
            self.assertEqual(kraft(paths)*PRICE <= 1, n >= 6)

    def test_error_budget(self):
        # 2^(400 h(1/400)) = 400^400 / 399^399.
        self.assertLess(F(400**400, 399**399), (2/PRICE)**400)
        # Binary rank example and the adjacent failing bound.
        self.assertLess(PRICE**35, 2**34)
        self.assertGreater(PRICE**34, 2**33)
