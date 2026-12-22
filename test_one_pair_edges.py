"""Research checks for ONE_PAIR_EDGES.md."""
from itertools import product
from unittest import TestCase
from test_three_pairs import census, pools, child, remaining, survives, edges
from test_forest_prefix import count, excluded

# Number passing capacity, then masks surviving six child levels and
# the seventh answer to use in the continuation proof.
rows = {
    '01021314': (8,{}),
    '01021324': (11,{}),
    '01122324': (16,{8208:'H',96:'M',288:'M',24608:'H',57344:'M'}),
    '01122334': (20,{288:'M',384:'H',9216:'M',57344:'M'}),
    '01122345': (16,{544:'H',2080:'H',57344:'M'}),
    '01123435': (17,{544:'H',2080:'H',768:'H',2304:'H',57344:'M'}),
    '01232425': (11,{}),
    '01232434': (19,{}),
    '01232435': (12,{}),
    '010234': (16,{640:'H',114688:'M'}),
}


def splits(code):
    p = pools(code,1)
    high = max(x.bit_length() for x in p)
    shared = (1<<len(edges(code)))-1
    choices = []
    for pool in p:
        private = pool & ~shared
        choices.append([0,private & -private] if private else [0])
    for selected in product(*choices):
        for j in range(27-high):
            q = sum(selected) | (((1<<j)-1)<<high)
            if not q:
                continue
            m,h = child(26,p,q,'M'),child(26,p,q,'H')
            if max(count(8,*m),count(8,*h))<=65536:
                yield q,m,h


class OnePair(TestCase):
    def test_cover(self):
        old = set(census(1))
        self.assertEqual(len(old),19)
        self.assertTrue(set(rows)<=old)
        self.assertEqual(len([k for k in old if len(k)==8]),9)
        self.assertTrue(all(len(k)<=6 for k in old-rows.keys()))
        for k in rows:
            # No vertex meets every edge, so no private double is possible.
            self.assertFalse(set.intersection(*map(set,edges(k))))
            self.assertGreater(count(8,26,pools(k,1)),65536)

    def test_first(self):
        for k,(size,answers) in rows.items():
            with self.subTest(code=k):
                menu = list(splits(k))
                self.assertEqual(len(menu),size)
                self.assertEqual({q for q,m,h in menu if survives(m,h)},set(answers))

    def test_followups(self):
        for k,(_,answers) in rows.items():
            for q,side in answers.items():
                with self.subTest(code=k,q=q):
                    n,p = child(26,pools(k,1),q,side)
                    pending = list(remaining(n,p,16))
                    if (k,q)==('01122334',9216):
                        self.assertEqual(pending,[(1024,23462,29527)])
                        self.assertTrue(excluded(8,*child(n,p,1024,'H'),15,7))
                    else:
                        self.assertEqual(pending,[])

    def test_extra(self):
        # Symmetry after screening is used only for explicitly checked orbits.
        self.check_more('010213',{24:'H',72:'M',49160:'M',80:'H',49168:'H',
                         16448:'M',16640:'M',114688:'M'},
                        {18432:16640},
                        {72:[28672],49160:[8200,8224,8320,9216],16640:[256]})

    def check_more(self,k,answers,twins,extra):
        p = pools(k,1)
        self.assertFalse(set.intersection(*map(set,edges(k))))
        self.assertEqual({q for q,m,h in splits(k) if survives(m,h)},set(answers)|set(twins))
        from itertools import permutations
        def signature(query,order):
            return sorted((bool(query>>i&1),tuple(bool(p[j]>>i&1) for j in order))
                          for i in range(26))
        for q,other in twins.items():
            ref = signature(q,range(6))
            self.assertTrue(any(signature(other,(0,)+perm)==ref for perm in permutations(range(1,6))))
        for q,side in answers.items():
            with self.subTest(k=k,q=q):
                n,s = child(26,p,q,side)
                left = {a for a,_,_ in remaining(n,s,16)}
                self.assertEqual(left,set(extra.get(q,[])))
                for a in left:
                    if (k,q,a)==('012345',320,49168):
                        state = child(n,s,a,'H')
                        self.assertEqual(list(remaining(*state,15)),[(212992,14194,15934)])
                        self.assertTrue(excluded(8,*child(*state,212992,'H'),14,7))
                        count.cache_clear()
                        excluded.cache_clear()
                        continue
                    answer = 'H' if (k,q)==('010213',16640) else 'M'
                    sub = child(n,s,a,answer)
                    self.assertTrue(excluded(8,*sub,15,7))
                    count.cache_clear()
                    excluded.cache_clear()


    def test_matching(self):
        same = [2056,2080,2176,2560]
        self.check_more('012345',{24:'M',16392:'M',80:'H',320:'H',114688:'M'},
                        {272:80,1040:80,4112:80,5120:320},
                        {24:same,16392:same,80:[49280,5120],320:[49168]})
