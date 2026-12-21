"""Finite certificate counts for PLATEAU.md, with no decision-tree search."""
from math import comb
from itertools import combinations, product
from unittest import TestCase

def count(n,k,pools):
    ans=0
    for i in range(len(pools)+1):
        for part in combinations(pools,i):
            ans+=(-1)**i*comb(n-len(set().union(*part)),k)
    return ans

def disjoint(sizes):
    start=0
    for s in sizes:
        yield set(range(start,start+s))
        start+=s

def splits(k,n,sizes,budget):
    total=count(n,k,list(disjoint(sizes)))
    cap=2**(budget-1)
    options=[]
    for used in product(*(range(s+1) for s in sizes)):
        for outside in range(n-sum(sizes)+1):
            width=sum(used)+outside
            miss=count(n-width,k,list(disjoint([s-i for s,i in zip(sizes,used)])))
            if max(miss,total-miss)<=cap and min(miss,total-miss)>0:
                options.append((used,outside))
    return options

class Plateau(TestCase):
    def test_early(self):
        for k in range(2,8):
            self.assertGreater(count(3*k+6,k,list(disjoint([5,5]))),2**(3*k-2))
    def test_four(self):
        for k in range(8,13):
            self.assertGreater(count(3*k+6,k,list(disjoint([5,5,5,4]))),2**(3*k-4))

            self.assertGreater(count(3*k+6,k,list(disjoint([3,5,5]))),2**(3*k-4))
    def test_reduced_four(self):
        for overlap in [0,1]:
            pools=list(disjoint([3,3]))
            if overlap:
                pools[1]={0,3,4}
            for i,j in [(0,0),(1,0),(1,1)]:
                widths=range(3,6) if overlap else {(0,0):[3,4],(1,0):[3],(1,1):[2,3]}[i,j]
                for width in widths:
                    q=set([1][:i]+[4][:j]+list(range(6,6+width-i-j)))
                    hit=count(14,4,pools+[q])
                    miss=count(14,4,pools)-hit
                    self.assertEqual(max(hit,miss)<=256,(overlap,i,j,width)==(0,0,0,3))
    def test_children(self):
        for k,n,sizes,budget in [(3,7,[3],5),(4,8,[3,3],6),(4,9,[3,3],7),
                                 (4,11,[3,3],8)]:
            opts=splits(k,n,sizes,budget)
            types={(tuple(sorted(p)),j) for p,j in opts}
            expected={((1,) if len(sizes)==1 else (0,1),0)}
            if n==9:
                expected.update([((0,0),1),((0,0),2)])
            if n==11:
                expected.update([((0,0),2),((0,1),1)])
            self.assertEqual(types,expected)
        self.assertEqual(count(8,3,list(disjoint([3,3]))),36)
        self.assertEqual(count(7,3,[{0,1},{0,2}]),19)
    def test_linked_children(self):
        # x, ab (or b), y, cde, exterior
        for n,a,cost,expected in [
                (11,2,7,{(0,0,1,0,0),(0,1,0,0,1)}),
                (9,1,6,{(0,0,1,0,0),(0,1,0,0,0),(0,0,0,1,0)})]:
            parts=list(disjoint([1,a,1,3,n-a-5]))
            x,ab,y,cde,_=parts
            pools=[x|ab,x|y,cde]
            ans=set()
            total=count(n,4,pools)
            for sizes in product(*(range(len(p)+1) for p in parts)):
                q=set().union(*(set(sorted(p)[:s]) for p,s in zip(parts,sizes)))
                hit=count(n,4,pools+[q])
                if max(hit,total-hit)<=2**(cost-1):
                    ans.add(sizes)
            self.assertEqual(ans,expected)
