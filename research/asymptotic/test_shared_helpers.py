"""Exact local checks for SHARED_HELPERS."""
from fractions import Fraction as Q
from functools import cache
from unittest import TestCase

class SharedHelpers(TestCase):
    def test_allowances(self):
        s=Q('.49046')
        z=1-s
        R=z/s
        self.assertGreater(R**20*s,1)
        self.assertGreater(Q('.05')-Q('.0012')*10,Q('.025'))
        for p,cut in zip(map(Q,('.164','.169','.174','.176','.184')),
                         map(Q,('.0004','.003','.0037','.0067','.015'))):
            self.assertGreater(1-(1-p)**5-z,0)
            self.assertGreater((1-(1-p)**5-z)**2,cut)
        q=Q('.836')
        self.assertGreater(1/(1+q*q/(1+q))-z,Q('.123'))
        self.assertGreater(1-q*(1-1/(1+q*q))-z,Q('.123'))
        self.assertGreater(Q('.123')**2,Q('.015'))
        self.assertLess(Q('.739')**6,Q('.164'))
        rate=Q(100,103)-Q('.375')
        self.assertGreater(rate*Q('2.8')*(Q('.739')-z)**2,2*Q('.025'))

    def test_first_intersection(self):
        # Distinct earlier sets include a set of size k containing position 0.
        # Enumerate every choice on those k, a second set, and one fresh bit.
        count=0
        for k in range(1,4):
            for j in range(4):
                old=[(1<<k)-1]
                if j:old.append(((1<<j)-1)<<k)
                for p in (Q('.164'),Q('.1842')):
                    w=[p**g.bit_count()*(1-p)**(k+j+1-g.bit_count())
                       for g in range(1<<(k+j+1))]
                    for mask in range(1,1<<(k+j+1),2):
                        if k==3 and mask==1:continue
                        goodX=sum(w[g] for g in range(len(w)) if all(g&e for e in old))
                        goodXhit=sum(w[g] for g in range(len(w)) if g&mask and all(g&e for e in old))
                        h=(p+(1-p)*goodXhit)/(p+(1-p)*goodX)
                        self.assertGreater(h,Q('.50954')+Q('.123'))
                        count+=1
        print('first helper intersections',count)

    def test_sixfold_use(self):
        # Six positive helpers with arbitrary repetitions on three other bits.
        # Allow the extra outside requirement to boost X at each step.
        # Enumerate distinct current families by bitset, ignoring duplicate hits.
        @cache
        def H(m):
            return sum(23**g.bit_count()*102**(3-g.bit_count()) for g in range(8)
                       if all(g&e for e in range(1,8) if m>>(e-1)&1))
        p=Q(23,125)
        count=0
        for m in range(128):
            for i in range(7):
                new=m|(1<<i)
                def ratio(t):
                    return (t*125**3+(1-t)*H(new))/(t*125**3+(1-t)*H(m))
                for t in (p,Q(1,3),Q(3,4),Q(1)):
                    self.assertGreaterEqual(ratio(t),ratio(p))
                    count+=1
        print('helper mass ratio checks',count)

