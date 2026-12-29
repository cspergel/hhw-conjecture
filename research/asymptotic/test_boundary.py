"""Structural tests for the finite policy in BOUNDARY_POLICY.md."""
from unittest import TestCase
from collections import Counter
from test_pending import arm,data,P,F
from test_narrow import inventory
from verify_boundary import edges,feasible,read,revised,menu,fund
from verify_join import setup


class Boundary(TestCase):
    def test_edges(self):
        with inventory():
            revised()
            states=read()
            self.assertEqual(Counter(z for rows in states.values() for m,d,z in rows),
                             Counter({0:4412,1:281}))
            edges(states)
            # An empty table must not pass just because its edge set is empty.
            with self.assertRaises(AssertionError):
                edges({})
            for i in [16,17,98,99,100]:
                mean=data[arm(i)][0]+P
                lo=1+data[arm(i-2)][0]
                if i==100:
                    self.assertEqual(mean,lo)
                else:
                    self.assertTrue(lo<mean<data[arm(i+1)][0])

    def test_order(self):
        rows=[(F(1),F('-.01')),(F(3),F('.01'))]
        self.assertTrue(feasible(rows,F('1.9'),F(0)))
        self.assertFalse(feasible(rows,F('2.1'),F(0)))
        self.assertFalse(feasible(rows,F(4),F(1)))

    def test_sample(self):
        with inventory():
            revised()
            states=read()
            for i,j in [(5,5),(9,9),(15,100)]:
                m,d,z=next(row for row in states[i,j] if not row[2])
                graph,_,_=setup(((arm(i),2),(arm(j),2)))
                self.assertEqual(len(graph),i+j+3)
                for kind,k,l,pos,neg in menu(i,j):
                    h=i+j+3+d
                    if kind=='release':
                        h+=F('.028')-1
                    self.assertTrue(fund(pos,m+l*P,h,neg),(i,j,kind,k,l))
