"""Independent finite checks of ADAPTIVE_BLOCKS."""
from functools import lru_cache
from fractions import Fraction as Q
from unittest import TestCase

def minimax(B,num,den):
    # Weights multiplied by den. All assignments on B labels, even unseen ones.
    @lru_cache(None)
    def value(states,touched):
        bits={x&touched for x in states}
        if touched and len(bits)==1:
            m=touched.bit_count()
            d=next(iter(bits)).bit_count()
            return -den*m-num*(3*d-m)
        best=None
        for pool in range(1,1<<B):
            yes=tuple(x for x in states if x&pool)
            no=tuple(x for x in states if not x&pool)
            if not yes or not no:continue
            score=den+max(value(yes,touched|pool),value(no,touched|pool))
            if best is None or score<best:best=score
        assert best is not None
        return best
    return value(tuple(range(1<<B)),0)

class Blocks(TestCase):
    def test_slopes(self):
        count=0
        for B in range(1,5):
            for num in (-1000,0,1,100,499,500,501,600,650,696,697,700,900,1000,2000):
                score=minimax(B,num,1000)
                self.assertGreaterEqual(score*1000*B,num)
                count+=1
        print('variable-length minimax checks',count)

    def test_kraft(self):
        x=Q(81056,100000)
        y=Q(19025,100000)
        self.assertTrue(x**1000*2**303<1)
        self.assertTrue(y**1000*2**2394<1)
        self.assertTrue((x+y)**10000>2**7)
        self.assertTrue(Q('.191')**1000*2**2394>1)
        self.assertGreater(1-3*Q('.191'),Q('.4'))

    def test_local(self):
        for b in (Q('.303'),Q('.5')):
            a=3-2*b;r=Q('.5')-b
            self.assertEqual(2-a+2*r,0)
            self.assertGreaterEqual(3-a-3*r,Q('.015'))
            self.assertEqual(1-2*b-2*r,0)
            self.assertGreaterEqual(1-b-2*r,Q('.303'))
            self.assertGreaterEqual(3-a-b-r,Q('.106'))
        for B in (1,2,10,100,10000):
            eta=Q(1,1000*B)
            lam=eta/(36*B*B)
            self.assertLess(lam*3*B,1)
            self.assertLess(-lam*eta/2+9*lam*lam*B*B,0)

    def test_moments(self):
        for n in range(1,60):
            for d in range(n+1):
                for v in (-7,-1,0,3,8):
                    X=3*d-n
                    if v<0 and d!=n:continue
                    self.assertLessEqual(max(v+X,0)**2-max(v,0)**2,4*n*n+2*max(v,0)*X)

    def test_ambiguity(self):
        # Reachable exact-count families, remembering every previously queried bit.
        checks=0
        for n,d in [(3,1),(4,2),(5,2),(6,2)]:
            full=(1<<n)-1
            start=tuple(x for x in range(full+1) if x.bit_count()==d)
            todo=[(start,0)]
            seen=set()
            while todo:
                family,used=todo.pop()
                if (family,used) in seen:continue
                seen.add((family,used))
                possible=0
                for x in family:possible|=x
                for query in range(1,full+1):
                    if query&~possible:continue
                    hits=tuple(x for x in family if x&query)
                    misses=tuple(x for x in family if not x&query)
                    if not hits or not misses:continue
                    fresh=query&~used
                    if fresh.bit_count()>1:
                        ambiguous=0
                        for x in hits:ambiguous|=x^hits[0]
                        self.assertEqual(fresh&ambiguous,fresh)
                        checks+=1
                    for branch in (hits,misses):
                        if len(branch)>1:todo.append((branch,used|query))
        self.assertGreater(checks,0)
        print('fresh-label ambiguity checks',checks)

