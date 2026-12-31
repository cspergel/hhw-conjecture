"""Local checks for RECHARGE.md. No decision tree or lifting oracle."""
from fractions import Fraction as F
from itertools import combinations
from unittest import TestCase

class Recharge(TestCase):
    def test_prices(self):
        self.assertGreater(2**139, F(13,2)**50)
        self.assertGreater(F(22,13)**4,8)
        self.assertGreater(F(2*10,13)**5,8)
        self.assertGreater(F(2*9,13)**5,4)
        self.assertGreater(F(2*8,13)**4,2)
        self.assertGreater(F(2*7,13)**10,2)
        self.assertGreater(F(55,100)*F(278,100),1)
        self.assertGreater(1-(2+2*F(53,100))/12-F(13,12*10**8), F(7449,10000))

    def test_layers(self):
        # All pairs of nonempty rows, overlapping allowed. Several
        # exterior weights occur in one sum. Bit swaps preserve them.
        for n in range(2,6):
            for rows in [(),*((r,) for r in range(1,1<<n)),
                         *combinations(range(1,1<<n),2)]:
                touched=0
                for row in rows:
                    touched |= row
                bits=[1<<i for i in range(n)]
                free=[x for x in bits if not x&touched]
                for k in range(n+2):
                    words={a:(1,4,2)[k-a.bit_count()] for a in range(1<<n)
                           if 0<=k-a.bit_count()<=2 and all(a&r for r in rows)}
                    z=sum(words.values())
                    if not z:
                        continue
                    m={x:sum(w for a,w in words.items() if a&x) for x in bits}
                    for x in free:
                        self.assertLessEqual(m[x],min(m.values()))
                    for x in bits:
                        kept=[r for r in rows if not r&x]
                        total=0
                        for a in range(1<<n):
                            j=k-1-a.bit_count()
                            if a&x or not 0<=j<=2 or not all(a&r for r in kept):
                                continue
                            total+=(1,4,2)[j]
                            self.assertTrue(all((a|x)&r for r in rows))
                        self.assertEqual(total,m[x])
                    for x,y in combinations(bits,2):
                        a00=sum(w for a,w in words.items() if not a&(x|y))
                        if 13*max(m[x],m[y])<z:
                            self.assertGreater(13*a00,11*z)
                        if x in free and y in free:
                            self.assertEqual(m[x],m[y])
                            for a in words:
                                if a&x and not a&y:
                                    self.assertEqual(words[a],words[a^x^y])

    def test_repeated_contact(self):
        # Shortening does not create fresh indices. Fixing retires
        # every incident row, including duplicates after shortening.
        rows={0:7,1:11,2:12,3:20}
        rows={i:r&~3 for i,r in rows.items()}
        paid=[]
        for x in (4,8,16):
            incident=[i for i,r in rows.items() if x&r]
            if incident:
                paid.append(incident[0])
                rows={i:r for i,r in rows.items() if not r&x}
        self.assertEqual(paid,[0,1])
        self.assertFalse(rows)
