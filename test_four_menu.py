"""Research tests for FOUR_MENU.md. Lowercase a,b denote second private items."""
from itertools import product
from unittest import TestCase
from test_forest_prefix import count, excluded, reduce_state
from test_six_widths import layout
from test_triple_menu import menu
from test_no_five import entries as five
from math import comb

pools = layout([3]*6+[4], True)
direct = {'3':-3,'G1':-4,'G5':3,'C0':-4,'C4':5,'CG2':4,'CD1':5,
          'A1':-4,'A5':2,'AG3':3,'AC2':5,'ACG0':3,'Aa2':5,
          'AaG0':3,'AaC0':1,'AB3':4,'ABG1':5,'AaB1':4,'AaBb0':4}
transfer = {'4':'G3','C1':'CG0','A2':'AG1'}
remaining = set('5 G2 G3 G4 C2 C3 CG0 CG1 CD0 A3 A4 AG0 AG1 AG2 AC0 AC1 Aa0 Aa1 AB0 AB1 AB2 ABG0 ABC0 AaB0'.split())


def entries():
    for a,b in [(0,0),(1,0),(1,1),(2,0),(2,1),(2,2)]:
        for d,e,j in product(range(5),range(2),range(6)):
            old = 'Aa'[:a]+'Bb'[:b]+'CDEF'[:d]+'G'[:e]
            q = sum(1 << i for s,i in zip('AaBbCDEFG',[0,1,3,4,5,8,11,14,17])
                    if s in old) | (((1<<j)-1)<<21)
            if not q:
                continue
            miss = 26-q.bit_count(),reduce_state(tuple(x&~q for x in pools))
            hit = 26,reduce_state(pools+(q,))
            # Split on the original shared point, retaining zero-size pools.
            def coeff(free, groups, k):
                poly = [comb(free,i) for i in range(k+1)]
                for size in groups:
                    poly = [sum(comb(size,h)*poly[i-h] for h in range(1,i+1))
                            for i in range(k+1)]
                return poly[k]
            rest = [2]*d+[3]*(4-d)+[4-e]
            z = coeff(9-j-a-b,rest,7)+coeff(5-j,[2-a,2-b]+rest,8)
            yield old+str(j),miss,hit,z


class FourMenu(TestCase):
    def test_counts(self):
        root = next(h for k,q,m,h in menu() if k=='4')
        self.assertEqual(tuple(sorted(root[1])),pools)
        self.assertEqual(count(8,*root),47250)
        cases = list(entries())
        self.assertEqual(len(cases),359)
        seen = set()
        for k,m,h,z in cases:
            self.assertEqual((count(8,*m),count(8,*h)),(z,47250-z),k)
            if max(z,47250-z)<=32768:
                seen.add(k)
        self.assertEqual(len(seen),46)
        self.assertEqual(seen,set(direct)|set(transfer)|remaining)

    def test_transfer(self):
        def normalize(child):
            n,p = child
            return n,tuple(sorted(p))
        previous = {k:normalize(m) for k,m,h in five()}
        for k,m,h,z in entries():
            if k in transfer:
                self.assertEqual(normalize(m),previous[transfer[k]],k)

    def test_direct(self):
        for k,m,h,z in entries():
            if k in direct:
                d = direct[k]
                self.assertTrue(excluded(8,*(m if d<0 else h),15,abs(d)),k)
                count.cache_clear()
                excluded.cache_clear()
    def test_equal_counts_do_not_identify_hits(self):
        def profile(pools):
            return sorted(count(8,25,tuple(x & ~(1<<i) for x in pools))
                          for i in range(26))
        states = {k:(m,h,z) for k,m,h,z in entries()}
        m1,h1,z1 = states['Aa1']
        m2,h2,z2 = states['AaB0']
        self.assertEqual((m1,z1),(m2,z2))
        self.assertEqual(z1,20196)
        self.assertEqual(profile(h1[1]).count(14904),3)
        self.assertEqual(profile(h2[1]).count(14904),4)
