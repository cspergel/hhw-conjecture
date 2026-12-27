"""One pending fork with no cap on the other pending helpers."""
from fractions import Fraction as Q
from unittest import TestCase
from test_overlap_family import search,D,S

class OneFork(TestCase):
    def test_contact_sum(self):
        # At most three existing companions in a four-item helper
        # with one new private leaf. Check even opposite grid endpoints.
        z=Q('.50954')
        q=Q('.836')
        r=Q('.8158')
        def x(v,k):
            return (1-v)/(1-v**k)
        for count in (2,3):
            for triples in range(count+1):
                fours=count-triples
                hit=1-q**(3-count)*(1-x(q,3))**triples*(1-x(q,4))**fours
                self.assertGreater(hit,z)
                self.assertGreater((hit-z)**2,sum(
                    n*(1-r*r*(1-x(r,k))-z)**2 for n,k in ((triples,3),(fours,4))))

    def test_bounded_comparison(self):
        # Two simultaneously pending helpers cannot belong to two
        # completed forks if both partners still need to be added
        # without exceeding the cap. Compare at the original cutoffs.
        for lo,hi,cut in [(1690,1700,1800000000),(1840,1842,14200000000)]:
            for fast in (False,True):
                ok,stats=search(lo,hi,cut,bound=2,forks=True,retirement=True,
                                fast=fast,onefork=fast)
                self.assertTrue(ok,(lo,fast,stats))
                print('two pending',lo,fast,stats)

    def test_intervals(self):
        s=Q('.49046')
        R=(1-s)/s
        p=Q('.169')
        self.assertLess(1+p-p**3,R**4)
        total=peak=0
        for start,end,price in [(1840,1842,25),(1690,1740,5),(1740,1760,7),
                (1760,1780,9),(1780,1800,12),(1800,1820,14),(1820,1840,16)]:
            p=Q(end,D)
            rate=Q(100,103)-Q('.003')
            cut=360000000*price
            if end<=1840:
                self.assertLess(((1+p-p**3)/R**4)**1000*s**price,1)
            else:
                rate-=295*Q('.0012')
                cut=14200000000
            self.assertGreater(Q(cut,S*S)*rate*Q('2.88'),Q(price,1000))
            for lo in range(start,end,10):
                ok,out=search(lo,min(lo+10,end),cut,limit=350000,
                              forks=True,retirement=True,fast=True,onefork=True)
                self.assertTrue(ok,(lo,out))
                n,m=out
                total+=n
                peak=max(peak,m)
                print('one pending fork',lo,n,m)
        print('one pending fork total and peak',total,peak)

