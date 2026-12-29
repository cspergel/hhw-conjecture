"""Replay with both outside items sampled at the start."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from unittest import TestCase
import json
from test_pending import lg
from test_padding_odds import ln


def replay(i):
    diagram=json.loads(Path(__file__).with_name('delay%d.json'%i).read_text())
    assert diagram[0]==[0,0,0,0]
    clauses=[(7,9,112,144,34),(5,9,80,144,68)][i]
    core=[255,221][i]
    weights={}
    for w in range(1024):
        if w&~(core|768) or not all(w&a for a in clauses):continue
        v=1
        for j in range(10):
            if j<8 and not core&(1<<j):continue
            a=190983 if j in (3,7,8,9) else 190648
            v*=a if w&(1<<j) else 1000000-a
        weights[w]=v
    total=sum(weights.values())
    f=F(99997,100003)
    seen=set()

    @lru_cache(None)
    def visit(node,words,count):
        assert words
        seen.add(node)
        if not node:
            # Only the not-yet-introduced suffix is still unknown.
            assert len(words)==1<<(2-count)
            assert len({w&((256<<count)-1) for w in words})==1
            return 0,0,0,count
        new,t,l,r=diagram[node]
        assert new in (0,1) and 0<=l<node and 0<=r<node
        assert t>0 and not t&~(core|256)
        if new:
            assert count<2
            if count:assert len({w&256 for w in words})==1
            count+=1
        if t&256:
            assert count
            if count==2:t=(t&255)|512
        miss=tuple(w for w in words if not w&t)
        hit=tuple(w for w in words if w&t)
        x,a,h,j=visit(l,miss,count)
        y,b,k,n=visit(r,hit,count)
        p=sum(weights[w] for w in miss)
        q=sum(weights[w] for w in hit)
        prob=F(min(p,q),p+q)*f
        upper=1-prob*lg(1/prob)-(1-prob)*lg(1/(1-prob))
        return (x+y+(upper*(p+q)).__ceil__(),a+b+new*(p+q),1+max(h,k),max(j,n))

    gain,items,depth,count=visit(len(diagram)-1,tuple(weights),0)
    assert seen==set(range(len(diagram)))
    return F(gain,total)/f,F(items,total)/f,depth,count


class Delayed(TestCase):
    def test_upper(self):
        self.assertTrue(__debug__)
        self.assertGreater(F('.999998')**10,F('.99997'))
        self.assertLess(F('1.000002')**10,F('1.00003'))
        A,B=map(replay,(0,1))
        print('Upper millionths and depth, outside count',
              [((x*10**6).__ceil__(),(y*10**6).__ceil__(),h,n) for x,y,h,n in (A,B)])
        self.assertLess(A[0],F('.07947'))
        self.assertLess(B[0],F('.08728'))
        self.assertEqual(A[2:],(16,2))
        self.assertEqual(B[2:],(13,2))
        self.assertLess(A[1],F('1.063'))
        self.assertLess(B[1],F('1.29'))
        self.assertLess(F('.26')*(F('.467')*F('1.063')+F('.272')*F('1.29')),F('.221'))
        self.assertLess(-F('.01696')+F('.26')*(F('.0034')+F('.467')*F('.07947')
                        +F('.272')*F('.08728')),-F('.00025'))

    def test_lower_constants(self):
        self.assertLess(ln(F(2))[1],F('.693148'))
        self.assertGreater(F('.999998')**9,F('.99997'))
        self.assertLess(F('1.000002')**9*(1+F(9,30000000)),F('1.00003'))
        f=F(99997,100003)
        self.assertGreater(f**2,F('.9998'))
        self.assertLess(1/f-1,F('.0001'))
        self.assertGreater(F('.466')*F('.08998')+F('.271')*F('.09998'),
                           2*F('.01717816')/F('.519'))
