"""Arithmetic and small labeled checks for TAIL_PROJECTION.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_shadow import L,H
from test_padding_odds import ln


class Tail(TestCase):
    def test_margins(self):
        self.assertGreater(L/(2-L),F('.1013'))
        cost=F('.01717816')/F('.38')
        self.assertGreater(F('.1013')-F('.001')-cost,F('.055'))
        self.assertGreater(F('.58')*F('.665856'),F('.38'))
        # The new free slot parameter is ab/(a+b-ab).
        for a,b in product([L,H],repeat=2):
            self.assertTrue(F('.1')<a*b/(a+b-a*b)<L)
        # Selected member of an isolated constrained triple.
        upper=1-L/(1-(1-L)*(1-H)**2)
        self.assertLess(upper,F('.637'))
        self.assertLess(upper**2,F('.406'))
        self.assertLess((1-L)**2*H/(1-(1-L)**3),F('.325'))
        self.assertGreater(2*F('.094')**2/ln(F(2))[1],F('.025'))
        self.assertGreater(F('.98')*(F('.79944')-F('.637'))**2-F('.01717816'),
                           F('.008'))
        self.assertGreater(F('.4')*F('.055'),F('.02'))

    def test_isolated_pair(self):
        # An outside positive triple, one isolated pair and two free slots.
        # All exact layers are partitioned by their outside assignments.
        for a,b in product([L,H,F('.19')],repeat=2):
            D=a+b-a*b
            pairs={(1,0):a*(1-b)/D,(0,1):(1-a)*b/D,(1,1):a*b/D}
            self.assertEqual(sum(pairs.values()),1)
            self.assertEqual(sum(w for (i,j),w in pairs.items() if i+j==2),a*b/D)
            reduced={}
            for out in product((0,1),repeat=5):
                if not any(out[:3]):continue
                for i,j in pairs:
                    total=sum(out)+i+j
                    key=(total,out,i+j-1)
                    reduced[key]=reduced.get(key,0)+1
            for (total,out,d),count in reduced.items():
                self.assertEqual(count,2-d)
                self.assertEqual(total,1+sum(out)+d)

    def test_guess(self):
        # A private decision and a public guess with a hidden-dependent
        # continuation. Full trajectory likelihood ratio is constant.
        real,guess={},{}
        for a,b,c in product((0,1),repeat=3):
            p=F(1,8)
            for j,k in product(range(3),repeat=2):
                for v in [0,1]:
                    t=F(2+a+b+c+j+k,12)
                    mass=p*(t if v else 1-t)
                    key=(a,b,c,j,k,v)
                    guess[key]=mass/9
                    if a+b+c and j==a+b and k==c:
                        real[key]=mass*8/7
        self.assertEqual(sum(real.values()),1)
        self.assertEqual(sum(guess.values()),1)
        self.assertEqual({x/guess[w] for w,x in real.items()},{F(72,7)})
