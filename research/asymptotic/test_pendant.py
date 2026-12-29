"""Independent exact minimax checks for PENDANT.md, standard library."""
from functools import lru_cache
from unittest import TestCase


def layer(n,d):
    return [i for i in range(1<<n) if i.bit_count()==d]


def game(n,d):
    words=layer(n,d)
    queries={sum(1<<i for i,w in enumerate(words) if w&q)
             for q in range(1,1<<n)}

    @lru_cache(None)
    def height(s):
        if not s&(s-1):
            return 0
        lower=(s.bit_count()-1).bit_length()
        best=n
        splits={s&q for q in queries}
        for a in sorted(splits,key=lambda x:abs(2*x.bit_count()-s.bit_count())):
            b=s^a
            if not a or not b:
                continue
            if a.bit_count()<b.bit_count():
                a,b=b,a
            if 1+(a.bit_count()-1).bit_length()>=best:
                continue
            l=height(a)
            if l+1>=best:
                continue
            best=min(best,1+max(l,height(b)))
            if best==lower:
                break
        assert lower<=best<n
        return best

    return words,height


class Pendant(TestCase):
    def test_all_families(self):
        count=0
        for n in range(1,6):
            for d in range(n):
                words,h=game(n,d)
                lifted,H=game(n+1,d+1)
                # y=bit 0 by symmetry, x=bit n. Generate the
                # minimal upward extension, before using any recurrence.
                pool=1+(1<<n)
                rows=[sum(1<<i for i,v in enumerate(lifted)
                          if v&pool and v&w==w) for w in words]
                for family in range(1,1<<len(words)):
                    big=0
                    for i,row in enumerate(rows):
                        if family>>i&1:
                            big|=row
                    self.assertGreaterEqual(H(big),1+h(family),(n,d,family))
                    count+=1
                h.cache_clear()
                H.cache_clear()
        print("Nonempty pendant families",count)

    def test_all_defective_exception(self):
        self.assertEqual(game(1,1)[1](1),game(2,2)[1](1))
