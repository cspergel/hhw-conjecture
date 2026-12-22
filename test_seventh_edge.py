"""Research tests for SEVENTH_EDGE.md."""
from unittest import TestCase
from test_sixth import shape
from test_forest_prefix import count, excluded, reduce_state


class Edge(TestCase):
    def check_child(self,p,q,hit,d):
        pools = p+(q,) if hit else tuple(x & ~q for x in p)
        n = 26 if hit else 26-q.bit_count()
        with self.subTest(p=p,q=q,hit=hit):
            self.assertTrue(excluded(8,n,reduce_state(pools),16,d))
        count.cache_clear()
        excluded.cache_clear()

    def test_boundaries(self):
        for touched in [(2,3),(0,3),(0,)]:
            edges = [(0,1),(1,2),(2,3),(3,4)]+[(i,5) for i in touched]
            p = shape(6,edges,[1,4,5])
            self.assertEqual(max(map(int.bit_length,p)),11-len(touched))
            self.assertEqual(p[2]&p[3],4)
            for i in range(11-len(touched)):
                if i==2:
                    continue
                d = 8 if touched==(0,) and i in (5,8) else 7
                self.check_child(p,4|(1<<i),True,d)
            self.check_child(p,4|3072,True,8)
            if len(touched)==2:
                self.check_child(p,4|1024,False,9)
            else:
                self.assertEqual(count(8,26,p+(1028,)),47781)
                self.assertEqual(count(8,26,p+(4,)),36745)

    def test_sixth_miss(self):
        for i,total in [(0,105197),(2,99757),(3,95389)]:
            # Remove the sixth pair (bits 4 and 9). Enlarge old pool i.
            p = [33,3,70,140,264]
            p[i] |= 1024
            pools = reduce_state(tuple(p))
            self.assertEqual(count(8,24,pools),total)
            self.assertTrue(excluded(8,24,pools,17,7))
            count.cache_clear()
            excluded.cache_clear()
