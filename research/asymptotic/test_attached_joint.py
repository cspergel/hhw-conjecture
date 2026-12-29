"""Joint word checks for ATTACHED.md using integer product weights."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase


def guards():
    # Truth tables of nonempty increasing events on e1, e2, f.
    for g in range(128,256):
        if all(not g>>i&1 or all(g>>(i|j)&1 for j in (1,2,4))
               for i in range(8)):
            yield g


def words(parameters):
    weights=[1]
    for x in parameters:
        weights=[a*(1000-x) for a in weights]+[a*x for a in weights]
    # xbc, x-first-root, x'b'c', x'-second-root. Roots are 8 and 128.
    for w,a in enumerate(weights):
        if all(w&c for c in (7,9,112,144)):
            yield w,a,((w>>3)&1)+2*((w>>7)&1)+4*(w>>8)


def misses(table,g):
    a=[0]*512
    for w,value,k in table:
        if g>>k&1:a[w]=value
    for i in range(9):
        b=1<<i
        for j in range(512):
            if j&b:a[j]+=a[j^b]
    return a[::-1]


masks={0:1000,1:645,2:733,3:524,4:733,5:524,6:524,8:645,10:524,12:524,14:424}


class Joint(TestCase):
    def test_dependence(self):
        # (e1 or f) and (e2 or f)
        g=sum(1<<i for i in range(8) if i&5 and i&6)
        self.assertIn(g,list(guards()))
        m=misses(words([191]*9),g)
        self.assertGreater(m[136]*m[0],m[8]*m[128])
        self.assertGreater(m[34]*m[0],m[2]*m[32])
        # A single positive pair on the two roots gives the other sign.
        g=sum(1<<i for i in range(8) if i&3)
        m=misses(words([191]*9),g)
        self.assertLess(m[34]*m[0],m[2]*m[32])

    def test_net_debit(self):
        self.assertEqual(len(list(guards())),19)
        checked=0
        for pars in [(190,184,190,184,184),(197,222,197,222,222),
                     (190,222,197,184,102),(194,191,193,201,109)]:
            x,e,y,d,f=pars
            table=list(words([x]*3+[e]+[y]*3+[d,f]))
            for g in guards():
                m=misses(table,g)
                for i,j,k in product(masks,masks,(0,1)):
                    if not (i or j):continue
                    h=i+16*j+256*k
                    u=F(masks[i]*masks[j]*(1000-f if k else 1000),10**9)
                    self.assertLessEqual(m[h],u*m[0])
                    for mask,root in [(i,8),(j,128)]:
                        if mask not in (2,4):continue
                        # Subtract the positive part common to all misses.
                        # Remaining correction is for e defective and miss.
                        lhs=-1869*m[0]+8500*m[root]+8700*(m[h]-m[h|root])
                        rhs=(3614+8700*F(355,1000)*F(595,733)*u)*m[0]
                        self.assertLessEqual(lhs,rhs)
                    checked+=1
        self.assertEqual(checked,18240)

    def test_audit(self):
        # The expected sum of affine values can be recovered from
        # fired disclosures under any law, without root independence.
        p=F(1,10**6)
        for g in guards():
            m=misses(words([190]*3+[184]+[197]*3+[222,191]),g)
            for mask in (2,34,290):
                both=m[mask|136]
                once=m[mask|8]+m[mask|128]-2*both
                none=m[mask]-once-both
                self.assertGreaterEqual(min(none,once,both),0)
                observed=sum(p*v*(-6160+8700*k) for k,v in enumerate((none,once,both)))
                self.assertEqual(observed/p,-6160*m[mask]+8700*(m[mask|8]+m[mask|128]))
