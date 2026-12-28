"""Rational checks for HIT_CONTINUATION.md. Bits x,b,c,P use 1,2,4,8."""
from fractions import Fraction as F
from unittest import TestCase
from test_padding_odds import base, log, u, v, w

# masks, tangent numerators, common denominator, private last step
ROWS = [
    ((9,1), (1,1),16,True),
    ((9,14),(11,1),16,True),
    ((9,2), (1,31),32,False),
    ((9,6), (16,16),32,False),
    ((9,8), (1,23),32,False),
    ((9,10,1),(28,4,14),40,False),
    ((9,10,4),(8,8,14),16,False),
    ((9,10,3),(10,7,1),16,True),
    ((9,10,5),(10,7,1),16,True),
    ((9,10,8),(12,6,2),16,True),
]


def multiplier(row,i,pad):
    masks,cuts,d,private = row
    result = 1
    for j,(mask,cut) in enumerate(zip(masks,cuts)):
        x = F(cut,d)
        if (i|pad)&mask:
            result *= 2*(1-x)
            if mask==6 and i&6==6:
                result *= 2
        else:
            result *= x if private and j==len(masks)-1 else 2*x
            if (j==0 or (j==2 and mask==1)) and i&6==6:
                result *= 2
            break
    return result


def bound(row,t):
    ans = base
    for pad,mass in [(0,t),(8,1-t)]:
        for k,prob in enumerate([u,v,w],1):
            terms = [multiplier(row,i,pad) for i in range(1,8) if i.bit_count()==k]
            ans += mass*prob*log(sum(terms)/len(terms))
    return ans


def swap(mask,a,b):
    return mask ^ (a|b) if bool(mask&a)!=bool(mask&b) else mask


class HitContinuation(TestCase):
    def test_bounds(self):
        for row in ROWS:
            for t in [F(72,100),F(87,100)]:
                lower = bound(row,t)
                self.assertGreater(lower,F(2,1000),row)
                if len(row[0])==2:
                    self.assertGreater(lower,F(12,1000),row)

    def test_local_coverage(self):
        def covered(prefix,Q):
            for masks,_,_,private in ROWS:
                if masks[:-1]!=prefix:
                    continue
                choices = [masks[-1]]
                if len(prefix)==1:
                    choices.append(swap(choices[0],2,4))
                else:
                    choices.append(swap(choices[0],1,2))
                if any(m==Q or (private and Q&m==m) for m in choices):
                    return True
            return False
        for mask in range(1,16):
            if mask not in (10,12):
                self.assertTrue(covered((9,),mask),mask)
            self.assertTrue(covered((9,10),mask),mask)

    def test_contractions(self):
        for pad in [0,8]:
            for i in range(1,8):
                a = pad|i
                if not a&9:
                    self.assertTrue(i&6)
                    self.assertFalse(i&1)
                    self.assertFalse(pad)
                if a&9 and a&6:
                    self.assertTrue((pad|(i&1))&9)
                if a&9 and a&10 and not a&1:
                    self.assertTrue(pad)
                    self.assertTrue(i&6)

# second mask, number of unused free items, two cuts over 32
FREE = [(18,1,13,24),(22,1,20,3),(26,1,23,1),
        (16,1,14,29),(16,2,15,23),(24,2,21,7),(18,3,17,5)]


class UnusedFree(TestCase):
    def test_fresh(self):
        for m,n,x,z in FREE:
            row = ((9,m),(x,z),32,False)
            for t in [F(72,100),F(87,100)]:
                for r in [F(809016,10**6)**n,F(809017,10**6)**n]:
                    val = base
                    for P,pP in [(0,t),(8,1-t)]:
                        for R,pR in [(0,r),(16,1-r)]:
                            for k,prob in enumerate([u,v,w],1):
                                terms = [multiplier(row,i,P|R) for i in range(1,8)
                                         if i.bit_count()==k]
                                val += pP*pR*prob*log(sum(terms)/len(terms))
                    self.assertGreater(val,F(14,1000),(m,n,x,z,t,r))
