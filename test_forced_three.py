"""Local research tests for FORCED_THREE.md."""
from unittest import TestCase
from test_three_disjoint import P, fresh, child, count, excluded, clear


class Forced(TestCase):
    def test_two_triples(self):
        p = P[:2]
        self.assertEqual(count(6,20,p),17011)
        for q,t in [(192,'M'),(65,'M'),(193,'H'),(3,'H'),(9,'H')]:
            with self.subTest(q=q):
                self.assertTrue(excluded(6,*child(20,p,q,t),14,8))
                clear()
        # The 3F hit invokes THREE_TRIPLE_CHAIN, not a depth-eight check.
        self.assertEqual(count(6,*child(20,p,448,'H')),10179)

    def test_contraction(self):
        n,p = child(23,P,1+fresh(1),'M')
        self.assertEqual((n,count(7,n,p)),(21,29843))
        self.assertEqual(sorted(x.bit_count() for x in p),[2,3,3])
        self.assertEqual(sum(x.bit_count() for x in p),(p[0]|p[1]|p[2]).bit_count())
        self.assertEqual(count(7,*child(23,P,fresh(3),'H')),38367)

    def test_four_triples(self):
        p = P+(3584,)
        for n,budget,rows in [
            (20,14,[(3,'H'),(9,'H'),(12289,'H'),(12288,'M'),(28672,'H')]),
            (23,15,[(3,'H'),(9,'H'),(12288,'M'),(28673,'H'),(126976,'H')])]:
            for q,side in rows:
                with self.subTest(n=n,q=q):
                    self.assertTrue(excluded(7,*child(n,p,q,side),budget,8))
                    clear()
            m,t = child(n,p,4097,'M')
            self.assertEqual(m,n-2)
            self.assertEqual(sorted(x.bit_count() for x in t),[2,3,3,3])
            self.assertEqual((t[0]|t[1]|t[2]|t[3]).bit_count(),11)
            # Contract to (6,17) or (6,20) and apply THREE_TRIPLE_CHAIN.
        self.assertEqual(count(7,20,p),19008)
        self.assertEqual(count(7,*child(23,p,28672,'M')),19008)
        for q,z in [(12289,14283),(61440,14445)]:
            self.assertEqual(count(7,*child(23,p,q,'M')),z)
