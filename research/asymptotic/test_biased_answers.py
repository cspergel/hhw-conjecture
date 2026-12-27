from fractions import Fraction as Q
from unittest import TestCase
from itertools import combinations

def F(p,j):return p+(1-p)*p**j

class Biased(TestCase):
    def test_integer_bounds(self):
        z=Q('.50954')
        s=1-z
        R=z/s
        a,b=Q('.1841491'),Q('.18415')
        self.assertLess(F(Q(1,9),2),R**2*s**3)
        self.assertLess(F(a,2)**7,R**14*s**16)
        self.assertGreater(F(b,2)**7,R**14*s**16)
        self.assertGreater(R**7*s**17,b**7)
        self.assertLess(R**7*s**17,Q('.185')**7)
        self.assertLess(F(b,3)**7,R**21*s**17)
        self.assertGreater(Q('2.5')*(1+Q(8,81)),
                           2*(1+Q('.185')**2)*(1+2*Q('.185')-3*Q('.185')**2))
        self.assertLess(Q('2.5')*F(b,2),1-b)
        # -ln s via positive terms in 2 atanh((1-s)/(1+s)).
        x=(1-s)/(1+s)
        self.assertGreater(2*sum(x**i/i for i in (1,3,5,7)),Q('.71'))
        self.assertLess((1-a)**7,s**2*(1+Q('.71')*Q('.000032'))**7)

    def test_source_counts(self):
        # n=5, one input fork, arbitrary new positives and negatives.
        checks=0
        for hits in combinations(range(1,32),3):
            for no in range(32):
                residual={e&~no for e in (3,5,*hits)}
                if 0 in residual:continue
                minimal={e for e in residual if not any(f!=e and f&e==f for f in residual)}
                singles=sum(e.bit_count()==1 for e in minimal)
                for r in (0,1,2,4,8,16):
                    pairs=[e for e in minimal if not r&e and e.bit_count()==2]
                    if any(e.bit_count()>2 and not e&r for e in minimal):continue
                    count=singles
                    while pairs:
                        sums=[sum(bool(e&(1<<i)) for e in pairs) for i in range(5)]
                        x=1<<sums.index(max(sums))
                        star=[e for e in pairs if e&x]
                        pairs=[e for e in pairs if not e&x]
                        if any(e&f for e in pairs for f in star):break
                        count+=min(3,len(star))
                    else:
                        self.assertLessEqual(count,2+len(hits))
                        checks+=1
        print('source certificates',checks)

