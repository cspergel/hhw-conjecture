"""Small checks for TRIMMED_PAIRS.md."""
from itertools import combinations
from unittest import TestCase


def swap(bits, pair):
    return bits^pair if (bits&pair).bit_count()==1 else bits


class Trimmed(TestCase):
    def test_prices(self):
        self.assertLess(.60+2.10*2**(-.95*3),1)
        self.assertLess((.6**(-.25)+2.1**(-.25))*2**(.016)/2,1)

    def test_orbits(self):
        # The first two clauses are virtual and actual, respectively.
        # Try both occupancies of singles on the actual layer.
        seen = set()
        for chosen in combinations(range(6),3):
            word = sum(1<<i for i in chosen)
            for y in chosen:
                d = word^(1<<y)
                for v in range(1,64,3):
                    if not v&d:
                        continue
                    for a in range(1,64,4):
                        if not a&word:
                            continue
                        clauses = [v,a]
                        pending = []
                        blocked = set()
                        for pair in (3,12,48):
                            if (word&pair).bit_count()!=1:
                                continue
                            new = [r&~pair if (r&pair).bit_count()==1 else r
                                   for r in clauses]
                            fail = [i for i,r in enumerate(new)
                                    if not r&(d if i==0 else word)]
                            if fail:
                                self.assertFalse(blocked.intersection(fail))
                                blocked.update(fail)
                            else:
                                pending.append(pair)
                                clauses = new
                            clauses.append(pair)
                            seen.add((len(pending),len(blocked)))
                            for flags in range(1<<len(pending)):
                                u,x = d,word
                                for i,p in enumerate(pending):
                                    if flags>>i&1:
                                        u,x = swap(u,p),swap(x,p)
                                self.assertTrue(u&v and x&a)
                                self.assertTrue(u&clauses[0])
                                self.assertTrue(all(x&r for r in clauses[1:]))
        self.assertTrue({(1,1),(2,0),(0,2)}<=seen)
