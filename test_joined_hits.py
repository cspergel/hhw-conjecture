"""Research tests for JOINED_HITS.md."""
from unittest import TestCase
from test_forest_prefix import representatives
from test_three_disjoint import P, child, count, excluded, clear
from test_pair_reuse import signature


def screen(n,p,h,d):
    total = count(7,n,p)
    cap = 1<<(h-1)
    assert total>cap
    for q in representatives(7,n,p,total-cap):
        m,y = child(n,p,q,'M'),child(n,p,q,'H')
        if count(7,*m)>cap:
            continue
        if not any(excluded(7,*z,h-1,i) for i in (2,4,d) for z in (m,y)):
            yield q
        clear()


def state(q):
    return child(23,P+(3584,),q,'H')


class Joined(TestCase):
    def test_join(self):
        a = child(*state(61440),196609,'H')
        b = child(*state(12289),245760,'H')
        self.assertEqual(a[0],b[0])
        self.assertEqual(signature(a[1]),signature(b[1]))
        self.assertEqual(count(7,*a),13824)

    def test_four(self):
        n,p = state(61440)
        self.assertEqual(set(screen(n,p,15,6)),{4097,4104,4160,4608,196609,196616,
                                                 196672,197120,200704,983040})
        for q in (4097,196609):
            z = child(n,p,q,'H')
            for offset in (7,63,511):
                self.assertEqual(signature(z[1]),signature(child(n,p,q+offset,'H')[1]))
            self.assertEqual(list(screen(*z,14,7)),[])
        for q in (200704,983040):
            self.assertTrue(excluded(7,*child(n,p,q,'M'),14,7))
            clear()

    def test_overlap(self):
        n,p = state(12289)
        classes = {10:[66,514,4104,4160,4608],4098:[],49154:[53248],
                   16392:[16448,16896],49160:[49216,49664],245760:[]}
        self.assertEqual(set(screen(n,p,15,6)),set(classes).union(*classes.values()))
        for q,twins in classes.items():
            side = 'M' if q==16392 else 'H'
            z = child(n,p,q,side)
            for a in twins:
                other = child(n,p,a,side)
                self.assertEqual(z[0],other[0])
                self.assertEqual(signature(z[1]),signature(other[1]))
            if q in (10,16392,49160):
                self.assertTrue(excluded(7,*z,14,7))
                clear()

    def test_last_two(self):
        z = child(*state(12289),4098,'M')
        self.assertEqual(count(7,*z),11988)
        self.assertEqual(list(screen(*z,14,6)),[28672])
        self.assertTrue(excluded(7,*child(*z,28672,'H'),13,8))
        clear()
        z = child(*state(12289),49154,'H')
        self.assertEqual(count(7,*z),13284)
        self.assertEqual(set(screen(*z,14,7)),{196616,196672,197120})
        # Permute the three isolated triples. Check the full incidence
        # including the final query before sharing the last exclusion.
        y = child(*z,196616,'H')
        self.assertEqual(count(7,*y),7338)
        for a in (196672,197120):
            self.assertEqual(signature(y[1]),signature(child(*z,a,'H')[1]))
        self.assertTrue(excluded(7,*y,13,8))
        clear()


    def test_single_pair_origin(self):
        from test_six_census import roots
        for core in (False, True):
            for p in roots(core)[1,((0,1),)]:
                if p is not None:
                    self.assertEqual(sorted(x.bit_count() for x in p),[2,3,3,3,3])
                    self.assertEqual(sum(x.bit_count() for x in p),
                                     (p[0]|p[1]|p[2]|p[3]|p[4]).bit_count())
