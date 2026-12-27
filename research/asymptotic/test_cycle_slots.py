"""Independent checks for CYCLE_SLOTS, using the exact OR search from test_universal_graphs."""
from functools import cache
from itertools import combinations
from unittest import TestCase
from test_universal_graphs import (Q,R,s,r,exact_depth,partitions,fifth_weight)

def induced_obstruction(vertices,E):
    for k in (4,5):
        for S in combinations(vertices,k):
            degrees=sorted(sum(tuple(sorted((x,y))) in E for y in S) for x in S)
            if degrees in ([1,1,2,2],[2,2,2,3,3],[2,3,3,3,3]):
                if k==4:return True
                # Require a missing pair joined to all other vertices.
                if any((x,y) not in E and all(tuple(sorted((v,w))) in E
                       for v in (x,y) for w in S if w not in (x,y))
                       for x,y in combinations(S,2)):return True
    return False

def recursive(V,E):
    if len(V)<=1:return True
    S={min(V)}
    while True:
        prev=len(S)
        for x,y in E:
            if x in V and y in V and (x in S or y in S):S.update((x,y))
        if len(S)==prev:break
    if V!=S:return recursive(S,E) and recursive(V-S,E)
    degrees={v:sum(v in e and set(e)<=V for e in E) for v in V}
    if len(V)>=4 and set(degrees.values())=={len(V)-2}:return True
    root=max(V,key=degrees.get)
    return degrees[root]==len(V)-1 and recursive(V-{root},E)

# None represents a four-cycle.
@cache
def size(t):
    return 4 if t is None else 1+sum(map(size,t))
@cache
def edges(t):
    return 4 if t is None else size(t)-1+sum(map(edges,t))
def forests(nodes,left,start=0):
    if not left:
        yield ()
    for i in range(start,len(nodes)):
        if size(nodes[i])<=left:
            for rest in forests(nodes,left-size(nodes[i]),i):
                yield (nodes[i],)+rest
def shapes():
    nodes=[()]
    for n in range(2,7):
        nodes.extend(list(forests(tuple(nodes),n-1)))
        if n==4:nodes.append(None)
    return nodes

def mass(t,p):
    if t is None:return 2*p**2-p**4
    value=p
    for child in t:value*=mass(child,p)
    return value+(1-p)*p**(size(t)-1)

def adjacent(t,offset=0):
    if t is None:
        return {tuple(sorted((offset+i,offset+(i+1)%4))) for i in range(4)}
    result={(offset,i) for i in range(offset+1,offset+size(t))}
    i=offset+1
    for child in t:
        result.update(adjacent(child,i))
        i+=size(child)
    return result

class Cycles(TestCase):
    def test_failed_plans(self):
        # Lower endpoints for the actual p, checked without floating point.
        p=Q('.1841491')
        self.assertLess((p+(1-p)*p*p)**7,R**14*s**16)
        self.assertGreater((p**2+p**3-p**5)**7,R**42*s**34)
        p=Q('.1155328')
        self.assertLess(p+(1-p)*p*p,R**2*s**3)
        self.assertGreater(p**2*(2*p-p*p)+p**3-p**5,R**7*s**8)
    def test_characterization(self):
        V=set(range(6))
        pairs=list(combinations(sorted(V),2))
        for mask in range(1<<len(pairs)):
            E={e for i,e in enumerate(pairs) if mask>>i&1}
            self.assertEqual(recursive(V,E),not induced_obstruction(sorted(V),E),E)
    def test_prices(self):
        # Joining a further independent pair increases mass by at most 1.5 p^2.
        self.assertLess(Q(3,2)*R**2*s,r**8)
        # All new shapes of size <=6 are a cycle plus up to two ancestors
        # or a cycle and a singleton joined to a universal vertex.
        nodes=[t for t in shapes() if 'None' in repr(t)]
        self.assertEqual(len(nodes),4)
        for t in nodes:
            self.assertEqual(len(adjacent(t)),edges(t))
            for j in range(1140,1842):
                p=Q(j,10000)
                rate=R if j<1840 else r
                y=(p+(1-p)*p*p)/R**2
                fixed=0 if t is None else (2 if t==((None,),) else 1)
                self.assertLessEqual((mass(t,p+Q(1,10000))/rate**edges(t))**5,
                                     fifth_weight(y,fixed+1,1,0),(t,j))
    def test_terminal(self):
        count=0
        for n in range(4,10):
            solve=exact_depth(n)
            for cycles in range(1,n//4+1):
                for parts in partitions(n-4*cycles):
                    masks=[((1<<k)-1)<<(4*cycles+sum(parts[:i])) for i,k in enumerate(parts)]
                    for g in range(1,2*cycles+len(parts)+1):
                        states={x for x in range(1<<n) if x.bit_count()==g
                                and all((x&b).bit_count()<=1 for b in masks)
                                and all((x>>(4*i))&15 in (0,1,2,4,8,5,10) for i in range(cycles))}
                        depth=solve(states)
                        credit=cycles+sum(k-1 for k in parts)
                        self.assertGreaterEqual(depth,credit)
                        if g==2*cycles+len(parts):self.assertEqual(depth,credit)
                        count+=1
            solve.cache_clear()
        print('cycle settlements',count)
    def test_more_parts(self):
        for h in range(3,7):
            solve=exact_depth(2*h)
            self.assertEqual(solve({3<<(2*i) for i in range(h)}),h-1)
            solve.cache_clear()

