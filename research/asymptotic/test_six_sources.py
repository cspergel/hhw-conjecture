"""Exact inequality checks and finite padded-source experiments for SIX_SOURCES."""
from fractions import Fraction as Q
from itertools import product
from unittest import TestCase

def mass(p):
    return p**2+p**3-p**5

class SixSources(TestCase):
    def test_budget(self):
        z=Q('.50954')
        s=1-z
        R=z/s
        r=Q('1.0322')
        A=Q('2.465')
        q=Q('.816')
        self.assertLess(2-A*z+A*A/3808,Q('.746'))
        self.assertLess(3-A*z-24*(z-Q('.4571'))+(A+24)**2/3808,Q('.746'))
        for k in range(4,8):
            h=1-q**k
            self.assertLess((k if k<7 else 4+24*q)-A*h-952*(h-z)**2,Q('.746'))
        w=Q('.0012')
        self.assertGreater(w*Q('.054'),Q('.000064'))
        self.assertLess(w*10,Q('.03'))
        self.assertEqual(w*Q('4.5'),Q('.0054'))
        self.assertGreater(s**100,Q(1,2)**103)
        self.assertGreater(R**5000*s**27,r**5000)
        self.assertGreater(R**4,1+Q('.164'))
        self.assertGreater(R**6,Q('1.185'))
        self.assertLess((Q('1.185')*R**2/r**8*(R/r)**2)**20*s,1)
        p=Q('.1842')
        ratio=(1+p-p**3)/R**4
        self.assertLess(ratio**500*s**9,1)
        self.assertLess(ratio**2500*s**44,1)
        self.assertGreater(mass(Q('.184')),Q('.5844')**6)
        self.assertGreater(mass(Q('.164')),Q('.561')**6)
        for p0,low in [(Q('.184'),Q('.62')),(Q('.164'),Q('.60'))]:
            self.assertGreater(p0,low**4)
        for n,low in [(6,Q('.5844')),(4,Q('.62')),(1,Q('.89'))]:
            self.assertGreater((Q(100,103)-w*340)*n*Q('2.8')*(low-z)**2,Q('.05'))
        for n,low in [(6,Q('.561')),(4,Q('.60')),(1,Q('.89'))]:
            self.assertGreater(Q(100,103)*n*Q('2.8')*(low-z)**2,Q('.018'))

    def test_products(self):
        # Integer Bernoulli weights at p=23/125. Two distinct padding labels.
        # Table of product masses of all subfamilies of the six queries.
        from functools import cache
        edges=[(1<<x)|(1<<y) for x in (0,1) for y in (2,3,4)]
        @cache
        def event(clauses):
            return sum(23**g.bit_count()*102**(7-g.bit_count()) for g in range(128)
                       if all(g&e for e in clauses))
        H=event(tuple(edges))
        count=0
        for pads in product(range(4),repeat=6):
            sources=tuple(e|(a<<5) for e,a in zip(edges,pads))
            for initial in (0,2):
                if initial and (pads[0] or pads[1]):continue
                for time in (2,4,6):
                    # Remove one padding label after 'time' hits. Later queries
                    # omit that label. The other padding label goes at the end.
                    start=event(tuple(edges[:initial]))
                    num=den=1
                    for i in range(initial,6):
                        mask=127 if i<time else 95
                        pool=tuple(e&mask for e in sources[:i+1])
                        num*=event(pool)
                        den*=event(pool[:-1])
                    self.assertGreaterEqual(num*start,den*H)
                    count+=1
        print('six-source product checks',count)

