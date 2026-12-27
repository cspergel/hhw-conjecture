"""Rational cograph mass bounds for SIDE_CLEARANCE.md."""
from fractions import Fraction as Q
from functools import lru_cache
from unittest import TestCase


@lru_cache(None)
def profiles(n):
    # (edge count, counts of independent sets by size, connected)
    if n == 1:
        return {(0, (1, 1), True)}
    out = set()
    for a in range(1, n//2+1):
        b = n-a
        for e, f, _ in profiles(a):
            for m, g, _ in profiles(b):
                union = [0]*(n+1)
                join = [0]*(n+1)
                join[0] = 1
                for i, u in enumerate(f):
                    for j, w in enumerate(g):
                        union[i+j] += u*w
                        if (i == 0) != (j == 0):
                            join[i+j] += u*w
                out.add((e+m, tuple(union), False))
                out.add((e+m+a*b, tuple(join), True))
    return out


def log_lower(x):
    assert 0 < x <= 1
    t = (x-1)/(x+1)
    return 2*t+2*t**3/(3*(1-t*t))


class SideClearance(TestCase):
    def test_cells(self):
        margins = []
        for i in range(16):
            p = Q(169+i, 1000)
            q = 1-p
            y = Q('.532') if i == 15 else Q('.511')+i*Q('.0008')
            z = Q('.50954')
            v = y/(1+(y-z)/(2*y))
            D = Q('2.88')*(Q(100,103)-Q('.003')-(Q('.354') if i == 15 else 0))
            Dc = D*2*y*(y-z)
            w = Q('.57') if i < 15 else Q('.62')
            for n in range(2, 7):
                for e, counts, connected in profiles(n):
                    if connected:
                        mass = sum(t*p**(n-j)*q**j for j,t in enumerate(counts))
                        self.assertGreaterEqual(mass, w*v**e, (i,n,e,counts))
            self.assertGreater(p/v**4, 1)
            self.assertGreater(p*w**2/v**4, w)
            self.assertGreater(w, v*v)
            R = (1-q*q)/v * (p+q*p*p)/v**2
            surplus = Q('.025') + Dc*log_lower(w)
            deletion = Q('.038') + Dc*log_lower(R)
            self.assertGreater(surplus, 0)
            self.assertGreater(deletion, 0)
            margins.append((surplus, deletion))
        print('connected profiles through six',
              [sum(c for _,_,c in profiles(n)) for n in range(2,7)])
        print('minimum nonfork and deletion margins in millionths',
              [int(min(t)*10**6) for t in zip(*margins)])

    def test_profiles_direct(self):
        # Compare with labeled graphs, independent of the join recurrence.
        from itertools import combinations
        for n in range(2, 6):
            pairs = [(1<<i)|(1<<j) for i in range(n) for j in range(i)]
            seen = set()
            for mask in range(1<<len(pairs)):
                edges = [e for i,e in enumerate(pairs) if mask>>i&1]
                for vertices in combinations(range(n),4):
                    subset = sum(1<<i for i in vertices)
                    deg = [sum(bool(e>>i&1) for e in edges if not e&~subset)
                           for i in vertices]
                    if sorted(deg) == [1,1,2,2]:
                        break
                else:
                    counts = [0]*(n+1)
                    for x in range(1<<n):
                        if all(e&~x for e in edges):
                            counts[x.bit_count()] += 1
                    conn = all(any(e&x and e&~x for e in edges)
                               for x in range(1,1<<(n-1)))
                    seen.add((len(edges), tuple(counts), conn))
            self.assertEqual(seen, profiles(n))

    def test_attachment_count(self):
        # All five-vertex graphs and vertex deletions. No cograph
        # hypothesis is needed for this part.
        pairs = [(1<<i)|(1<<j) for i in range(5) for j in range(i)]
        for mask in range(1<<len(pairs)):
            edges = [e for i,e in enumerate(pairs) if mask>>i&1]
            for removed in range(32):
                lost = [e for e in edges if e&removed]
                kept = [e for e in edges if not e&removed]
                touched = 0
                for fork in range(32):
                    if fork.bit_count()!=3 or fork&removed:
                        continue
                    incident = [e for e in kept if e&fork]
                    if len(incident)==2 and incident[0]|incident[1]==fork:
                        touched += any(e&fork for e in lost)
                self.assertLessEqual(touched, len(lost))
