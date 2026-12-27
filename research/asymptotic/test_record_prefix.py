"""Direct minimax and arithmetic tests for RECORD_PREFIX.md."""
from functools import lru_cache
from unittest import TestCase


@lru_cache(maxsize=50000)
def fits(family, cap):
    if len(family) <= 1:
        return True
    if len(family) > 1<<cap:
        return False
    live = 0
    for a in family:
        live |= a
    if live.bit_count()-1 <= cap:
        return True
    pool = live
    while pool:
        yes = tuple(a for a in family if a & pool)
        if 0 < len(yes) < len(family) and max(len(yes),len(family)-len(yes)) <= 1<<(cap-1):
            no = tuple(a for a in family if not a & pool)
            if fits(yes,cap-1) and fits(no,cap-1):
                return True
        pool = (pool-1)&live
    return False


def depth(family):
    return next(t for t in range(8) if fits(family,t))


def layer(n,d):
    return tuple(a for a in range(1<<n) if a.bit_count()==d)


def partitions(n, cap):
    yield ()
    for k in range(2,min(n,cap)+1):
        for rest in partitions(n-k,k):
            yield (k,)+rest


class Record(TestCase):
    def test_contraction(self):
        checked = 0
        for n in range(2,8):
            for d in range(1,n):
                for sizes in partitions(n,n):
                    p = sum(k-1 for k in sizes)
                    if not p or p>d:
                        continue
                    blocks = [((1<<k)-1)<<sum(sizes[:i]) for i,k in enumerate(sizes)]
                    family = tuple(a for a in layer(n,d)
                                   if all((b&~a).bit_count()<=1 for b in blocks))
                    self.assertGreaterEqual(depth(family),p+depth(layer(n-p,d-p)))
                    checked += 1
        print('clique families',checked)

    def test_cost(self):
        count = 0
        for n in range(2,32):
            for d in range(1,n):
                if n>3*d:
                    continue
                for g in range(n-d):
                    for x in range(d):
                        for p in range(d-x):
                            k = d-x-p
                            l = n-g-x-p
                            N = min(l,3*k)
                            self.assertTrue(k<N<=3*k)
                            self.assertEqual(n-N-p, max(g+x,3*x+2*p-(3*d-n)))
                            count += 1
        print('cost identities',count)

    def test_overlap(self):
        from itertools import combinations_with_replacement
        pools = [a for a in range(16) if a.bit_count()>=2]
        def orders(family):
            choices = [1<<i for i in range(4)
                       if sum(bool(a & (1<<i)) for a in family)>=2]
            if not choices:
                yield 0,len(family),0
            for bit in choices:
                left = tuple(a for a in family if not a&bit)
                for x,p,e in orders(left):
                    yield x+1,p,e+len(family)-len(left)-2
        for i in range(1,6):
            for family in combinations_with_replacement(pools,i):
                for x,p,e in orders(family):
                    self.assertEqual(i,2*x+p+e)
                    self.assertGreaterEqual(e,0)
                    for j,G,h in ((0,0,0),(2,3,1),(3,7,0),(i-x,2*(i-x),0)):
                        z,w = i-j-x,2*j-G
                        C = max(G+x,3*x+2*p-h)-i-j
                        self.assertEqual(C,max(-z-w,z-2*e-h))
                        if z==0 and w>=0:
                            self.assertLessEqual(C,0)

    def test_alternation(self):
        for d in range(10,501):
            n = 3*d
            r = d//2
            b = r-1
            # Pairs and triples always take fresh physical labels.
            self.assertLessEqual(2*r+3*b,n)
            self.assertGreaterEqual(n-2*r-2*b,d-1)
            t = g = m = area = peak = 0
            for i in range(r):
                if i<2:
                    fallback = 2*(d-1)+(2*d-2*i)//2-2
                else:
                    fallback = n-g-2
                self.assertLessEqual(t+2+fallback,n-2)
                t += 1
                g += 2
                peak = max(peak,g-t,2*m-t)
                area += m
                for _ in range(int(i>=2)+int(i==r-1)):
                    t += 1
                    m += 1
                    peak = max(peak,g-t,2*m-t)
                    area += m
            self.assertEqual(peak,3)
            self.assertEqual(m,b)
            self.assertEqual(t+n-g-1,n-2)
            self.assertGreaterEqual(area,b*(b+1)//2)
            # After shrinking every hit to a private pair, the
            # comparison cost at the final triple is exactly one.
            self.assertEqual(max(g,2*m)-t,1)
