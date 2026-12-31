"""Exact small checks for SHIFT_LINK.md."""
from unittest import TestCase
from test_restricted_shadow import Layer
from test_capacity_edge import height


class Shift(TestCase):
    def test_spare(self):
        checked=0
        for n in range(3,6):
            for d in range(1,n):
                old,new=Layer(n,d),Layer(n+1,d)
                states={(old.full,new.full)}
                for p in range(1,1<<n):
                    states|={(s&old.hit[p],u&new.hit[p]) for s,u in states
                             if s&old.hit[p]}
                for s,u in states:
                    t=old.h(s)
                    for q in old.roots(s):
                        if q.bit_count()<2:continue
                        b=old.h(s&old.hit[q])
                        if b>=t-1:continue
                        checked+=1
                        c=new.hit[q|(1<<n)]
                        self.assertEqual(new.h(u),t)
                        self.assertLessEqual(new.h(u&c),b+1)
                        self.assertEqual(new.h(u&~c),old.h(s&~old.hit[q]))
        print("Spare hit extensions",checked)
        self.assertGreater(checked,0)

    def test_plateau(self):
        for pools,expected in [((),[5,6,6,6,7]),((4,),[6,6,7]),
                               ((3,3),[6,7,7])]:
            q=len(pools)
            cols=range(6,9) if q else range(5,10)
            self.assertEqual([height(2+q,G,pools)-q for G in cols],expected)

    def test_miss_reduction(self):
        # First two rows carry xy. Removing the endpoints shortens each.
        for rows,B in [((5,3),(4,)),((3,3,4),(4,)),((4,4),(3,3)),
                       ((4,3,3),(3,3)),((3,3,3,3),(3,3))]:
            miss=(rows[0]-1,rows[1]-1)+rows[2:]
            for j in (1,2):
                G=sum(rows)-len(rows)-j
                for z in (G,G+1):
                    def norm(P):
                        return height(j+len(P),z,P)-len(P)
                    self.assertEqual(norm(miss),norm(B))

    def test_shortening(self):
        shapes=[(5,3),(3,3,4),(4,4),(4,3,3),(3,3,3,3)]
        for rows in shapes:
            anchor=rows.index(min(rows[:2]))
            upper=sorted(rows[:anchor]+rows[anchor+1:])
            for i in range(len(rows)):
                if i>=2:
                    reduced=sorted(rows[:i]+rows[i+1:])
                    self.assertTrue(all(x<=y for x,y in zip(reduced,upper)))
                miss=[v-int(l<2)-int(l==i) for l,v in enumerate(rows)]
                self.assertEqual(sum(v-2 for v in miss),1)
                if 1 in miss:
                    self.assertEqual(miss.count(1),1)
                    self.assertIn(sorted(v for v in miss if v>2),[[4],[3,3]])
                else:
                    self.assertEqual([v for v in miss if v>2],[3])
