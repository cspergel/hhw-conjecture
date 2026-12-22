"""Minimal width obstructions in SIX_WIDTHS.md. Requires test_forest_prefix.py."""
from math import comb
from unittest import TestCase
from test_forest_prefix import excluded, count


def layout(widths, shared):
    pools = []
    pos = 0
    for j,size in enumerate(widths):
        if shared and j == 1:
            pos -= 1
        pools.append(((1 << size) - 1) << pos)
        pos += size
    return tuple(pools)


def polynomial_count(widths, shared):
    # Independent product for unordered defective sets, truncated at degree 8.
    def product(sizes, free, degree):
        a = [comb(free, i) for i in range(degree+1)]
        for size in sizes:
            a = [sum(a[i-j]*comb(size,j) for j in range(1,i+1))
                 for i in range(degree+1)]
        return a[-1]

    free = 26-sum(widths)+int(shared)
    if not shared:
        return product(widths,free,8)
    # If the common point is defective, both of its pools disappear.
    x,y,*others = widths
    return (product(others,free+x+y-2,7)
            + product([x-1,y-1]+others,free,8))


class Widths(TestCase):
    def test_minima(self):
        for shared, start, size, depth in [
                (False,[6],109350,6),
                (False,[4,4],104436,7),
                (True,[5,3],108702,7),
                (True,[3,3,5],122985,5),
                (True,[4,4],115128,6),
                (True,[4,3,4],121365,5),
                (True,[3,3,4,4],130956,1)]:
            with self.subTest(shared=shared,start=start):
                widths = start+[3]*(6-len(start))
                p = layout(widths,shared)
                self.assertEqual(polynomial_count(widths,shared),size)
                self.assertEqual(count(8,26,p),size)
                self.assertTrue(excluded(8,26,p,17,depth))
                excluded.cache_clear()
                count.cache_clear()

    def test_remaining_counts(self):
        for shared,start,total in [(False,[3],67797),(False,[4],84240),
                                   (False,[5],98010),(True,[3,3],86805),
                                   (True,[4,3],98685),(True,[3,3,4],106731)]:
            self.assertEqual(polynomial_count(start+[3]*(6-len(start)),shared),total)

    def test_fresh_seventh(self):
        # For a smaller width the miss is harder. For a larger width the hit is harder.
        for shared,start,last_miss,first_hit in [
                (False,[3],(2,5),(8,3)),
                (False,[4],(3,5),(6,4)),
                (False,[5],(3,2),(5,4)),
                (True,[3],(2,4),(6,4)),
                (True,[4],(3,5),(5,4)),
                (True,[3,3,4],(3,4),(4,5))]:
            w = start+[3]*(6-len(start))
            for hit,(width,d) in [(False,last_miss),(True,first_hit)]:
                p = layout(w+[width] if hit else w,shared)
                n = 26 if hit else 26-width
                h = polynomial_count(w+[width],shared)
                self.assertEqual(count(8,n,p),h if hit else polynomial_count(w,shared)-h)
                self.assertTrue(excluded(8,n,p,16,d),(shared,start,width))
                excluded.cache_clear()
                count.cache_clear()
