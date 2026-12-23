"""Research checks for FIFTH_NEIGHBOR.md."""
from unittest import TestCase
from test_joined_hits import screen
from test_three_pairs import child, count, excluded, clear
from test_pair_reuse import signature
from test_forest_prefix import representatives

edge = (7,25,224)
path = (13,19,98)


def step(p,q,t):
    return child(23,p,q,t)


class Neighbor(TestCase):
    def test_roots(self):
        self.assertEqual(set(screen(23,edge,17,7)),{10,34,258,40,264,288,800,1792})
        self.assertEqual(set(screen(23,path,17,7)),{132,144,160})
        for p,q,r,side in [(edge,40,34,'H'),(edge,264,258,'M'),(path,160,132,'M')]:
            self.assertEqual(signature(step(p,q,side)[1]),signature(step(p,r,side)[1]))
        # Same hit as one old plus two fresh on three disjoint triples.
        self.assertEqual(signature(step(edge,1792,'H')[1]),signature((7,56,448,1537)))

    def test_path(self):
        z = step(path,144,'M')
        self.assertEqual(signature(z[1]),signature((3,50,13)))
        z = step(path,132,'M')
        self.assertEqual(set(screen(*z,16,6)),{68,72,80})
        for a,t in [(68,'H'),(72,'M'),(80,'H')]:
            self.assertTrue(excluded(7,*child(*z,a,t),15,7))
            clear()

    def test_isolate(self):
        n,p = step(edge,288,'M')
        self.assertEqual(n,21)
        self.assertEqual(signature(p),signature((7,25,96)))
        left=set()
        for q in representatives(6,20,(7,25),19013-16384):
            m,h = child(20,(7,25),q,'M'),child(20,(7,25),q,'H')
            if count(6,*m)<=16384 and not any(excluded(6,*a,14,d) for d in (2,4,7) for a in (m,h)):
                left.add(q)
            clear()
        self.assertEqual(left,{10,34,40,224})
        for q,t in [(10,'H'),(34,'M'),(40,'M'),(224,'H')]:
            self.assertTrue(excluded(6,*child(20,(7,25),q,t),14,8))
            clear()

    def test_edge(self):
        for q,t,answers in [(34,'H',{12:'M',264:'M',320:'M',1792:'H'}),
                            (258,'M',{130:'H',20:'H',132:'M',144:'H',400:'H',384:'M',896:'H'}),
                            (800,'H',{1026:'M',1032:'M',1088:'M',1280:'M'})]:
            with self.subTest(q=q):
                z = step(edge,q,t)
                self.assertEqual(set(screen(*z,16,6)),set(answers))
                for a,side in answers.items():
                    d = 8 if q==258 and a in (132,144,896) else 7
                    self.assertTrue(excluded(7,*child(*z,a,side),15,d))
                    clear()

    def test_triangle(self):
        z = step(edge,10,'H')
        self.assertEqual(set(screen(*z,16,6)),{36,48,288,1792})
        for a in (36,48,288):
            sub = child(*z,a,'M' if a==288 else 'H')
            self.assertTrue(excluded(7,*sub,15,8 if a==288 else 7))
            clear()
        sub = child(*z,1792,'M')
        self.assertEqual(set(screen(*sub,15,7)),{260,272,288})
        for a in (260,272,288):
            self.assertTrue(excluded(7,*child(*sub,a,'H'),14,8))
            clear()
