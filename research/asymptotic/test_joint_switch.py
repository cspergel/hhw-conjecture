"""Conditional word enumeration for JOINT_SWITCH.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_pending import P,Q,lg
from test_switch_exit import E

U,V=F('.38'),F('.385')


def enumerate_words(r,v,mode):
    # x,b,c have masks 1,2,4. r and v say whether the old pools hit.
    # mode specifies a deterministic third answer after hit/miss.
    for word in range(1,8):
        if not (r or word&1):
            if word&6==4:    # one representative for the two orientations
                continue
            yield word,2,U
        elif v or word&2:
            yield word,2,(1-U)*(1-V)
        else:
            # Select one legal witness, never two for the same weight.
            if mode=='need_c':
                target=4 if r else 5
            else:
                target=1
            if word==target:
                yield word,3,(1-U)*V


def verify(r,v,mode,z):
    coeff=[F(0)]*4
    for word,depth,prob in enumerate_words(r,v,mode):
        w=word.bit_count()
        coeff[w]+=2**(depth+1)*prob*P**w*(Q-E)**(3-w)
    m=F(1,2)+4*P
    masses=(2-m+z,m-1-2*z,z)
    total=0
    for mass,c in zip(masses,coeff[1:]):
        lo,hi=mass-4*E,mass+4*E
        assert lo>0
        log=lg(c/hi)
        total+=min(lo*log,hi*log)
    return total


class JointSwitch(TestCase):
    def test_bounds(self):
        for r,v,top in [(0,0,304),(0,1,159),(1,0,303),(1,1,215)]:
            val=verify(r,v,'use_x',F(top,10000))
            self.assertGreater(val,F('.070'))
            if r or v:
                self.assertEqual(val,verify(r,v,'need_c',F(top,10000)))
        self.assertGreater(verify(0,0,'need_c',F('.0078')),F('-.652'))
        self.assertGreater(904*70-96*652,0)

    def test_lifts(self):
        for r in [0,1]:
            for v in [0,1]:
                for mode in ['use_x','need_c']:
                    observed=set()
                    for word,depth,prob in enumerate_words(r,v,mode):
                        first=bool(r or word&1)
                        second=bool(v or word&2)
                        if not first:
                            self.assertIn(word,(2,6))
                            self.assertEqual(depth,2)
                        elif second:
                            self.assertEqual(depth,2)
                        else:
                            self.assertEqual(depth,3)
                            self.assertTrue(word&(4 if mode=='need_c' else 1))
                            if mode=='use_x':
                                self.assertFalse(word&4)
                        self.assertNotIn(word,observed)
                        observed.add(word)
        self.assertEqual(U+(1-U)*V+(1-U)*(1-V),1)
