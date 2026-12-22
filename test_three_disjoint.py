"""Research tests for THREE_DISJOINT.md."""
from unittest import TestCase
from test_pair_reuse import census, cases, hits, edges, prefixes, key, clear
from test_three_pairs import child
from test_forest_prefix import count, excluded
from math import comb

P = (7,56,448)


def fresh(j):
    return 512*((1<<j)-1)


class Disjoint(TestCase):
    def test_origins(self):
        allowed = set(prefixes(False))|set(prefixes(True))
        forced = set()
        for code in set(census(2))-cases.keys()-hits.keys()-{'02031445','02132425'}:
            origins = set()
            for v in range(6):
                keep = [i for i in range(6) if i!=v]
                e = [(keep.index(i),keep.index(j)) for i,j in edges(code) if v not in (i,j)]
                k = key(5,e,[keep.index(i) for i in (0,1) if i!=v])
                if k in allowed:
                    origins.add(k)
            if origins=={(1,((0,1),))}:
                forced.add(code)
        self.assertEqual(forced,{'0102','010213','02','0212','0213'})

    def test_boundaries(self):
        # A failure on a miss excludes subsets, one on a hit excludes supersets.
        for n,budget,checks in [
            (21,15,[(fresh(2),'M',6),(1,'M',4),(3,'H',2),(9,'H',6),
                    (1+fresh(2),'H',6),(fresh(4),'H',4),
                    (fresh(3),'H',6),(1+fresh(1),'H',8)]),
            (23,16,[(1,'M',6),(3,'H',4),(73,'H',7),(9+fresh(2),'H',6),
                    (1+fresh(4),'H',6),(fresh(5),'H',6)])]:
            for q,answer,d in checks:
                with self.subTest(n=n,q=q):
                    self.assertTrue(excluded(7,*child(n,P,q,answer),budget,d))
                    clear()
        self.assertEqual(child(23,P,fresh(2),'M')[0],21)
        self.assertEqual(set(child(23,P,fresh(2),'M')[1]),set(P))

    def test_counts(self):
        def total(n):
            return sum((-1)**i*comb(3,i)*comb(n-3*i,7) for i in range(4))
        for n,t in [(21,39321),(23,67509)]:
            self.assertEqual(count(7,n,P),t)
            self.assertEqual(total(n),t)
        for old,j,z in [(0,3,29142),(0,4,21096),(1,1,29843),(1,2,22310),
                        (1,3,16310),(9,0,22576),(9,1,17018)]:
            q = old+fresh(j)
            self.assertEqual(count(7,*child(23,P,q,'M')),z)
            self.assertEqual(count(7,*child(23,P,q,'H')),67509-z)

    def test_bridge(self):
        # Hitting two old triples at one position each gives the very same
        # family as adding a disjoint positive triple to the three-pool path.
        from test_pair_reuse import signature
        n,p = child(23,P,9,'H')
        self.assertEqual(signature(p),signature((13,3,50,448)))
        self.assertEqual(count(7,n,p),44933)

    def test_padding(self):
        # Unrestricted queries following a hit.
        from test_forest_prefix import representatives
        for first,expected in [(3585,set()),(7680,{8193,8200,8256,57344})]:
            n,p = child(23,P,first,'H')
            total = count(7,n,p)
            left = set()
            for q in representatives(7,n,p,total-32768):
                m,h = child(n,p,q,'M'),child(n,p,q,'H')
                if count(7,*m)>32768:
                    continue
                if not any(excluded(7,*s,15,d) for d in (2,4,6) for s in (m,h)):
                    left.add(q)
                clear()
            self.assertEqual(left,expected)
            for q in left:
                self.assertTrue(excluded(7,*child(n,p,q,'M'),15,8 if q==57344 else 7))
                clear()


    def test_two_fresh_padding(self):
        from test_forest_prefix import representatives
        from test_pair_reuse import signature
        def screen(n,p,budget,d):
            cap = 1<<(budget-1)
            total = count(7,n,p)
            self.assertGreater(total,cap)
            for q in representatives(7,n,p,total-cap):
                m,h = child(n,p,q,'M'),child(n,p,q,'H')
                if count(7,*m)>cap:
                    continue
                if not any(excluded(7,*s,budget-1,i) for i in (2,4,d) for s in (m,h)):
                    yield q
                clear()
        n,p = child(23,P,1537,'H')
        # Compare only after choosing a side. Equal restricted families suffice.
        actions = {10:'H',514:'M',2050:'M',2056:'M',14336:'M'}
        twins = {66:10,520:10,576:10,2560:2050,2112:2056}
        self.assertEqual(set(screen(n,p,16,6)),set(actions)|set(twins))
        for q,rep in twins.items():
            side = actions[rep]
            self.assertEqual(signature(child(n,p,q,side)[1]),
                             signature(child(n,p,rep,side)[1]))
        for q,side in actions.items():
            state = child(n,p,q,side)
            if q in (10,2050):
                self.assertTrue(excluded(7,*state,15,8))
                clear()
                continue
            pending = set(screen(*state,15,7))
            expected = {514:{3584},2056:{8},14336:{2050,2056,2112,2560}}
            self.assertEqual(pending,expected[q])
            for a in pending:
                rep = {2112:2056,2560:2050}.get(a,a)
                sub = child(*state,a,'H')
                if a!=rep:
                    self.assertEqual(signature(sub[1]),signature(child(*state,rep,'H')[1]))
                else:
                    self.assertTrue(excluded(7,*sub,14,8))
                    clear()
