"""Research tests for NO_FIVE.md. Positive depths select hits."""
from itertools import product
from math import comb
from unittest import TestCase
from test_forest_prefix import count, excluded, reduce_state
from test_six_widths import layout
from test_triple_menu import menu

widths = [3]*6+[5]
pools = layout(widths, True)
direct = {'4':-3,'G2':-3,'G3':-6,'C1':-1,'A2':-3,'A3':5,
          'AG0':-4,'AG1':-7,'AC0':6,'AB0':-2,'AB1':-6,'ABG0':1}


def independent(old, fresh):
    # Condition on the shared bit, which is never queried.
    sizes = [w-int(s in old) for w,s in zip(widths,'ABCDEFG')]
    def coeff(free, groups, k):
        poly = [comb(free,i) for i in range(k+1)]
        for w in groups:
            poly = [sum(comb(w,j)*poly[i-j] for j in range(1,i+1))
                    for i in range(k+1)]
        return poly[k]
    a,b,*others = sizes
    return (coeff(4-fresh, [a-1,b-1]+others,8)
            + coeff(4-fresh+a+b-2,others,7))


def entries():
    for a,d,e,j in product(range(3),range(5),range(2),range(5)):
        old = 'AB'[:a]+'CDEF'[:d]+'G'[:e]
        # First private bit of each pool in fixed layout order.
        mask = sum(1<<i for s,i in zip('ABCDEFG',[0,3,5,8,11,14,17]) if s in old)
        mask |= ((1<<j)-1)<<22
        if mask:
            m = 26-mask.bit_count(), reduce_state(tuple(x&~mask for x in pools))
            h = 26,reduce_state(pools+(mask,))
            yield old+str(j),m,h


class NoFive(TestCase):
    def test_coverage(self):
        root = next(h for k,q,m,h in menu() if k=='5')
        self.assertEqual(tuple(sorted(root[1])),pools)
        self.assertEqual(count(8,*root),55620)
        self.assertEqual(independent('',0),55620)
        seen = set()
        cases = list(entries())
        self.assertEqual(len(cases),149)
        for k,m,h in cases:
            z = independent(k[:-1],int(k[-1]))
            self.assertEqual((count(8,*m),count(8,*h)),(z,55620-z),k)
            if max(z,55620-z)<=32768:
                seen.add(k)
        self.assertEqual(seen,set(direct)|{'C2','CG0'})

    def test_contractions(self):
        for k,(n,miss),_ in entries():
            if k not in ('C2','CG0'):
                continue
            x = 5 if k=='C2' else 4
            pair, = [p for p in miss if p.bit_count()==2]
            rest = tuple(p for p in miss if p!=pair)
            self.assertTrue(all(p&pair==0 for p in rest))
            p = layout([3]*5+[x],True)
            self.assertEqual(tuple(sorted(reduce_state(rest))),p)
            self.assertEqual(n-1,27-x)
            self.assertEqual(count(7,n-1,p),14040 if x==5 else 13824)
            self.assertTrue(excluded(7,n-1,p,14,8), k)
            count.cache_clear()
            excluded.cache_clear()

    def test_direct(self):
        for k,m,h in entries():
            if k not in direct:
                continue
            d = direct[k]
            child = m if d<0 else h
            self.assertTrue(excluded(8,*child,15,abs(d)), k)
            count.cache_clear()
            excluded.cache_clear()
