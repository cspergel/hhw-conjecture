"""Research tests for PAIR_REUSE.md."""
from test_two_pair_bound import census, cases, splits, survives, pools, clear
from test_three_pairs import child, edges, roots, remaining, six_misses
from test_six_census import key, prefixes
from test_forest_prefix import count, excluded
from itertools import permutations
from unittest import TestCase

hits = {
    '01021324': {28672:'M',4608:'M',144:'M',48:'H'},
    '01023435': {28672:'M',5120:'M',4352:'M',1152:'M',384:'M',160:'H',4112:'M'},
    '0203142325': {14336:'M',2560:'M',6272:'H',640:'H',192:'M',2080:'M',160:'M'}
}

def signature(p):
    # Complete incidence data, up to permuting the positive pools.
    return min(tuple(sorted(sum(1<<j for j,x in enumerate(order) if x>>i&1)
                            for i in range(24))) for order in permutations(p))


class Reuse(TestCase):
    def test_previous_miss(self):
        old = signature(six_misses['030415'][0])
        first = set(prefixes(False))|set(prefixes(True))
        target = key(5,[(0,1),(1,2),(3,4)],[1,4])
        for code in ['02031445','02132425']:
            origins = set()
            for core in (False,True):
                origins.update(roots(core)[2,edges(code)])
            self.assertEqual({signature(p) for p in origins if p is not None},{old})
            for v in range(2,6):
                keep = [i for i in range(6) if i!=v]
                e = [(keep.index(i),keep.index(j)) for i,j in edges(code) if v not in (i,j)]
                k = key(5,e,[0,1])
                if k in first:
                    self.assertEqual(k,target)

    def test_screen(self):
        for k,table in hits.items():
            self.assertEqual({q for q,m,h in splits(k) if survives(m,h)},set(table))

    def test_selected_answers(self):
        for k,table in hits.items():
            for q,side in table.items():
                with self.subTest(code=k,q=q):
                    n,p = child(26,pools(k),q,side)
                    for a,_,_ in remaining(n,p,16):
                        self.assertTrue(any(excluded(8,*child(n,p,a,t),15,7) for t in 'MH'),a)
                        clear()
