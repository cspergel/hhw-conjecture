"""Finite checks for SHADOW_EQUALITY.md and EARLY_FOUR.md."""
from itertools import combinations
from unittest import TestCase
from test_restricted_shadow import Layer


def private(rows):
    for k in range(len(rows),0,-1):
        for sub in combinations(rows,k):
            if all(any((p>>i)&1 and sum((q>>i)&1 for q in sub)==1
                       for i in range(p.bit_length())) for p in sub):
                return k
    return 0


class Checks(TestCase):
    def test_shadow_equality(self):
        total=equal=0
        for n in range(2,6):
            for d in range(1,n):
                A,B=Layer(n,d-1),Layer(n,d)
                states={(A.full,B.full):()}
                for p in range(1,1<<n):
                    for (a,b),rows in list(states.items()):
                        key=a&A.hit[p],b&B.hit[p]
                        if key[0]:states.setdefault(key,rows+(p,))
                for (a,b),rows in states.items():
                    total+=1
                    t=B.h(b)
                    self.assertGreaterEqual(t,A.h(a))
                    if t!=A.h(a):continue
                    equal+=1
                    self.assertGreaterEqual(t,n-1-private(rows))
                    for q in B.roots(b):
                        if q.bit_count()>1:
                            if a&~A.hit[q]:
                                self.assertLessEqual(A.h(a&~A.hit[q]),t-2)
                            self.assertEqual(A.h(a&A.hit[q]),t-1)
        print("Adjacent families",total,"equalities",equal)
        self.assertGreater(equal,0)

    def test_gap(self):
        def height(d,n):
            A=Layer(n,d)
            return A.h(A.hit[3]&A.hit[5]&A.hit[9])
        self.assertEqual((height(3,5),height(2,4)),(3,2))

    def test_cycle_coverage(self):
        X,Y,Z,U,link=map(set,("xab","ycd","zeu","azw","xy"))
        for p,remaining in [("xz",Y),("yz",X),("ya",Z)]:
            self.assertEqual([r for r in (X,Y,Z,U,link) if not r&set(p)],[remaining])
        five=(X^U)^Z
        four=(X^link)^Y
        self.assertEqual(five,set("xbweu"))
        self.assertEqual(four,set("abcd"))
        for pair in combinations("bcdeuw",2):
            S=set(pair)
            if S<=five or S<=four:continue
            c,=S&Y
            v,=S-Y
            path="axy"+c+v
            rows=[X,link,Y,S]
            if v!="w":
                path+="z"
                rows.append(Z)
            else:
                self.assertFalse(Z&set(path))
            rows.append(U)
            self.assertEqual(len(set(path)),len(rows))
            for i,row in enumerate(rows):
                self.assertTrue({path[i],path[(i+1)%len(path)]}<=row)
