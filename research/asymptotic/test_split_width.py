"""Rational bounds and finite checks for SPLIT_WIDTH.md."""
from fractions import Fraction as F
from itertools import product
from unittest import TestCase
from test_padding_odds import log

# Each cell is (cut numerator over 100000, floor in thousandths).
# Columns are effective padding 0, .5, ..., up to the last listed threshold.
REAL = [
    [(41891,-166),(41003,-144),(40023,-120),(38942,-94),
     (37754,-66),(36450,-37),(35023,-5),(33467,30)],
    [(36834,-173),(35442,-141),(33924,-108),(32274,-72),
     (30490,-35),(28574,5)],
    [(29793,-166),(27829,-126),(25740,-85),(23542,-43),(21255,0)],
    [(21107,-157),(18757,-115),(16386,-74),(14040,-34),(11769,4)],
]
PRIVATE = [(34857,-434),(31589,-363),(28159,-292),(24624,-223),
           (21060,-157),(17559,-94),(14223,-37),(11153,14)]
P,Q = F(190984,10**6),F(809017,10**6)
ROOT = F(899455,10**6)


class Width(TestCase):
    def test_constants(self):
        self.assertLess((3-4*P)**2,5)
        self.assertGreater((4*Q-1)**2,5)
        self.assertGreater(ROOT*ROOT,Q)
        self.assertLess((2*Q/(2*Q+1-Q))**2,F(809016,10**6))
        self.assertLess((4*F(809016,10**6)-1)**2,5)
        for private,r,rows in [(0,j+1,v) for j,v in enumerate(REAL)]+[(1,4,PRIVATE)]:
            for k,(num,lower) in enumerate(rows):
                z=F(num,100000)
                self.assertLess(z,F(1,2))
                for ell in range(r+1):
                    y=Q**(r+k//2)*ROOT**(k%2)/2**ell
                    excess=1+log(1-z)+y*(log(z/(1-z))-private)-ell*P
                    self.assertGreater(excess,F(lower,1000),(private,r,k,ell))

    def test_packets(self):
        # Rational nearby p. Ratios below are symbolic in p before substitution.
        p=1-Q
        table={i:p**i.bit_count()*Q**(3-i.bit_count())*(2 if i==6 else 1)
               for i in range(1,8)}
        for bit in (1,2,4):
            for i in table:
                if not i&bit:
                    chance=table[i]/(table[i]+table[i|bit])
                    self.assertLessEqual(chance,ROOT if bit==1 else Q)
        good=sum(table[i] for i in (2,4,6))
        self.assertEqual(table[6]/good,p)
        self.assertEqual(table[2]/good,Q/2)

    def test_joint_miss(self):
        # Two fresh splits and a free label. Allow repeated old OR constraints.
        q=1-Q
        mass={i:q**i.bit_count()*Q**(3-i.bit_count())*(2 if i==6 else 1)
              for i in range(1,8)}
        candidates=[a+8*b+64*c for a,b,c in product(mass,mass,(0,1))]
        weights={i:mass[i&7]*mass[(i>>3)&7]*(q if i&64 else Q) for i in candidates}
        masks=[i for i in range(1,128) if (i&6) in (0,6) and (i&48) in (0,48)]
        for pivots in (0,1,8,9):
            ell=2-pivots.bit_count()
            for a,b in product(masks,repeat=2):
                pop=[i for i in candidates if i&9==pivots and i&a and i&b]
                total=sum(weights[i] for i in pop)
                miss=sum(weights[i] for i in pop if not i&(2+16+64))
                debt=sum(weights[i]*((i&7==6)+(i&56==48)) for i in pop)
                self.assertLessEqual(miss,total*Q**3/2**ell)
                self.assertEqual(debt,total*q*ell)

    def test_narrow(self):
        p0,q0=1-Q,1-P
        s0,s1=2*q0-1,2*Q-1
        self.assertGreater(2*q0*q0*((1-s1)*q0+p0*s0*q0/2),F(466,1000))
        self.assertLess(2*Q*Q*((1-s0)*Q+P*s1*Q/2),F(468,1000))
        self.assertGreater(2*s0*p0*p0,F(45,1000))
        y=F(466,1000)
        self.assertLess(1-y*log(1/y)-(1-y)*log(1/(1-y)),F(4,1000))
