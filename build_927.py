"""Build an explicit physical OR decision tree. Run from the repository root."""
from array import array
from collections import Counter
from functools import cache
from itertools import combinations
from pathlib import Path
import sys

ALL = (1 << 26) - 1


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


@cache
def load(name):
    it = iter(map(int, Path(name+'.txt').read_text().split()))

    def parse():
        q = next(it)
        return (q, parse(), parse()) if q else None

    root = parse()
    if next(it, None) is not None:
        raise ValueError(name)
    return root


def rename(t, mapping):
    """Map local bits to physical bits, with 0 for a known good slot."""
    if t is None:
        return None
    q, m, h = t
    mask = 0
    for b in bits(q):
        mask |= mapping.get(b, b)
    left = rename(m, mapping)
    return (mask, left, left if m is h else rename(h, mapping))


def resolve(first, partner, tree):
    return (first, rename(tree, {partner: 0}), tree)


def individual(mask):
    t = None
    for b in reversed(list(bits(mask))[:-1]):
        t = (b, t, t)
    return t


def one(mask):
    # Exactly one defective in this mask.
    if mask.bit_count() <= 1:
        return None
    q = sum(list(bits(mask))[:mask.bit_count()//2])
    return (q, one(mask ^ q), one(q))


def triple(k, live):
    """Positive 7 and odd offset n-3k at least -1."""
    outside = live ^ 7
    n = live.bit_count()
    if k == 2:
        if n == 7:
            x = outside & -outside
            # On a hit of 1+x followed by a hit of 6, one in each pair.
            pairs = (1, one(6), one(6))
            return (1 | x, resolve(2, 4, one(outside ^ x | 4)),
                    (6, one(outside), pairs))
        return (1, resolve(2, 4, one(outside | 4)), one(live ^ 1))
    a, b = list(bits(outside))[:2]
    smaller = live ^ a ^ b
    miss = individual(smaller) if n == 3*k-1 else triple(k, smaller)
    return (a | b, miss, resolve(a, b, triple(k-1, live ^ a)))


def five():
    f = 2097152
    seven = load('pair_10260')
    six = load('pair_3213')
    miss = (32 | f, resolve(64, 128, seven),
            (192, rename(seven, {128: f}),
             resolve(32, f, resolve(64, 128, six))))
    hit = (33, resolve(64, 128, load('ac_11664')), load('ac_25488'))
    # Local six-hit labels back to the five physical triples.
    perm = dict(zip(bits(131071), [2, 4, 1, 32768, 65536, *bits(32760)]))
    return (98305, resolve(2, 4, load('u_30888')),
            rename((1966080, miss, hit), perm))


def four():
    small = load('u_17524')
    # Miss of 163840 forces bit 1. Match linked triples, then free slots.
    source = ALL ^ 28672 ^ 163840 ^ 1
    reduced = ALL ^ 28672 ^ 65544 ^ 16
    perm = {1: 8, 2: 16, 4: 32, 32768: 65536}
    for b in bits(448 | 3584):
        perm[b] = b
    perm.update(zip(bits(reduced ^ sum(perm)), bits(source ^ sum(perm.values()))))
    end = (18, load('u_10248'), load('u_11844'))
    double = (163840, rename(small, perm), end)
    target = (65544, resolve(16, 32, small), double)
    return (32769, resolve(2, 4, load('u_29142')), target)


def core():
    blocks = [448, 3584, 28672]
    three = (98304, individual(ALL ^ 3584 ^ 28672 ^ 98304),
             resolve(32768, 65536, load('u_21096')))
    t4 = four()

    def schedule(prefix):
        if prefix == 'MM':
            return individual(ALL ^ 448 ^ 3584)
        if len(prefix) < 3:
            return (blocks[len(prefix)], schedule(prefix+'M'), schedule(prefix+'H'))
        if prefix == 'HHH':
            return five()
        if prefix.count('H') == 2:
            i, j, t = prefix.index('M'), 2, t4
        else:
            i, j, t = prefix.index('H'), 0, three
        a, b = blocks[i], blocks[j]
        return rename(t, dict(zip(bits(a), bits(b))) | dict(zip(bits(b), bits(a))))

    return schedule('')


def strategy():
    high = 1 << 26
    t = (7, individual(ALL ^ 7), (56, triple(8, ALL ^ 56), core()))
    return (1 | high, individual(ALL ^ 1), resolve(high, 1, t))


def build():
    out = array('I')
    hist = Counter()

    def emit(t, xs, depth):
        if len(xs) == 1:
            hist[depth] += 1
            out.append(0)
            return
        if not xs or t is None:
            raise ValueError(('unresolved', depth, xs[:2]))
        q, m, h = t
        neg, pos = [], []
        for x in xs:
            (pos if x & q else neg).append(x)
        if not neg or not pos:
            emit(h if pos else m, xs, depth)
            return
        if depth >= 25 or not 0 < q < 1 << 27:
            raise ValueError(('invalid split', q, depth, xs[:2]))
        out.append(q)
        emit(m, neg, depth+1)
        emit(h, pos, depth+1)

    xs = [sum(g) for g in combinations(bits((1 << 27)-1), 9)]
    emit(strategy(), xs, 0)
    print(sorted(hist.items()), len(out))
    if out.itemsize != 4:
        raise ValueError('requires 32-bit unsigned int')
    if sys.byteorder != 'little':
        out.byteswap()
    return out


if __name__ == '__main__':
    result = build()
    with open(sys.argv[1], 'xb') as stream:
        result.tofile(stream)
