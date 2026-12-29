"""Certificates for SINGLETON_PROJECTION.md (assertions enabled)."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,checked,half


def tables(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    V=M*M
    L=2+z
    U=V+L
    H=M+z*L
    D=B+z*A

    def interval(rows,lo=F(0),factor=F('1.0008')):
        hi=F(1)
        for i,j,k in rows:
            x=2*(j-k)
            b=factor*i-2*k
            if x>0:
                lo=max(lo,b/x)
            elif x<0:
                hi=min(hi,b/x)
            elif b>0:
                lo=2
        return lo,hi

    # Project or keep the pair after forcing b good.
    yield 'side',interval([(A,2*M,L),(D,2*z*L,H)],factor=F('1.043'))
    # x miss with three private neighbors at y.
    yield 'leaves',interval([(A,2*M,0),
                (B*z*z+A*M**3,2*M**4,0)],F(1),F('1.043'))
    # y optional, one common neighbor, or two blocks of three.
    # Each pair (r,s) stands for upper odds w=r/s.
    choices=[(z,1),(M,1),(z*M**6,(M**3-1)**2)]
    ret=[(A,U,0),(B,V,0)]
    for j,(r,s) in enumerate(choices):
        cost=B*s+A*r
        yield ('marked',j),interval([(cost,(s+r)*V,0)],F(1),F('1.0063'))
        ret.append((cost*V,(s*V+r*U)*V-(s*M+r*L),2*(s+r)))
    yield 'third1',interval(ret[:4],half)
    yield 'third2',interval(ret[:3]+ret[4:],half)


class Projection(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(tables(F(-24)))
        for i in range(-24*128+1,4*128+1):
            new=dict(tables(F(i,128)))
            for tag in new:
                assert checked(old,new,tag),(i,tag)
            old=new
        self.assertLess(power(F('.060'))*F('1.0003'),F('1.043'))
        self.assertLess(power(F('.008'))*F('1.0003'),F('1.0063'))

    def test_words(self):
        for z in (F(1,8),F(1,3),F(3)):
            for y in (0,1):
                # x,c remain with xc and xy. For the projection remove c.
                words=[w for w in (1,2,3) if y or w&1]
                direct=sum(z**(w.bit_count()-1) for w in words)
                projected=sum(2*z**(w.bit_count()-1) for w in words if w&2)
                self.assertEqual(direct,1+y+z)
                self.assertEqual(projected,2*(z+y))

    def test_overlap(self):
        # Product-weight lower bound for two three-item witnesses.
        for m in range(4):
            first=7
            second=7<<m
            for z in (F(1,7),F(1,4),F(1)):
                mass=sum(z**w.bit_count() for w in range(1<<(3+m))
                         if w&first and w&second)
                self.assertGreaterEqual(mass/(1+z)**(3+m),(1-1/(1+z)**3)**2)
