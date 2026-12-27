"""Local proofs by finite checks, not a verifier of the complete argument."""
from itertools import product,combinations
from fractions import Fraction as Q
from unittest import TestCase
from test_network import p,q,unit,low
from test_all_lengths import add,mul,power,r,s,g,one,direct

d=Q('.270715')
b=Q(2,3)-d
h=1-b
def matchings(items):
    if not items:
        yield []
        return
    i,*rest=items
    yield from matchings(rest)
    for j in rest:
        for m in matchings([k for k in rest if k!=j]):
            yield [(i,j)]+m

def wire(ports,internal,lengths,outside,direct_end):
    # Slots 0,1 and 2,3 are paired by the central miss.
    graph={}
    def edge(i,j):
        graph.setdefault(i,[]).append(j)
        graph.setdefault(j,[]).append(i)
    edge(0,1);edge(2,3)
    nxt=20
    for (x,y),length in zip(internal+outside,lengths):
        for _ in range(length-1):
            edge(x,nxt);x=nxt;nxt+=1
        edge(x,y)
    assert all(len(graph[x])==2 for x in ports)
    cycles=short=0
    todo=set(graph)
    while todo:
        stack=[next(iter(todo))]
        nodes=set()
        while stack:
            x=stack.pop()
            if x in nodes:continue
            nodes.add(x);todo.remove(x);stack.extend(graph[x])
        ends=[x for x in nodes if len(graph[x])==1]
        if not ends:
            assert len(nodes)>=4
            cycles+=1
        else:
            assert len(ends)==2
            if len(nodes)==3 and all(x>=4 or x==direct_end for x in ends):
                assert direct_end in ends
                short+=1
    assert cycles<=2 and short<=1
    return cycles,short

class Shared(TestCase):
    def test_padded(self):
        self.assertGreater(5*d,Q('1.3'))
        self.assertLess(1+d,Q('1.3'))
        self.assertLess(Q(2,3)+d,1)
        self.assertEqual(Q(1,3)+Q('.082')*2/3,Q('.388'))
        self.assertGreater(388-260-68,14)
        self.assertEqual(82-68,14)
        self.assertLess(1-3*p,(8-19*(p+Q(1,unit)))/10)
        # The two new edges are exactly the restrictions left by a
        # central miss. Recheck the component over all 16 remaining bits.
        pairs=[(1,5),(2,8),(3,11),(4,14),(6,9),(10,12),(13,15),(16,7)]
        clauses=pairs+[tuple(range(t,t+3)) for t in (5,8,11,14)]
        masks=[sum(1<<(j-1) for j in a) for a in clauses]
        weights=[]
        for bits in range(1<<16):
            if all(bits&m for m in masks):
                old=bits<<1
                self.assertEqual(bool(old&7 and old&25),bool(bits&3 and bits&12))
                if bits&3 and bits&12:weights.append(bits.bit_count())
        self.assertEqual(min(weights),8)

    def test_wiring(self):
        total=cycles=short=0
        for spare in [None,0,1,2,3]:
            ports=[i for i in range(4) if i!=spare]
            for m in matchings(ports):
                loose=[x for x in ports if all(x not in a for a in m)]
                ext=[(x,4+x) for x in loose]
                ranges=[range(3 if x//2==y//2 else 1,6) for x,y in m]+[range(1,6)]*len(ext)
                for lengths in product(*ranges):
                    c,t=wire(ports,m,lengths,ext,spare)
                    total+=1;cycles+=c;short+=t
        self.assertGreater(cycles,0)
        self.assertGreater(short,0)
        print('central wirings',total,'cycles',cycles,'short return candidates',short)

    def test_counters(self):
        bounds=[]
        for row,alpha,hit,miss in [('A',1100,434,-693),('B',950,338,-625),('C',520,196,-387)]:
            # per-event losses in thousandths, all j including unreachable ones
            bounds.append((hit-alpha*b,row,'hit'))
            for j in range(3):
                self.assertTrue(0<h-d*j<=h)
                bounds.append((miss+161*j+alpha*(h-d*j),row,j))
        worst=max(bounds)
        print('largest signed loss plus counter price',float(worst[0]/1000),worst[1:])
        self.assertLess(worst[0],Q('-1.5'))
        self.assertLess(d+4+Q(2,3)+3,9)
        self.assertEqual(1,h+b)
        self.assertGreaterEqual(Q(2,3)+Q('.082')/3,Q('.694'))

    def test_port(self):
        self.assertGreater((1-Q('.083'))/3,Q('.305'))
        self.assertLess(520-305-226,0)
        self.assertLess(260+34+1,304)
        self.assertLess(23+34+138,304)
        # Force a miss on the first label of a length >=2 arm.
        for length in range(2,12):
            for bits in product((0,1),repeat=length+1):
                before=all(x or y for x,y in zip(bits,bits[1:]))
                after=bits[1] and all(x or y for x,y in zip(bits[2:],bits[3:]))
                if not bits[0]:self.assertEqual(bool(after),before)
        self.assertLess(-Q(1,3)+d,0)

    def test_marked(self):
        # Compare 4 f_m with endpoint enumeration over Z[2p].
        for m in range(1,14):
            lhs=(0,0)
            for i,j in product((0,1),repeat=2):
                lhs=add(lhs,mul(mul((g,r)[i],(g,r)[j]),direct(m,i,j)))
            self.assertEqual(lhs,mul((2,0),add(g,mul(r,power((-1,1),m)))))
        self.assertGreater(low(q-Q(1,unit)),Q('-.306'))
        self.assertGreater(low(8*p*p*(1+2*q)),Q('-.389'))
        self.assertGreater(Q(2,3)*(1-Q('.083')),Q('.610'))
        self.assertLess(310+260,610)
        def credit(n):return 0 if n==0 else (390 if n%2 else 310)
        for m in range(2,401):
            self.assertLessEqual(credit(m-2),credit(m))
            self.assertGreater(credit(m),261)
            for j in range(1,m):
                self.assertLess(credit(j-1)+credit(m-j-1),credit(m)+610)
        print('marked cuts checked',sum(range(1,400)))

