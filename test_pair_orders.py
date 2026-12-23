"""Research checks for PAIR_ORDERS.md."""
from unittest import TestCase
from test_pair_reuse import prefixes, edges, key, signature, pools, child, remaining, count

one='0102 0112 011223 011234 0123 012324'.split()
two='010234 020312 02031234 0203123435 02031245 020314 02031423 02031424 02031425 021234 02123435 021324 02132445 021345'.split()


def orders(code,r):
    first=set(prefixes(False))|set(prefixes(True))
    for v in range(6):
        keep=[i for i in range(6) if i!=v]
        e=[(keep.index(i),keep.index(j)) for i,j in edges(code) if v not in (i,j)]
        k=key(5,e,[keep.index(i) for i in range(r) if i!=v])
        if k in first:
            a,b=k
            if a==1 and sum(0 in x for x in b)==1:continue
            if a==2 and k==key(5,[(0,1),(1,2),(3,4)],[1,4]):continue
            yield v

def miss(k,r):
    p=pools(k,r)
    return child(26,p[:r-1]+p[r:],p[r-1],'M')

screens={
    '011234':{}, '0203123435':{},
    '011223':{4112:'H'},
    '02031234':{1056:'H',1152:'H'},
    '02031245':{1088:'H',1280:'H'},
    '02031424':{1040:'M',1152:'H',7168:'H'}
}


class Orders(TestCase):
    def test_orders(self):
        self.assertEqual({k:list(orders(k,1)) for k in one},
                                                                            {k:([0,3,4,5] if k=='0102' else [0]) for k in one})
        surviving='020312 02031234 0203123435 02031245 020314 02031424 02031425'.split()
        self.assertEqual({k:list(orders(k,2)) for k in two if list(orders(k,2))},
                                                                            {k:([1,5] if k=='02031424' else [1]) for k in surviving})

    def test_contract(self):
        for k,target in [('0123',(7,56,448,1537)),('012324',(7,56,448,521)),
                                                                            ('020314',(13,3,50,448)),('02031425',(13,3,50,196))]:
            n,p=miss(k,1 if k in one else 2)
            self.assertEqual(n,24)
            a,=[x for x in p if x.bit_count()==2 and all(x==y or not x&y for y in p)]
            self.assertEqual(signature(tuple(x for x in p if x!=a)),signature(target))
        self.assertEqual(signature((7,56,448,9)),signature((13,3,50,448)))

    def test_screens(self):
        for k,answers in screens.items():
            with self.subTest(code=k):
                z=miss(k,1 if k in one else 2)
                self.assertEqual({q for q,_,_ in remaining(*z,17)},set(answers))
                for q,t in answers.items():
                    self.assertEqual(list(remaining(*child(*z,q,t),16)),[])
