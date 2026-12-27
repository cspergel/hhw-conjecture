"""Recheck the path rules with another price table and a third arm."""
from unittest import TestCase
from unittest.mock import patch
from fractions import Fraction as Q
import test_smooth_paths as base

standard = base.price

def revised(tag,B):
    if tag=='W':
        return 4736,1000
    if tag=='Z':
        return 3324,1000
    if tag=='P2':
        return 2265,550
    if tag.startswith('P') and tag!='P1':
        m=int(tag[1:])
        return 1000*m+389,400*m-430
    if tag.startswith('D') and tag not in ('D1','D2'):
        m=int(tag[1:])
        return 1000*m+1067,400*m+350
    if tag.startswith('C'):
        m=int(tag[1:])
        return 1000*m+140,400*m
    return standard(tag,B)


class ThirdArm(TestCase):
    def setUp(self):
        p=patch.object(base,'price',revised)
        p.start()
        self.addCleanup(p.stop)

    def test_previous(self):
        checks=base.Paths()
        checks.test_old()
        checks.test_mass()
        checks.test_endpoints()
        checks.test_joins_cuts()

    def test_extra(self):
        pay=base.Paths().paid
        pay(('Z',),(2,('P3',)),(0,('W',)))
        pay(('W',),(0,('X','P1','P1')))
        pay(('W',),(0,('X','Z')))
        p=Q(190983,10**6)
        for name,E in [('P2',(3,6)),('Z',(7,9,18)),('W',(7,9,18,36))]:
            n=max(E).bit_length()
            mass=sum(p**x.bit_count()*(1-p)**(n-x.bit_count())
                     for x in range(1<<n) if all(x&e for e in E))
            self.assertGreater(mass**1000*2**revised(name,0)[0],1,name)
