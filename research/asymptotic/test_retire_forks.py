"""See RETIRE_FORKS.md. Reuse the overlap search with final pairs allowed."""
from fractions import Fraction as Q
from unittest import TestCase
from test_overlap_family import search,retire,evaluator,D,S

class RetireForks(TestCase):
    def test_retire(self):
        self.assertEqual(retire((64,64,3,128,128)),(3,))
        for h in [(1,1),(64,64,65),(64,64,64),(64,128)]:
            self.assertEqual(retire(h),h)
        mass=evaluator(1640,1842)
        for j,p in enumerate((1640,1842)):
            for h in [(1,2),(129,2,130),()]:
                before=mass((0,3,h+(64,64)))[j]
                after=mass((0,3,h))[j]
                self.assertEqual(before,after*D**5*(p*D**2+(D-p)*p**2))
    def test_prices(self):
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
                ok,out=search(lo,min(lo+10,end),cut,bound=3,forks=True,retirement=True)
                self.assertTrue(ok,(lo,out))
                n,m=out
                total+=n
                peak=max(peak,m)
                print('retirement',lo,n,m)
        print('retirement total and peak',total,peak)

