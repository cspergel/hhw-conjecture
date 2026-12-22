"""Research tests for SPLIT_CYCLES.md. All comparisons use exact fractions."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase

mu = F('1.270715')
delta = F(4,3)-mu
lam = F('.00985')
beta = F('.075')
padded = 'MMHMMHMH'
bare = 'MMMMMH'


def cycle(pattern, pad, sizes):
    sizes = iter(sizes)
    U = D = stock = births = 0
    for action in pattern:
        if action == 'M':
            n = next(sizes)
            U += 1-F(n+pad,3)
            D += n*delta+F(pad,3)
            stock += 4*n+pad
            births += n
        else:
            U -= F(1,3)
            D -= F(2,3)
            stock += 4-3
        yield U,D,stock,births


class SplitCycles(TestCase):
    def test_cycles(self):
        for pattern,pad,loss,margin,cost,supply in [
                (padded,1,'.003','.082','3.532',F(5,8)),
                (bare,0,'.059','.214','7.453',F(5,3))]:
            for sizes in product([1] if pad else [1,2],repeat=5):
                steps = list(cycle(pattern,pad,sizes))
                self.assertTrue(all(u>=0 for u,d,s,y in steps))
                u,d,s,y = steps[-1]
                n = len(pattern)
                self.assertLess(d,0)
                self.assertLessEqual(-d,n*F(loss))
                self.assertGreaterEqual(u-n*F('.135')*F(loss),n*F(margin))
                self.assertLessEqual(s+n*F('10.5')*F(loss),n*F(cost))
                self.assertLessEqual(y,n*supply)
                self.assertGreater(F(margin),lam*F(cost)+beta*supply)

    def test_comparison(self):
        self.assertEqual(240-3-F('10.5')*F('.271'),F('234.1545'))
        # Round the available stock DOWN.
        for cost,margin,lineage in [
                ('12.1615','.045',1),('4.66325','.040',1),('5.271','.012',1),
                ('2','-.00403',1),('4','.088',0),('2.4725','.17',0),
                ('17.655','.18',0),('4.1','.10',0)]:
            self.assertLess(lam*F(cost),F(margin)+beta*lineage)
        rows = [('4.00175','.270'),('8.0035','.156'),
                ('12.0035','.558'),('15.655','.430')]
        worst = max(lam*F(s)+F(l) for s,l in rows)
        gap = lam*F('234.1545')-F('.03671')-beta-F('3.2')*worst
        self.assertGreater(gap,F('.0307'))

    def test_negative_controls(self):
        # Old 3:2 cycle on two sets cannot finance even the conversions.
        u,d,s,y = list(cycle('MMMHH',0,[2]*3))[-1]
        self.assertLess(u,lam*s+beta*y)
        # A common 5:1 rule would make the padded control drift upwards.
        self.assertGreater(list(cycle(bare,1,[1]*5))[-1][1],0)
    def test_startup_rounding(self):
        # The older .271 substitution alone loses .0005 in stock.
        self.assertGreater(3+F('10.5')*F('.271'),F('5.845'))
        self.assertLess(3+F('10.5')*(mu-1),F('5.845'))
