"""Finite restriction, counter, and score tests for the two latest drafts."""
from itertools import product
from unittest import TestCase
from test_network import Q,p,q,unit,logbounds
from test_shared_cuts import matchings,wire

delta=Q('.270715')

def all_hit(bits):
    return all(a or b for a,b in zip(bits,bits[1:]))

class Private(TestCase):
    def test_far_cut(self):
        checked=0
        for i,j in product(range(2,8),repeat=2):
            m=i+j+1
            self.assertGreaterEqual(m-2,3)
            for bits in product((0,1),repeat=m+1):
                after=bits[1] and all_hit(bits[2:])
                if not after:continue
                # Old arms before splicing and the missed triple's two survivors.
                self.assertTrue(all_hit(bits[:i+1]))
                self.assertTrue(all_hit(bits[i+1:]))
                self.assertTrue(bits[i] or bits[i+1])
                checked+=1
        print('far cuts, allowed lifted assignments',checked)

    def test_direct(self):
        # x was missed. a,b are the remaining positions and the pairs
        # (c,d), (e,f) replace the one or two directly adjacent triples.
        for n in (1,2):
            for a,b,c,d,e,f in product((0,1),repeat=6):
                if (a or b) and (c or d) and (n==1 or e or f):
                    self.assertTrue(a or c or d)
                    if n==2:self.assertTrue(b or e or f)
        # All local pairings of the four arms, with representative lengths.
        count=0
        for matching in matchings([0,1,2,3]):
            ext=[(i,i+4) for i in range(4) if all(i not in pair for pair in matching)]
            ranges=[range(3 if i//2==j//2 else 1,6) for i,j in matching]+[range(1,6)]*len(ext)
            for lengths in product(*ranges):
                cycles,short=wire(range(4),matching,lengths,ext,None)
                flags=len({i//2 for i,_ in ext})
                self.assertFalse(short)
                self.assertLessEqual(cycles+flags,2)
                self.assertLessEqual(137*cycles+34*flags,274)
                count+=1
        print('direct-neighbor wirings',count)

    def test_self(self):
        # Force vertex zero only after imposing the closing edge.
        for m in range(3,14):
            for bits in product((0,1),repeat=m+1):
                if bits[0] and all_hit(bits[1:]):
                    self.assertTrue(all_hit(bits))
                    self.assertTrue(bits[0] or bits[-1])
        a=Q(1,3)-delta
        self.assertGreater(a,0)
        self.assertLess(-Q('.694')+Q('.137')+Q('1.45')/3,-Q('.073'))
        self.assertLess(Q('.390')-Q('.305')-Q('1.45')*a,-Q('.005'))
        # Exact lattice over a full period.
        from math import gcd
        scale=3000000
        up,down=scale//3,int(scale*a)
        z=keep=fix=0
        for _ in range((up+down)//gcd(up,down)):
            if z<0:
                keep+=1;z+=up
            else:
                fix+=1;z-=down
            self.assertTrue(-down<=z<up)
        self.assertEqual(z,0)
        print('cycle counter period',keep+fix,'kept',keep,'cut',fix)

    def test_costs(self):
        gain=(1-Q('.083'))/3
        self.assertGreater(gain,Q('.305'))
        self.assertGreater(gain-Q('.0225'),Q('.282'))
        self.assertGreater(Q('.305')-Q('.274'),Q('.030'))
        for credits,removed in [(1,2),(2,1)]:
            self.assertEqual(credits-2-Q(2,3)+removed,Q(1,3))

    def test_rotation(self):
        for x,y,z,u,v in product((0,1),repeat=5):
            if (y or z) and (x or u or v):
                self.assertTrue(x or y or z)
                self.assertTrue(x or u or v)
        # gamma=(1-lambda)/3 follows from 8pq^2=1.
        lo=-logbounds(q)[1]
        hi=-logbounds(q-Q(1,unit))[0]
        self.assertTrue(Q('.305')<lo<=hi<Q('.306'))
        self.assertLess(Q('.260')+Q('.0225'),lo)
        self.assertLess(Q('.780'),3*lo)
        self.assertLess(Q('.261'),lo)
        for Z,R in product(range(64),repeat=2):
            self.assertLessEqual(1+Z+R,(1+Z)*(1+R))

    def test_double_preparation(self):
        configs=odd_cases=0
        for pairs in matchings([0,1,2,3]):
            ranges=[(3,5) if a//2==b//2 else range(1,7) for a,b in pairs]
            for lengths in product(*ranges):
                loose=[k for k in range(4) if all(k not in t for t in pairs)]
                # An external arm may be distinguished, at most one per triple.
                for flags in product((0,1),repeat=len(loose)):
                    if any(sum(t for x,t in zip(loose,flags) if x//2==i)>1 for i in (0,1)):continue
                    ext=[(k,k+4) for k in loose]
                    n,short=wire(range(4),pairs,lengths+(1,)*len(ext),ext,None)
                    self.assertFalse(short)
                    cross=[a//2!=b//2 for a,b in pairs]
                    joint=sum(cross)==2
                    self.assertEqual(n,sum(not x for x in cross)+int(joint))
                    odd=joint and (sum(lengths)+2)%2==1
                    self.assertLessEqual(137*odd+34*sum(flags),137)
                    configs+=1;odd_cases+=int(odd)
        self.assertGreater(odd_cases,0)
        print('double preparations',configs,'odd joint cycles',odd_cases)
        for x,y,a,b,c,d in product((0,1),repeat=6):
            if (x or y) and (a or b) and (c or d):
                self.assertTrue(x or a or b)
                self.assertTrue(y or c or d)
        for sides in product(('plain','blocked','distinguished'),repeat=2):
            if 'plain' in sides:
                cost=260
            else:
                cost=sum(306 if side=='blocked' else 390-226+260 for side in sides)-610
                self.assertLessEqual(cost,238)
            self.assertLessEqual(cost,260)
        self.assertEqual(max(260,196,34+23,137,34,260)*2,520)

