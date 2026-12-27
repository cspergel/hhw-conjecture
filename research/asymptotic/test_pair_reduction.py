"""Independent small-state checks of PAIR_REDUCTION.md. Units are 1/1000."""
from fractions import Fraction as F
from itertools import combinations, product
from unittest import TestCase

B = F(30575, 100), F(30576, 100)


def prices(state):
    return sum(1041 if white else 1000 for c, white in state), sum(
        0 if white else 1000 for c, white in state)


def normalize(state):
    return [(c, w or (len(c) == 3 and all(
        i == j or not c & d for j, (d, _) in enumerate(state))))
        for i, (c, w) in enumerate(state)]


def cost(state, output, goods=0, fixed=0, booked=0):
    h, l = prices(state)
    H, L = prices(normalize(output))
    return (L-l+1000*(goods+fixed-1),
            max(H-h+goods*b+fixed*(3000-2*b)+booked*(2000-2*b)-1000
                for b in B))


def covers(lines):
    left, right = F(0), F(1)
    for a, b in lines:
        if max(a, b) <= 0:
            return True
        if a <= 0:
            left = max(left, F(-a, b-a))
        if b <= 0:
            right = min(right, F(a, a-b))
    return left >= right


def check_query(state, pool):
    if any(c <= pool for c, _ in state):
        return 0
    incidence = {x: [c for c, _ in state if x in c] for x in pool}
    def hit(x, goods=0):
        return cost(state, [(c,w) for c,w in state if x not in c], goods, 1)
    def miss():
        return cost(state, [(c-pool,w) for c,w in state], len(pool))
    def book():
        return cost(state, [(c,w) for c,w in state if not c & pool], booked=1)
    shared = [x for x in pool if len(incidence[x]) == 2]
    touched = [x for x in pool if incidence[x]]
    lines = []
    if shared:
        lines.append(hit(shared[0]))
    elif len(pool) >= 4:
        lines.append(cost(state, state+[(frozenset(sorted(pool)[:4]), False)]))
    elif len(pool) == 3:
        lines.append(cost(state, state+[(pool, not touched)]))
        if not touched:
            lines.append(miss())
    elif not touched:
        lines.append(miss())
        if len(pool) == 2:
            # At the actual B these are opposite lines. Independent upper
            # rounding of the two would introduce a spurious gap.
            assert book()[0] == -1000 and lines[0][0] == 1000
            assert book()[1] == 1000-2*B[0] and lines[0][1] == 2*B[1]-1000
            return 0
    elif len(pool) == 1:
        c = incidence[touched[0]][0]
        if len(c) == 4:
            lines.append(miss())
        else:
            neighbors = [y for y in c-pool if sum(y in d for d,_ in state)==2]
            if neighbors:
                lines.append(hit(neighbors[0], 1))
            else:
                lines.append(cost(state, [(d,w) for d,w in state if d!=c], 1, 0, 1))
    elif any(pool <= c for c,_ in state):
        lines.append(book())
    else:
        triples = [x for x in touched if len(incidence[x][0])==3]
        lines.extend(hit(x) for x in touched)
        if not triples:
            lines.append(miss())
            if not covers(lines):
                # Exact complementary slopes when no triple changes color.
                assert lines[-1] == (1000,2*B[1]-1000)
                assert (-1000,1000-2*B[0]) in lines
                return 0
        elif not covers(lines):
            a,b = hit(triples[0])
            assert a <= 0 and b <= 471, (state, pool, a, b)
            return 1
    assert covers(lines), (state, pool, lines)
    return 0


class PairReduction(TestCase):
    def test_two_copy_minimum(self):
        # Exhaust all minimal witness covers. Any larger witness can be
        # shrunk to size three without losing any containment.
        qs = [frozenset(range(i,i+4)) for i in (0,6)]
        ts = [frozenset((i,i+4,i+5)) for i in (0,6)]
        query = frozenset((4,10))
        for positive in (False,True):
            needs = qs + (ts+[query] if positive else [t-query for t in ts])
            for b in B:
                costs = {1:3000-2*b, 2:2000-2*b, 3:1000}
                best = {0:0}
                # Relax disjointness and color restrictions for a lower bound.
                for c in needs:
                    for j in costs:
                        for w in combinations(c,j):
                            mask = sum(1<<i for i,d in enumerate(needs) if set(w)<=d)
                            for old,v in list(best.items()):
                                best[old|mask] = min(best.get(old|mask,100000),v+costs[j])
                excess = best[(1<<len(needs))-1]+(0 if positive else 2*b)-5000
                self.assertEqual(excess,1000-2*b)

    def test_repeated_pairs(self):
        for m in (1,2,4):
            n = 30000*m*m
            rounds = n//100
            active = {1:9,5:11}
            fixed = {0}
            clauses = [set(range(1,5)),set(range(5,9))]
            clauses.extend({a,x,x+1} for a,x in active.items())
            for i in range(1,rounds+1):
                self.assertEqual(len(fixed),i)
                if 2*i >= rounds:
                    self.assertGreater((2*(1000-B[1])*i)**2,10**6*n)
                clauses.append(set(active.values()))
                a = 1 if i%2 else 5
                fixed.add(active[a])
                if i < rounds:
                    x = 11+2*i
                    active[a] = x
                    clauses.append({a,x,x+1})
            defectives = fixed | {1,5}
            defectives.update(range(n-(n//3-len(defectives)),n))
            self.assertEqual(len(defectives),n//3)
            self.assertTrue(all(c & defectives for c in clauses))
            self.assertGreater(n//3-len(fixed)-F(191,1000)*n-12,1000)

    def test_stars(self):
        p = F(190983, 1000000)
        q = 1-p
        self.assertGreater(1-q**4, F(1,2))
        for k in (3,4):
            for j in range(1,k+1):
                mass = (1-q**3)**j - q**k*(1-q**2)**j
                self.assertGreater(mass * 2**(j+1), 1)

    def test_extremes(self):
        for b in B:
            self.assertLess(1041*2, 3*(1000-b))
            self.assertLess(2000-2*b-2000+6*41, 0)
            self.assertLess(2000-b-2000+4*41, 0)
            self.assertLess(2000-2*b-1000+2*41, 471)
            delta = 1000-2*b
            for j in range(4):
                self.assertLessEqual(delta+j*41-(1+j)*delta, 0)
            self.assertGreater((3000-2*b)-1041-1000, 0)

    def test_labeled(self):
        # Every pair of 3/4-clauses up to relabeling, including duplicates.
        shapes = []
        for a,b in product((3,4), repeat=2):
            for shared in range(min(a,b)+1):
                shapes.append([range(a),range(a-shared,a-shared+b)])
        # Saturate both sides of a shared bit, plus paths and a cycle.
        shapes.extend([
            [(0,1,2,3),(0,4,5,6)]+[(i,2*i+5,2*i+6) for i in range(1,7)],
            [(0,1,2),(2,3,4),(4,5,0)],
            [(0,1,2),(2,3,4,5),(0,6,7),(4,8,9),(5,10,11),(3,12,13)],
        ])
        total = unpaid = 0
        for shape in shapes:
            edges = list(map(frozenset, shape))
            active = set().union(*edges)
            # One representative per incidence pattern, retaining multiplicity.
            free = set(range(max(active)+1,max(active)+5))
            pools = set()
            for size in range(1,5):
                seen = set()
                for pool in combinations(sorted(active|free),size):
                    key = tuple(sorted(tuple(i for i,c in enumerate(edges) if x in c)
                                       for x in pool))
                    if key not in seen:
                        pools.add(frozenset(pool))
                        seen.add(key)
            for marks in product(*[(False,True) if len(c)==3 else (False,) for c in edges]):
                if any(c & d for c,d in combinations([c for c,w in zip(edges,marks) if w],2)):
                    continue
                state = normalize(list(zip(edges,marks)))
                for pool in pools:
                    unpaid += check_query(state,pool)
                    total += 1
        self.assertGreater(total, 10000)
        self.assertGreater(unpaid, 0)
        print("pair reduction cases", total, "fallbacks", unpaid)

    def test_renewal_and_old_boundary(self):
        c = frozenset(range(4))
        for n in (1,2):
            query = frozenset([0,4][:n])
            self.assertEqual(check_query([(c,False)],query),0)
        # E(1,1) becomes P3, not a network retaining the ordinary slope.
        self.assertFalse(covers([(-1000,210),(1770,3*B[0]+3389-3324-1000)]))
        self.assertGreater(3*B[0]+2*(3389-3324)-1000,0)
        # Cycle after suppressing both vertices in a two-triple ring.
        self.assertTrue(covers([(-1000,210),(1800,3*B[1]+2140-2648-1000)]))
