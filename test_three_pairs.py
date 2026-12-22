"""Research checks for THREE_PAIRS.md. Run from the repository root."""
from unittest import TestCase
from test_two_pair_bound import pools, census, clear, survives
from test_six_census import roots
from test_forest_prefix import count, excluded, reduce_state, representatives
from test_shared_singleton import remaining


def child(n,p,q,side):
    if side=='H':
        return n,reduce_state(p+(q,))
    assert side=='M'
    return n-q.bit_count(),reduce_state(tuple(x&~q for x in p))


def edges(code):
    return tuple((int(a),int(b)) for a,b in zip(code[::2],code[1::2]))


def menu(code):
    p = pools(code,3)
    total = count(8,26,p)
    assert total>65536
    for q in representatives(8,26,p,total-65536):
        if q & ((1<<len(edges(code)))-1):
            continue
        m,h = child(26,p,q,'M'),child(26,p,q,'H')
        if count(8,*m)<=65536 and survives(m,h):
            yield q


# Parent after the sixth test, then the seventh query, a failing side,
# and any eighth queries needing a further check on that side.
six_hits = {
    '0103142325': {7168:('M',{1088:'M',1280:'M'})},
    '0103242534': {1056:('M',{66:'M',514:'M',640:'M',3584:'H'}),
                   192:('M',{288:'M',1792:'M'}),320:('H',{}),384:('H',{}),
                   7168:('M',{1088:'M',1152:'M',1280:'M'})}
}
six_misses = {
    '030415': ((3,12,194,772,49),{1040:('H',{}),1088:('H',{}),1280:('M',{})}),
    '030413152434': ((3,9,12,20,98),{144:('H',{384:'M',1792:'M'}),
                                      896:('H',{1040:'M'})}),
    '030413152445': ((66,3,12,20,41),{144:('H',{320:'M',384:'H',1792:'M'}),
                                      416:('H',{}),896:('H',{1040:'M',1088:'M',1152:'M'})})
}
triangles = {'010313242534','0103132425'}


class ThreePairs(TestCase):
    def test_triangle(self):
        for code in triangles:
            p = pools(code,3)
            # Triangle on vertices 0,1,3. The opposite pair joins 4 to 5.
            self.assertEqual([p[i]&p[j] for i,j in [(0,1),(0,3),(1,3)]],[1,2,4])
            self.assertEqual([p[i]&7 for i in (2,4,5)],[0,0,0])
            self.assertEqual((p[2]&p[4],p[2]&p[5],p[4]&p[5]),(8,16,0))
        p = (13,3,50)
        self.assertEqual(count(6,24,p),28975)
        possible = {q for q in representatives(6,24,p,28975-16384)
                    if count(6,*child(24,p,q,'M'))<=16384}
        self.assertEqual(possible,{20,68,80,448})
        for q,side,d in [(20,'H',1),(68,'M',2),(80,'M',2),(448,'M',3)]:
            self.assertTrue(excluded(6,*child(24,p,q,side),14,d))

    def test_origins(self):
        for code,(p,_) in six_misses.items():
            origins = set()
            for core in (False,True):
                origins.update(roots(core)[3,edges(code)])
            self.assertEqual(origins,{p})
        left = set(census(3))-triangles-six_misses.keys()-six_hits.keys()
        self.assertEqual(left,{'01032425','0304131524','03041325','03041525'})

    def check_children(self,n,p,answers):
        for q,(side,extra) in answers.items():
            with self.subTest(p=p,q=q):
                size,state = child(n,p,q,side)
                self.assertEqual({a for a,_,_ in remaining(size,state,16)},set(extra))
                for a,s in extra.items():
                    sub = child(size,state,a,s)
                    if p==(66,3,12,20,41) and q==144 and a==384:
                        self.assertEqual(list(remaining(*sub,15)),[(768,12475,14094)])
                        self.assertTrue(excluded(8,*child(*sub,768,"M"),14,7))
                    else:
                        self.assertTrue(excluded(8,*sub,15,7))
                    clear()

    def test_hits(self):
        for code,answers in six_hits.items():
            self.assertEqual(set(menu(code)),set(answers))
            self.check_children(26,pools(code,3),answers)

    def test_misses(self):
        for code,(p,answers) in six_misses.items():
            qs = {q for q,_,_ in remaining(24,p,17)}
            if code=='030413152445':
                def swap(mask):
                    perm = (3,2,1,0,6,5,4,7)
                    return sum(1<<j for i,j in enumerate(perm) if mask>>i&1)
                self.assertEqual(set(map(swap,p)),set(p))
                self.assertEqual(swap(192),144)
                qs.remove(192)
            self.assertEqual(qs,set(answers))
            self.check_children(24,p,answers)

    def test_common_prefix(self):
        from test_six_census import key, prefixes
        first = set(prefixes(False)) | set(prefixes(True))
        target = key(5,((0,1),(1,2),(3,4)),[1,4])
        exceptions = []
        for code in sorted(set(census(3))-triangles-six_misses.keys()-six_hits.keys()):
            p = pools(code,3)
            for v in range(3):
                old = [i for i in range(6) if i!=v]
                e = [(old.index(i),old.index(j)) for i,j in edges(code) if v not in (i,j)]
                prefix = key(5,e,[0,1])
                if prefix in first and prefix!=target:
                    exceptions.append((code,v))
                    miss = reduce_state(tuple(p[i]&~p[v] for i in old))
                    self.assertEqual(count(8,24,miss),95557)
                    self.assertEqual(list(remaining(24,miss,17)),[])
        self.assertEqual(exceptions,[('0304131524',2)])

    def test_common_miss(self):
        p = (13,3,50)
        total = count(7,23,p)
        self.assertEqual(total,74613)
        left = []
        for q in representatives(7,23,p,total-65536):
            m,h = child(23,p,q,'M'),child(23,p,q,'H')
            if count(7,*m)>65536:
                continue
            if not any(excluded(7,*state,16,d) for d in (2,4,7) for state in (m,h)):
                left.append(q)
            clear()
        self.assertEqual(sorted(left),[68,80,192,196,208,448])

    def test_common_children(self):
        # Representative first queries under exchange of the triple ends.
        def swap(x):
            return sum(1<<j for i,j in enumerate([1,0,4,5,2,3,6,7,8]) if x>>i&1)
        p = (13,3,50)
        self.assertEqual(set(map(swap,p)),set(p))
        self.assertEqual([swap(q) for q in (68,196)],[80,208])
        # First answer, then query mask -> (failing answer, depth).
        rows = {
            68: ('M',{36:('H',7),40:('M',8),104:('H',7),96:('M',7),224:('H',7)}),
            196: ('H',{72:('M',7),272:('M',7),320:('M',7),1792:('H',7)}),
            192: ('M',{68:('M',7),80:('M',7)}),
            448: ('H',{68:('H',7),516:('M',7),1540:('H',7),
                      80:('H',7),528:('M',7),1552:('H',7),
                      576:('M',8),3584:('H',8)})
        }
        for first,(side,stops) in rows.items():
            with self.subTest(first=first):
                n,s = child(23,p,first,side)
                total = count(7,n,s)
                self.assertGreater(total,32768)
                left = set()
                for q in representatives(7,n,s,total-32768):
                    m,h = child(n,s,q,'M'),child(n,s,q,'H')
                    if count(7,*m)>32768:
                        continue
                    if not any(excluded(7,*a,15,d) for d in (2,4,6) for a in (m,h)):
                        left.add(q)
                    clear()
                self.assertEqual(left,set(stops))
                for q,(answer,depth) in stops.items():
                    self.assertTrue(excluded(7,*child(n,s,q,answer),15,depth),q)
                    clear()
