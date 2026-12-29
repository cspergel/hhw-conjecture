"""Support and opening checks for DISTINCT_PARTNERS.md."""
from itertools import product
from unittest import TestCase
from fractions import Fraction as F
from test_three_labels import W,mu,da,df,m,power

up=F(10**12+1,10**12)


def check(d):
    z=power(d)
    t=z*up
    b=power(df+m*d)
    a=power(da.a+min((mu.a-1)*d,(mu.b-1)*d))
    B=b*up
    A=power(da.b+max((mu.a-1)*d,(mu.b-1)*d))*up
    T=power(W.b+max((mu.a-1)*d,(mu.b-1)*d))*up
    assert a>B
    U=3+3*z+z*z
    V=(1+z)**2
    pad=(1+z)**2-1

    def ok(tag,num,den):
        # Numerator given on a scale of 100.
        assert 10*num>1001*den,(d,tag,float(num/den)/100)

    # A hit in the padding alone. All u here are at least .65.
    for group,cost in ((U,A),(V,B)):
        ok('hit',130*group,cost)
        for other,price in ((U,A),(V,B)):
            ok('double hit',160*group*other,cost*price)

    # Fresh with at least two, or with one linked partner.
    ok('fresh 2',2*(72*(V+pad*U)+28*2*(1+z)),(1+t)**2*T)
    ok('fresh linked',2*(90*(b*V+z*a*U)+10*2*b*(1+z)),(B+t*A)*T)

    for f,(word,cost,miss,hit) in enumerate(((U,A,2+z,V),(V,B,1+z,z*(1+z)))):
        # One waiting triple and another group's partner.
        ok('outside',2*(76*(b*hit+z*a*word)+24*miss*V),(B+t*A)*cost)
        # x tested when F, miss impossible
        if f:
            ok('outside forced',152*word,cost)

        # Two assigned labels with a link to another group.
        ok('two outside',2*(77*(b*hit+(z*b+z*a+z*z*a)*word)+23*b*miss),
           (1+t)*(B+t*A)*cost)

        # Two singles, one linked to its own partner.
        ok('own plus second',2*(81*((word*V-miss*(1+z))+z*U*word)+19*miss*(1+z)),
           (B+t*A)*cost)

        for word2,cost2,miss2 in ((U,A,2+z),(V,B,1+z)):
            ok('outside plus second',
               2*(91*(b*(word*word2-miss*miss2)+z*a*word*word2)+9*b*miss*miss2),
               (B+t*A)*cost*cost2)
            if word==U or word2==U:
                ok('two with A',200*((word*word2-miss*miss2)+z*word*word2),
                   (1+t)*cost*cost2)
    ok('two forced selection',200*V*V,B*B)
    # Own link plus one assigned label.
    ok('own and extra',2*(65*(z*(1+z)+z*V+z*(1+z)*U)+35*(1+z)),
       (B+t*A)*(1+t))


class Partners(TestCase):
    def test_grid(self):
        assert __debug__
        for i in range(-24*64,4*64+1):
            check(F(i,64))

    def test_miss_families(self):
        # Query b and assigned y. If y=0 forces x, b miss leaves c free.
        for other in (False,True):
            for bit in (1,2,4):
                old=[v for v in range(1,8) if not other or v&1]
                for z in (F(1,5),F(3)):
                    miss=sum(z**(v.bit_count()-1) for v in old if not bit&v)
                    self.assertEqual(miss,(0 if bit==1 else 1+z) if other else 2+z)
                    # A second group forced by y can always be assigned.
                    self.assertEqual(sum(z**(w.bit_count()-1) for w in range(1,8)
                                         if w&1),(1+z)**2)

    def test_increasing(self):
        # Every trigger has a separate partner.
        for n in range(1,5):
            for wires in product((-1,*range(n)),repeat=2):
                if wires[0]>=0 and wires[0]==wires[1]:
                    continue
                for lo in range(1<<n):
                    for hi in range(1<<n):
                        if lo&~hi:
                            continue
                        low={i for i,y in enumerate(wires) if y>=0 and not lo>>y&1}
                        high={i for i,y in enumerate(wires) if y>=0 and not hi>>y&1}
                        self.assertTrue(high<=low)
                        self.assertLessEqual(len(low-high),(lo^hi).bit_count())
