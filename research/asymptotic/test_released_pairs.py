"""Exact endpoint checks for RELEASED_PAIRS.md."""
from fractions import Fraction as F
from unittest import TestCase
from test_two_partners import power,checked,half,guard


def tables(d):
    z=power(d)
    A=power(F('2.828')+F('.35')*d)
    B=power(F('1.444')+F('.42')*d)
    M=1+z
    V=M*M
    L=2+z
    U=V+L
    D=B+z*A

    def intervals(rows,factor):
        lo=F(0)
        hi=F(1)
        for i,j,k in rows:
            slope=2*(j-k)
            offset=F(factor)*i-2*k
            if slope>0:
                lo=max(lo,offset/slope)
            elif slope<0:
                hi=min(hi,offset/slope)
            elif offset>0:
                lo=2
        return lo,hi

    for n,f in [(1,'.9995'),(2,'1.052')]:
        g=(2*M)**n
        s=L**n
        yield n,intervals([(A*s,V*s,2*M*g),
                           (D*s,V*M*s,2*z*M*g)],f)
    yield 'pad',intervals([(M*A*L**2,(M*U-L)*L**2,(2*M)**3),
                            (B,V,0),(A,U,0)],'1.008')
    yield 'own',intervals([(A*L**4,U*(2*M)**4,0),
                            (D*L**4,z*U*(2*M)**4,M*L**4)],'1.021')
    # Four arms. No query depth, so divide both outputs by two.
    yield 'stop',intervals([(A*L**4,half*U*(2*M)**4,half*U*L**4),
                 (B*M**4+z*A*L**4,half*z*U*(2*M)**4,
                  half*(V*M**4+z*U*L**4))],'1.022')


class Released(TestCase):
    def test_grid(self):
        assert __debug__
        old=dict(tables(F(-24)))
        for i in range(-24*128+1,4*128+1):
            new=dict(tables(F(i,128)))
            for tag in new:
                assert checked(old,new,tag),(i,tag,old[tag],new[tag])
            old=new
        self.assertGreater(guard,power(F('.001'))*F('1.00014'))
        self.assertGreater(F('.9995')*power(F('.0009')),F('1.00007'))
        for f,v in [('1.052','.07'),('1.008','.01'),
                    ('1.021','.028'),('1.022','.03')]:
            self.assertGreater(F(f),power(F(v))*F('1.0003'))

    def test_release(self):
        for z in (F('0.1'),F('0.3'),F(2)):
            M=1+z
            L=2+z
            for k in range(1,5):
                pairs=[3<<(2*i) for i in range(k)]
                first=sum(1<<(2*i) for i in range(k))
                words=[w for w in range(4**k) if all(w&p for p in pairs)]
                mass=lambda a:sum(z**w.bit_count() for w in a)
                self.assertEqual(mass(words),(z*L)**k)
                self.assertEqual(mass(w for w in words if w&first==first),
                                 (z*M)**k)
                self.assertEqual(2**k*mass(w for w in words if w&first==first),
                                 (2*z*M)**k)
