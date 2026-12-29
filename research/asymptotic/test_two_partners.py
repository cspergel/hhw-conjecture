"""Exact endpoint checks for TWO_PARTNERS.md. Run with assertions enabled."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_three_labels import power,mu,W,I,h

half=F(1,2)
guard=F('1.0009')


def scenarios(d,prices=None):
    # Use lower z and lower A,B on both sides. Endpoint slack covers
    # the tiny denominator truncation. T occurs only on the input side.
    z=power(d)
    if prices is None:
        A=power(F('2.828')+F('.35')*d)
        B=power(F('1.444')+F('.42')*d)
    else:
        A,B=prices
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    assert A>B*F('1.00001')
    C=max(A,T)
    M=1+z
    L=2+z
    U=3+3*z+z*z
    V=M*M
    groups=((C,U,L),(B,V,M))
    def mode(tag,rows,lo=half):
        # Each row is input, hit, miss before charging depth.
        hi=F(1)
        for cost,hit,miss in rows:
            c=cost*guard-2*miss
            v=2*(hit-miss)
            if v>0:
                lo=max(lo,c/v)
            elif v<0:
                hi=min(hi,c/v)
            elif c>0:
                lo=2
        return tag,(lo,hi)

    for tag,x,y in [('open',A,B),('direct',U,V)]:
        yield mode(tag,[(T,x,0),(M*T,y+z*x,2*M)],F(0))
    yield mode('fresh2',[(T,U,0),(V*T,V+(V-1)*U,2*M)])
    yield mode('freshLinked',[(T,U,0),((B+z*A)*T,B*V+z*A*U,2*B*M)])

    for n,j,k in ((3,0,0),(2,1,0),(1,1,1),(2,0,2),(1,0,3)):
        rows=[]
        for f in range(n+1):
            cost=C**(n-f)*B**f
            full=U**(n-f)*V**f
            r=min(n-f,n-j)
            miss=L**r*M**(n-j-r)
            rows.append((cost,full,0))
            for g in range(f+1 if k else 1):
                w=M**k-1
                rows.append((cost+w*C**(n-g)*B**g,
                             full-miss+w*U**(n-g)*V**g,miss))
        yield mode((n,j,k),rows)
    yield mode('joint',[(C,2*V,1),(B,2*z*M,1)],F(0))
    yield mode('guaranteed',[(C,U-1,0),(B,V,0)],F(1))

    hit=[(q,u,0) for q,u,v in groups]
    hit2=[(q*r,u*w,0) for q,u,v in groups for r,w,h0 in groups]
    yield mode('outside',hit+[
        ((B+z*A)*q,B*(u-v)+z*A*u,v*V) for q,u,v in groups])
    yield mode('twoOutside',hit+[
        (M*(B+z*A)*q,B*(u-v)+(z*B+z*A+z*z*A)*u,B*v) for q,u,v in groups])
    yield mode('ownExtra',hit+[(M*(B+z*A),z*M+z*V+z*M*U,M)])
    yield mode('ownSecond',hit2+[
        ((B+z*A)*q,V*u-M*v+z*U*u,M*v) for q,u,v in groups])
    yield mode('otherSecond',hit2+[
        ((B+z*A)*q*r,B*(u*w-v*h0)+z*A*u*w,B*v*h0)
        for q,u,v in groups for r,w,h0 in groups])
    yield mode('notFF',hit2+[(M*C*q,M*U*u-L*v,L*v) for q,u,v in groups])
    yield mode('x2',hit+[(V*A,V*U-L,2*M),(B,V,0)])
    # Untested partners are varied only in the last row.
    yield mode('both',hit2+[(M*A*A,M*U*U-L*L,L*L),
                             (M*A*B,M*U*V-L*M,L*M),
                             (M*(B+z*A)**2,M*(V+z*U)**2-(M+z*L)**2,(M+z*L)**2)])


def checked(old,new,tag):
    return max(old[tag][0],new[tag][0])<=min(old[tag][1],new[tag][1])


class Both(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(scenarios(F(-24)))
        for i in range(-24*64+1,4*64+1):
            new=dict(scenarios(F(i,64)))
            assert checked(old,new,'open') or checked(old,new,'direct'),i
            for tag in new:
                if tag not in ('open','direct'):
                    assert checked(old,new,tag),(tag,i,old[tag],new[tag])
            old=new

    def test_charges(self):
        a,b,c=I('.69'),I('.27'),I('.04')
        self.assertEqual((a+2*b+3*c).a,F('1.35'))
        val=-a*(a/3).log()-b*(b/3).log()-c*c.log()
        self.assertGreater(val.a,F('2.828')-F('.242'))
        self.assertGreater((2*h(I('.21'))).a,F('1.444')+F('.038'))

    def test_fibers(self):
        # Two untested partners and tested padding. Every nonempty
        # increasing family decomposes into the claimed bundles.
        for bits in range(1,256):
            family={w for w in range(8) if (bits>>w)&1}
            if any((w|v) not in family for w in family for v in range(8)):
                continue
            if 0 in family:
                self.assertEqual(len(family),8)
            else:
                for w in family:
                    if not w&4:
                        self.assertNotEqual(w&3,0)
                        self.assertIn(w|4,family)
        for z in (F(1,5),F(1),F(3,2)):
            for y in (0,1):
                mass=lambda u:z**(u.bit_count()-1)
                words=[u for u in range(1,8) if y or u&1]
                for bit in (2,4):
                    self.assertEqual(sum(mass(u) for u in words if not u&bit),1+y+z)
