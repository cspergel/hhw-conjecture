"""Finite checks for BEYOND_PAIRS.md. Bit masks represent sets."""
from itertools import combinations, product
from fractions import Fraction as Q
from unittest import TestCase

def certificate(yes,goods,n):
    pools={p&~goods for p in yes}
    if 0 in pools:return None
    minimal={p for p in pools if not any(q!=p and q&p==q for q in pools)}
    f=sum(p for p in minimal if p.bit_count()==1)
    h={p for p in minimal if p.bit_count()>=2}
    pairs={p for p in h if p.bit_count()==2}
    ob=(h-pairs)|{a|b for a,b in combinations(pairs,2) if a&b}
    r=min((x for x in range(1<<n) if all(x&o for o in ob)),key=int.bit_count)
    return f,r,[p for p in h if not p&r]

def realize(f,pairs,slots,bits,orient):
    x=f
    for i,p in enumerate(pairs):
        a=p&-p
        x|=p if bits>>i&1 else (a if orient>>i&1 else p^a)
    for i,s in enumerate(slots,len(pairs)):
        if bits>>i&1:x|=s
    return x

class Pairs(TestCase):
    def test_all_families(self):
        count=0
        for mask in range(1<<15):
            yes=[i+1 for i in range(15) if mask>>i&1]
            f,r,pairs=certificate(yes,0,4)
            self.assertFalse(f&r)
            self.assertLessEqual((f|r).bit_count()+len(pairs),len(yes))
            self.assertTrue(all(p.bit_count()==2 and not p&(r|f) for p in pairs))
            self.assertTrue(all(not a&b for a,b in combinations(pairs,2)))
            for x in range(16):
                if (f|r)&~x or not all(x&p for p in pairs):continue
                self.assertTrue(all(x&p for p in yes))
            count+=1
        print("all positive families on four labels",count)

    def test_collapses(self):
        for yes in combinations(range(1,32),3):
            for goods in range(32):
                c=certificate(yes,goods,5)
                if c is None:continue
                f,r,pairs=c
                self.assertFalse((f|r|sum(pairs))&goods)
                self.assertLessEqual((f|r).bit_count()+len(pairs),3)
                for p in yes:
                    self.assertTrue(p&(f|r) or any(a&p==a for a in pairs))

    def test_redemption(self):
        # Three virtual slots, one accessible slot. Include queries touching
        # several pending pairs. Test every assignment to remaining slots.
        pairs=[3,12,48]
        for query in range(128):
            if any(p&query==p for p in pairs):continue
            touched=[p for p in pairs if p&query]
            if not touched:continue
            p=touched[0]
            f=p&query
            rem=[a for a in pairs if a!=p]
            for bits,orient in product(range(16),range(4)):
                x=realize(f,rem,[p^f,64],bits,orient)
                self.assertEqual(x.bit_count(),3+bits.bit_count())
                self.assertTrue(x&query and all(x&a for a in pairs))

    def test_tail(self):
        for l in range(1,8):
            for u in range(l+1):
                pairs=[3<<(2*i) for i in range(u)]
                free=[1<<(2*u+i) for i in range(l-u)]
                for k in range(l+1):
                    bits=((1<<k)-1)<<(l-k)
                    images={realize(0,pairs,free,bits,j) for j in range(1<<u)}
                    self.assertEqual(len(images),1<<min(u,l-k))
                    self.assertTrue(all(x.bit_count()==u+k for x in images))
                    self.assertGreaterEqual(min(u,l-k),u-k)

    def test_prices(self):
        self.assertLess(4*Q('.023')+Q('.304')+Q(1,8)+Q(1,32),Q(2,3))
        for p in [Q(1,9),Q(1,6),Q(19,100)]:
            for c in range(1,5):
                mass=sum(p**x.bit_count()*(1-p)**(2*c-x.bit_count())
                         for x in range(1<<(2*c)) if all(x&(3<<(2*i)) for i in range(c)))
                self.assertEqual(mass,(2*p-p*p)**c)
                self.assertLess(mass,(2*p)**c)
