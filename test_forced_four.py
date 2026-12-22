"""Research tests for FORCED_FOUR.md."""
from itertools import product
from unittest import TestCase
from test_six_widths import layout
from test_forest_prefix import count, excluded, reduce_state
from test_four_triple_bound import coefficient

bounds = {(0,0,3):-6,(0,0,5):6,(0,1,1):-8,(0,1,2):10,
          (0,2,0):6,(1,0,0):3}
after_miss = {(0,0,3),(0,0,4),(1,0,1),(1,0,2),(2,0,0)}
after_hit = {(0,0,4),(0,0,5),(0,1,2),(0,1,3),
             (1,0,1),(1,0,2),(1,0,3),(1,1,0)}


def choices(n, four):
    sizes = [3]*3+[4]*four
    p = layout(sizes,False)
    free = n-sum(sizes)
    for a in range(4):
        for x,g,f in product(range(4-a),range(4 if four else 1),range(free+1)):
            if not a+x+g+f:
                continue
            q = sum(3<<(3*i) for i in range(a))
            q |= sum(1<<(3*i) for i in range(a,a+x))
            q |= ((1<<g)-1)<<9
            q |= ((1<<f)-1)<<(n-free)
            miss = n-q.bit_count(),reduce_state(tuple(y&~q for y in p))
            hit = n,reduce_state(p+(q,))
            left = [1]*a+[2]*x+[3]*(3-a-x)+[4-g]*four
            yield (a,x,g,f),miss,hit,coefficient(6,miss[0],left)


class ForcedFour(TestCase):
    def test_first(self):
        self.assertEqual(coefficient(6,24,[3]*3),22491)
        for (a,x,g,f),m,h,z in choices(24,0):
            self.assertEqual((count(6,*m),count(6,*h)),(z,22491-z))
            key = (a,x,f)
            if key in bounds:
                d = bounds[key]
                child = m if d<0 else h
                self.assertTrue(excluded(6,*child,14,abs(d)),key)
                count.cache_clear()
                excluded.cache_clear()
            if key==(0,0,4):
                self.assertEqual(z,10179)
                self.assertEqual(tuple(sorted(h[1])),layout([3,3,3,4],False))

    def test_second(self):
        for n,four,total,expected in [(20,0,10179,after_miss),(24,1,12312,after_hit)]:
            left = set()
            for (a,x,g,f),m,h,z in choices(n,four):
                self.assertEqual((count(6,*m),count(6,*h)),(z,total-z))
                if max(z,total-z)>8192:
                    continue
                if not excluded(6,*m,13,5) and not excluded(6,*h,13,5):
                    self.assertEqual(a,0)
                    left.add((x,g,f))
                count.cache_clear()
                excluded.cache_clear()
            self.assertEqual(left,expected)
