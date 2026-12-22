"""Targeted obstruction for FRESH_FOUR.md using the previous Python checker."""
from unittest import TestCase
from test_seventh import PATH, types
from test_forest_prefix import count, excluded
from test_seventh_counts import ADJACENT, split


class Four(TestCase):
    def test_hit(self):
        key, miss, hit = next(row for row in types(PATH) if row[0] == (4,'-'))
        n,p = hit
        self.assertEqual(split(ADJACENT,{16,17,18,19}), (43740,57348))
        self.assertEqual(count(8,n,p),57348)
        self.assertTrue(excluded(8,n,p,16,8))
        count.cache_clear()
        excluded.cache_clear()

    def test_endpoint_hit(self):
        key, miss, hit = next(row for row in types(PATH) if row[0] == (3,'1'))
        n,p = hit
        self.assertEqual(split(ADJACENT,{2,16,17}), (44388,56700))
        self.assertEqual(count(8,n,p),56700)
        self.assertTrue(excluded(8,n,p,16,8))
        count.cache_clear()
        excluded.cache_clear()

    def test_middle_misses(self):
        for target, query, expected in [
                ((3,'01'),{4,16,17},(49113,51975)),
                ((2,'0101'),{4,7},(45030,56058))]:
            _,(n,p),hit = next(row for row in types(PATH) if row[0] == target)
            self.assertEqual(split(ADJACENT,query),expected)
            self.assertEqual(count(8,n,p),expected[0])
            self.assertTrue(excluded(8,n,p,16,8),target)
            count.cache_clear()
            excluded.cache_clear()
