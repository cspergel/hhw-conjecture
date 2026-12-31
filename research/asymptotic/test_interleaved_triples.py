"""Rational interval checks for the interleaved-triples obstruction."""
from unittest import TestCase
from test_forest_clocks import Q, log


def valid(lo,hi):
    q=1-lo
    f,g=1-q*q,1-q**3
    h=1-q**3/(1+q)

    def u(i):
        return i*log(f)/2+log(1-q**3/(1+q)**i/h**(i-1))

    A=log(g*g-q*q*f*f)
    D=min(u(2),(u(1)+u(3))/2)
    for r in (Q(38,109),Q(1,2),Q(3,4),Q(1)):
        k=min(r,Q(1,4)+r/2)
        e=(38-9*r)/100
        for v in (e,min(2*e,k)):
            mass=(k-v)*log(g)+(v-e)*A+(2*e-v)*D
            bound=r+e+log(1/hi)+(2-3*r+3*k)*log(1/q)+mass
            if bound<=Q(3001,1000):
                return False
    return True


def cover(l,h):
    if valid(l,h):
        return 1
    if h-l<Q(1,10**7):
        raise AssertionError((l,h))
    m=(l+h)/2
    return cover(l,m)+cover(m,h)


class ForestBarrier(TestCase):
    def test_cover(self):
        self.assertEqual(cover(Q(1,200),Q(7,10)),798)
        self.assertGreater(log(Q(199))/4+Q(129,100),Q(3001,1000))

    def test_small_components(self):
        # Disjoint triples, distinct ports. Verify probability bounds
        # directly on all words of each of these shapes.
        for k,links in [(2,[9]),(3,[9,80]),(4,[9,80,640]),
                        (4,[9,66,516]),(4,[9,576])]:
            rows=[7<<(3*i) for i in range(k)]+links
            coeff=[0]*(3*k+1)
            for w in range(1<<(3*k)):
                if all(w&r for r in rows):
                    coeff[w.bit_count()]+=1
            self.assertGreater(coeff[k],0)
            self.assertFalse(any(coeff[:k]))
            for j in range(1,3*k):
                self.assertGreaterEqual(coeff[j]**2,coeff[j-1]*coeff[j+1])
            for p in (Q(1,200),Q(1,5),Q(7,10)):
                q=1-p
                f,g=1-q*q,1-q**3
                h=1-q**3/(1+q)
                def ratio(i):
                    return 1-q**3/(1+q)**i/h**(i-1)
                prob=sum(n*p**i*q**(3*k-i) for i,n in enumerate(coeff))
                pair=g*g-q*q*f*f
                step_sq=f*f*min(ratio(2)**2,ratio(1)*ratio(3))
                trees=k-len(links)
                self.assertGreaterEqual(prob**2,pair**(2*trees)*step_sq**(k-2*trees))

    def test_chain(self):
        from itertools import product
        for n in range(2,9):
            hits=[x for x in product(range(3),repeat=n)
                  if all(a==2 or b==0 for a,b in zip(x,x[1:]))]
            self.assertEqual(sorted(map(sum,hits)),list(range(2*n+1)))
            for x in hits:
                for i,a in enumerate(x,1):
                    self.assertEqual(a==2,sum(x)>=2*i)
                    self.assertEqual(a==0,sum(x)<=2*i-2)

    def test_repeated_ports(self):
        from itertools import product
        for deg in range(1,4):
            for ports in product(range(3),repeat=deg):
                for needed in range(1<<deg):
                    mask=sum(1<<i for i in set(ports[j] for j in range(deg)
                                                if needed>>j&1))
                    for weight in (1,2,3):
                        words=[w for w in range(1,8) if w.bit_count()==weight]
                        self.assertGreaterEqual(sum(w&mask==mask for w in words),
                                                sum(w&needed==needed for w in words))
