"""Exact checks for FOUR_EXCESS.md using all OR tests."""
from functools import lru_cache
from unittest import TestCase
from test_cross_or_miss import count, exact, layer, model, tile


def decision(k,g,b,h):
    n=k+g+len(b)
    masks=[((1<<w)-1)<<sum(b[:i]) for i,w in enumerate(b)]
    words=[w for w in layer(n,k+len(b)) if all(w&p for p in masks)]
    yes=[sum(1<<i for i,w in enumerate(words) if w&q) for q in range(1,1<<n)]
    @lru_cache(None)
    def ok(f,t):
        if f.bit_count()<=1:return True
        if f.bit_count()>1<<t:return False
        m=1<<(t-1)
        lo=max(1,f.bit_count()-m)
        # Equal splits are tried first. Both children must fit in m.
        cuts={u for x in yes if lo<=(u:=f&x).bit_count()<=m}
        for a in sorted(cuts,key=lambda y:abs(2*y.bit_count()-f.bit_count())):
            if a==f:continue
            z=a^f
            if z.bit_count()>a.bit_count():a,z=z,a
            if ok(a,t-1) and ok(z,t-1):return True
        return False
    root=(1<<len(words))-1
    return ok(root,h+len(b))


class Four(TestCase):
    def test_layers(self):
        for g,h,result in [(4,5,[True]*3),(5,5,[False]*3),
                           (6,6,[True,True,False])]:
            self.assertEqual(exact(g+2,2,[]),h)
            for b,tight in zip([(5,),(4,3),(3,3,3)],result):
                self.assertEqual(decision(2,g,b,h),tight)
                if not tight:
                    self.assertEqual(h+len(b)+1,2+g+len(b)-1)

    def test_window(self):
        seen=0
        for d in range(20,521):
            for g in range(20,2*d+1):
                if not tile(model,d,2*d-g):
                    continue
                seen+=1
                t=model(d,d+g)
                for b in range(5):
                    for r in range(7):
                        k=d-2*b-r
                        G=g-2*b
                        H=t-5*b-2*r
                        for j in range(3):
                            self.assertEqual(model(k,k+G-j),H-int(j==2 and r>=2))
                    for pools in [(6,),(5,3),(4,4),(4,3,3),(3,3,3,3)]:
                        D=k+len(pools)
                        self.assertLessEqual(count(D+G,D,pools),1<<(H+len(pools)))
        self.assertEqual(seen,9)

    def test_representatives(self):
        # Component partitions of three original triples after one
        # or two links. -1 means none of them was shortened.
        from itertools import product
        for groups in [((0,1),(2,)),((0,1,2),)]:
            for short in (-1,0,1,2):
                choices=[tuple(x for x in group if x!=short)
                         for group in groups if group!=(short,)]
                reps=list(product(*choices))
                self.assertEqual(set().union(*map(set,reps)),set(range(3))-{short})
                self.assertTrue(all(len(R)>=1 for R in reps))
