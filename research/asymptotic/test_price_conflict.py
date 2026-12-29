"""Rational checks for PRICE_CONFLICT.md."""
from unittest import TestCase
from test_marked_return import I,mu,W,F


z=F('0.1838254')
M=1+z
V=M*M
L=M+1
U=V+L
G=V+z*U
H=M+z*L


def odds(arms,leaf):
    # Last two labels are y and its leaf if present.
    v=1
    pairs=[]
    prod=F(1)
    for n in arms:
        pairs.append((0,v))
        pairs.extend((v,v+1+i) for i in range(n))
        v+=n+1
        prod*=z/(z+(z/M)**n)
    y=v
    pairs.append((0,y))
    if leaf:
        pairs.append((y,y+1))
    N=y+1+leaf
    count=[[0]*(N+1) for j in range(2)]
    masks=[(1<<a)|(1<<b) for a,b in pairs]
    for w in range(1<<N):
        if all(w&m for m in masks):
            count[(w>>y)&1][w.bit_count()]+=1
    s,t=[sum(c*z**k for k,c in enumerate(l)) for l in count]
    assert t/s==(M if leaf else z)*(z+prod)/z
    return t/s


class Conflict(TestCase):
    def test_incompatibility(self):
        assert __debug__
        w=odds([1,1,1,1,1,2],True)
        v=odds([0,1,3,3],False)
        self.assertTrue(z<v<w)
        T=F('3.744455')
        self.assertLess(I(T).log().b,(W+(mu-1)*I(z).log()).a)
        C=F('1.00004')
        self.assertGreater(I(C).log().a,F('.00005'))
        d=F('2.06055')
        self.assertGreater(d*d,C*2*max(G*G-H*H/M,H*H/M))
        self.assertGreater(H,2*z*L)
        self.assertGreater(2*M,L)
        R=C*max(2*(1+w)*V,4*w*M)
        theta=(v-z)/(w-z)
        hit=(1-theta)*d+theta*R
        for val in [4*M,2*(V+v*U),2*hit]:
            self.assertLess(C*val,(1+v)*T)
        print('odds',float(w),float(v),'opening upper',float(2*hit))

    def test_words(self):
        # x,b,c,y and second copy, then optional t.
        counts=[0]*4
        neg=[0]*3
        for w in range(16):
            if w&7 and w&9:
                counts[w.bit_count()-1]+=1
                if not w&2:
                    neg[w.bit_count()-1]+=1
        self.assertEqual(sum(a*z**k for k,a in enumerate(counts)),G)
        self.assertEqual(sum(a*z**k for k,a in enumerate(neg)),H)
        o=[F(0)]*2
        for w in range(512):
            if all(w&mask for mask in (7,9,112,144)):
                o[int(bool(w&(2+32+256)))]+=z**(w.bit_count()-2)
        self.assertEqual(o,[H*H,M*G*G-H*H])
