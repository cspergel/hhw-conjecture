"""Regression checks for the compressed and direct linked-arm verifiers."""
from unittest import TestCase
from test_pending import F,arm,binomial
from test_narrow import inventory
from test_collisions import point
from verify_join import rem
from verify_long_join import table,tasks
from verify_long_product import exact_row
from verify_long_envelope import envelope,scan,sub


class LongJoin(TestCase):
    def test_moments(self):
        for degree in [7,52,115,206]:
            a=binomial(degree)
            b=binomial(degree-1)+(0,)
            for r in [1,2,3]:
                t=F(119,125)
                m,g=point(b,sub(a,b),r,t)
                y,h=exact_row(a,b,r,0,t)
                self.assertTrue(0<=m-y<F(1,1<<64))
                self.assertLess(abs(g-h),F(1,1<<60))

    def test_envelope(self):
        with inventory():
            table()
            for i,j in [(14,14),(14,100),(98,100),(100,100)]:
                pair=((arm(i),2),(arm(j),2))
                a=rem(pair,0)
                lo=envelope(i,j)
                for k in range(3,i+2):
                    self.assertTrue(all(x<=y for x,y in zip(lo,sub(a,rem(pair,1<<k)))))
                self.assertEqual(len(list(tasks(i,j))),i+j+21)
                issues=[]
                scan(i,j,issues)
                self.assertFalse(issues)
