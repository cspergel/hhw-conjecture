from itertools import permutations
from unittest import TestCase
from test_network import p,unit,Q
from test_intervals import logbounds

class Delayed(TestCase):
    def test_batch(self):
        tested=0
        for H in range(1,8):
            for order in permutations(range(H)):
                f=set()
                drift=0
                for i in range(H):
                    f.add(i)
                    drift-=270715
                for i in order:
                    self.assertIn(i,f)
                    f.remove(i)
                    drift+=270715
                    self.assertEqual(drift+270715*len(f),0)
                tested+=1
        print('batch orders',tested)

    def test_old_obstruction(self):
        hi=p+Q(1,unit)
        q=1-hi
        mass=(1-q*q)**3-(hi*q)**3
        self.assertLess(4+logbounds(mass)[1],Q('-.735'))
        delta=Q('.270715')
        self.assertGreater(Q(1,3)-delta,0)
        self.assertGreater(3-6*hi-3*hi*delta,Q('1.69'))
        self.assertLess(Q('.428')*(6+3*delta)/Q('1.69'),3)
        self.assertLess(delta*Q('.083'),Q('.0225'))

