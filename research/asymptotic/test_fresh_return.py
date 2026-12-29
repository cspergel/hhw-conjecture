"""Finite checks for FRESH_RETURN.md. Run with assertions enabled."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,checked,mu,W,half


def tables(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))
    M=1+z
    V=M*M
    L=2+z
    U=V+L
    D=B+z*A
    G=V+z*U
    H=M+z*L

    def interval(rows,factor,lo=half):
        hi=F(1)
        for i,j,k in rows:
            x=2*(j-k)
            b=F(factor)*i-2*k
            if x>0:
                lo=max(lo,b/x)
            elif x<0:
                hi=min(hi,b/x)
            elif b>0:
                lo=2
        return lo,hi

    # Project just the fresh pair.
    active=(A*T,U*U-L*L,2*M*L)
    for name,k in [('x',z*L),('b',H)]:
        yield name,interval([active,(D*T,G*U-k*L,2*M*k)],
                            '1.063' if name=='x' else '1.018')
    # A private set at one pad or at both.
    for tag,n,h,c,p in [('xp',4,1,0,1),('bp',2,1,0,0),
                        ('bt',5,1,1,0),('tu',8,2,0,0)]:
        s=M**n-1
        r=(M**(n+h)-1)*M**c
        rows=[]
        for i,j,k,l in [(A,U,L,2*M if p else L),
                        (B,V,0 if p else M,0 if p else M)]:
            rows.extend([(i*r,j*r-k*s,l*s),(i,j,0)])
        yield tag,interval(rows,'1.0011')
    # Companion and own partner with a private set.
    s=M**5-1
    r=z*M**5
    yield 'own',interval([(B*s+A*r,(V-M)*s+U*r,0),(A,U,0)],
                         '1.039',F(1))


class FreshReturn(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(tables(F(-24)))
        for i in range(-24*128+1,4*128+1):
            new=dict(tables(F(i,128)))
            for tag in new:
                assert checked(old,new,tag),(i,tag,old[tag],new[tag])
            old=new
        for f,v in [('1.063','.085'),('1.018','.024'),
                    ('1.0011','.0005'),('1.039','.05')]:
            self.assertGreater(F(f),power(F(v))*F('1.0005'))

    def test_queries(self):
        for z in (F(1,8),F(1,3),F(3)):
            M=1+z
            L=M+1
            V=M*M
            U=L+V
            for mask in (1,2):
                for y in (0,1):
                    j=k=0
                    for w in range(1,8):
                        if not (w&1 or y):
                            continue
                        for f in range(1,8):
                            v=z**(w.bit_count()+f.bit_count()-2)
                            if w&mask or f&1:
                                j+=v
                            elif f&2:
                                k+=2*v
                    m=L if y else (0 if mask==1 else M)
                    self.assertEqual((j,k),((U if y else V)*U-m*L,2*M*m))

    def test_private(self):
        for z in (F(1,7),F(1,4),F(1)):
            M=1+z
            for h,c,n in ((1,0,4),(1,0,2),(1,1,5),(2,0,8)):
                q=(M**n-1)/((M**(n+h)-1)*M**c)
                for size in range(1,n+1):
                    good=total=0
                    for w in range(1<<(size+h+c)):
                        if not w>>c:
                            continue
                        a=z**w.bit_count()
                        total+=a
                        if w%(1<<(h+c))==0:
                            good+=a
                    self.assertLessEqual(good,q*total)
