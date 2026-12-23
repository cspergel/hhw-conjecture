"""Research tests for restrictions after the sixth pair misses."""
from unittest import TestCase
from test_pair_orders import miss, child, remaining, signature, count
from test_three_pairs import excluded, clear


def screen(z,h):
    return {q for q,_,_ in remaining(*z,h)}


class LastPair(TestCase):
    def forced(self,z,q):
        n,p=child(*z,q,'M')
        self.assertEqual(n,22)
        a,=[x for x in p if x.bit_count()==1]
        self.assertEqual(signature(tuple(x for x in p if not x&a)),signature((7,56,448)))
        self.assertEqual(count(8,n,p),39321)

    def compare(self,z,q,r,s):
        n,p=child(*z,q,s)
        m,u=child(*z,r,s)
        self.assertEqual(n,m)
        self.assertEqual(signature(p),signature(u))

    def check(self,z,q,t,stops):
        sub=child(*z,q,t)
        self.assertEqual(screen(sub,16),set(stops))
        for a,(side,d) in stops.items():
            self.assertTrue(excluded(8,*child(*sub,a,side),15,d))
            clear()

    def test_one(self):
        z=miss('0112',1)
        self.assertEqual(screen(z,17),{8194,20,132,1028,8208,8320,9216,57344})
        self.forced(z,8194)
        for q in (132,1028):
            self.compare(z,q,20,'H')
        for q in (8320,9216):
            self.compare(z,q,8208,'M')
        self.check(z,20,'H',{})
        self.check(z,8208,'M',{16:('H',8),4160:('M',7),4608:('M',7)})
        self.check(z,57344,'H',{196612:('H',7)})
