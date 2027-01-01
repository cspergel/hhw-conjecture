"""Exact comparisons for INTERVAL_QUEUES.md."""
from fractions import Fraction as Q
from math import comb
from itertools import product
import unittest
from test_rational_pairs import Poly, power

one = Poly({0:1})
a, c, d = map(Q, ('.899','1.752','1.792'))


def pairs():
    x, w = Poly({3:1}), Poly({1:2})
    u = one+x
    yield 'open', Q('1.1124')*c*x*w+Q('.8876')*Q('1.0834')*one-u*w
    assert Q('1.1124')*a >= 1
    value = 2*(Q('.656')*d*x*w+Q('.344')*one)
    yield 'turn forced', value-a*w*w
    yield 'turn', value+Q('1.312')*a*w-c*w*w
    for f,e,p,g in [(0,0,'.6337','1.0821'), (0,1,'.6587','1'),
                    (1,1,'.7351','1'), (2,0,'.8083','1'), (3,0,'1','1')]:
        p,g = Q(p),Q(g)
        v = 2*g*(p*power(u,1+f+e)-(2*p-1)*one)
        t = power(w,1+f)*power(u,e)
        yield (f,e,1), v-a*t
        yield (f,e,0), v+2*g*p*power(u,f+e)-(c if f+e==0 else d)*t
    for f,p,g in [(0,Q('.673'),Q('1.0821')),(1,Q('.742'),Q(1))]:
        v = 2*g*(p*power(u,1+f)-(2*p-1)*one)
        for s,t in [(x,u),(one,2*one),(one,one)]:
            yield ('witness',f), t*v+2*g*p*s*power(u,f)-(a*t+(d-a)*s)*power(w,f+1)
    for k,f,p in [(2,0,'.788'),(2,1,'.9083'),(2,2,'1'),(3,0,'1')]:
        r, cost, p = Poly(), Q(0), Q(p)
        for i in range(k+1):
            r += comb(k,i)*power(u,k-i)
            cost += comb(k,i)*a**(k-i)*(d-a)**i
            yield (k,f,i), 2*(p*r*power(u,f)-(2*p-1)*one)-power(w,k+f)*cost

def shifted():
    # v=(10x)^(1/30)
    v = Poly({1:1})
    x = Poly({30:Q(1,10)})
    u = one+x
    w = Q('.928318')*power(v,10)
    assert Q('.928318')**3 > Q(4,5)
    # Divide by v^3. The upper bound on w helps certify the negative
    # bracket case. A nonnegative bracket passes automatically.
    yield 'M', (Q('1.1124')*c*x-u)*Q('.928318')*power(v,7)+Q('.8876')*one
    for cost,p,bounds in [(c,Q('.597'),[(Poly({0:0}),one),(one,one)]),
                          (d,Q('.627'),[(x,u),(one,2*one),(one,one)])]:
        for s,t in bounds:
            yield 'I low', 2*(p*(x*t+s)+(1-p)*t)*v*v-(a*t+(cost-a)*s)*w
    for f,p,cap in [(1,'.65',1),(2,'.85',3),(3,'.97',4),(4,'1',3)]:
        p = Q(p)
        for i in range(cap+1):
            yield ('wide',f,i), (2*(p*power(u,4)-(2*p-1)*one)
                                -power(w,f)*power(u,4-f)*power(v,i))
    for i in range(7):
        yield ('private',i), 2*((u*u-one)*u-x)-w*power(v,i)*(u*u-one)

    # y=(4x)^(1/30), v=(5/2)^(1/30)y
    y = Poly({1:1})
    x = Poly({30:Q(1,4)})
    u = one+x
    lo, hi = Q('1.259921'), Q('1.259922')
    assert lo**3 < 2 < hi**3
    w, W = lo*power(y,10), hi*power(y,10)
    T = power(y,39)
    B, P = u*u-one, power(u,3)-one
    l = Q('1.0310142')
    assert l**30 <= Q(5,2)
    yield 'J1', Q('1.05828')*P+Q('.1556')*T+Q('.78612')*l*y-W*u*u
    yield 'J2', Q('1.12')*P+Q('.2994')*T+Q('.5806')*l**3*power(y,3)-W*W*u
    yield 'F low', Q('1.54')*(P*u-B)+Q('.92')*x*w*l*y-T*W
    for r in [0,1]:
        yield 'I high', (2*(Q('.56')*(x+r*one)+Q('.44')*one)*power(y,5)
                         -(a+(d-a)*r)*W)
    yield 'pair triple forced', 2*(P*u-B)-a*W*T
    yield 'pair triple', 2*(P+P*u-B)-d*W*T
    yield 'E forced', 2*P-T*power(y,8)
    yield 'E', 2*(P*u-B)-T*u*power(y,8)
    for i in range(5):
        for j in range(2):
            upper = Q('1.031015')
            assert upper**30 > Q(5,2)
            Z = T*upper**i*power(y,i+j)
            yield 'double', 2*B*u-Z
            yield 'collision', 2*(P*P-B*B)-Z*T
            yield 'two fresh', 2*(P*u*u-B)-Z*W*W
            yield 'one fresh', 2*(P*u*u-B)-Z*W*u
            yield 'two old', 2*(P*u*u-B)-Z*u*u

def excess(xs, penalty):
    # Max sum over disjoint intervals minus penalty per interval.
    best, ending = 0, -penalty
    for x in xs:
        ending = max(ending, best-penalty)+x
        best = max(best, ending)
    return best


def step(balance, cap, event):
    if balance+event > cap:
        return balance, event
    return max(0,balance+event), 0


class IntervalChecks(unittest.TestCase):
    def test_polynomials(self):
        for gen in (pairs, shifted):
            for tag, poly in gen():
                with self.subTest(tag=tag):
                    self.assertTrue(poly.certified())

    def test_constants(self):
        for g,b in [('1.0834',116),('1.0821',114),('1.006',9),
                    ('1.0238',34),('1.065',91)]:
            self.assertLess(Q(g)**1000, 2**b)
        self.assertGreaterEqual(a/d, Q(1,2))
        for i in range(4):
            for j in range(2):
                self.assertLessEqual(10**i*4**j,2**12)
        self.assertLess(40**10,2**54)
        self.assertLess(Q(26,10)*Q(2,9)+Q(54,300),Q('.76'))

    def test_blocks(self):
        # All free words on the five positions in section 6.
        for a0,b0,c0,d0,e0 in product((0,1),repeat=5):
            first = a0 or b0 or c0
            second = a0 or d0
            self.assertEqual(bool(first and second and not (d0 or e0)),
                             bool(a0 and not d0 and not e0))
            self.assertEqual(bool(first and not second),
                             bool(not a0 and not d0 and (b0 or c0)))
            self.assertEqual(bool(first and second and not (b0 or e0)),
                             bool(not b0 and not e0 and (a0 or c0) and second))

    def test_queue(self):
        # Small exhaustive integer model including oversize-at-current-load drops.
        for xs in product((-3,-1,1,2,3),repeat=6):
            for start in (0,2,5):
                b, rejected = start, 0
                for x in xs:
                    b, lost = step(b,5,x)
                    rejected += lost
                self.assertLessEqual(rejected,start+excess(xs,3))
                self.assertGreaterEqual(rejected,excess(xs,5))

    def test_cascade(self):
        # (low,high), with low forwarding sizes 2 for I and 1 for F.
        for xs in product(((0,5),(0,9),(3,0),(1,0),(-4,-1),(0,-9)),repeat=6):
            l = h = loss = 0
            for x,y in xs:
                h, spill = step(h,10,y)
                l, drop = step(l,10,x+{0:0,5:2,9:1}[spill])
                loss += drop
            low, high = zip(*xs)
            self.assertLessEqual(5*loss,5*excess(low,8)+2*excess(high,2))


if __name__ == '__main__':
    unittest.main()
