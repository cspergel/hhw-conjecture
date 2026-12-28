"""Local proof checks for DEEP_CUT.md, with prices in 1/200000."""
from itertools import product
from unittest import TestCase
from test_exposed_arms import arms, price, unit, ONE


def family():
    # 0=x, 1,2=b,c, 3=y, 4=w. Each open stub can
    # reach a center, another pair, an outside end or another stub.
    def finish(cs, stubs, new):
        if not stubs:
            yield cs
            return
        x,*rest=stubs
        for n in [1,2,3]:
            clause={x,*range(new,new+n-1)}
            yield from finish(cs+([clause] if n>1 else []),rest,new+n-1)
        for y in rest:
            yield from finish(cs+[{x,y}],[i for i in rest if i!=y],new)
    # If w is a retained port, the two pair incidences on y
    # can lead back into the triple. Also include a repeated xy
    # only if legal (impossible at x).
    for w in [1,2,4]:
        cs=[{0,1,2},{0,3},{3,w}]
        stubs=[i for i in [1,2] if i!=w]
        for i in stubs:
            cs.append({i,i+4})
        if w==4:
            yield from finish(cs,[4,5,6],10)
            yield from finish(cs[:3]+[{1,2}],[4],10)
        else:
            yield from finish(cs,[i+4 for i in stubs],10)


def color(cs):
    for bits in product(*([[False,True] if len(c)==2 else [False] for c in cs])):
        labels=[x for c,l in zip(cs,bits) if l for x in c]
        if len(labels)==len(set(labels)):
            yield list(zip(cs,bits))


class DeepCut(TestCase):
    def test_local(self):
        costs=set()
        for cs in family():
            for state in color(cs):
                m=unit.owners(state)
                w,=cs[2]-{3}
                deep=w in (1,2) or any(i!=2 and len(cs[i])==2 for i in m[w])
                miss=not deep and not (any(state[i][1] for i in [1,2])
                       and any(l and c&{1,2} for c,l in state[3:]))
                if miss:
                    out=state[3:]+[({1,2},state[1][1] or state[2][1])]
                    fixed,good={3},{0,-1}
                else:
                    out=state[2:]
                    fixed,good={0},set()
                om=unit.owners(out)
                for clause in cs+([] if miss else [{0,-1}]):
                    self.assertTrue(clause&fixed or any(d<=clause for d,l in out))
                self.assertFalse((fixed|good)&set(om))
                booked=[c for c,l in out if len(c)==2 and all(len(om[x])==1 for x in c)]
                live=[(c,l) for c,l in out if c not in booked]
                fresh=arms(live)[0]-arms(state)[0]
                if not deep:
                    debt=0
                elif any(l and c&{1,2} for c,l in state):
                    debt=0
                elif state[1][1]:
                    debt=2600 if len(fresh)==2 else 0
                else:
                    debt={0:0,1:5400,2:7800}[len(fresh)]
                if debt:
                    self.assertTrue(all(c&{1,2} for c in fresh))
                costs.add(debt)
                for B in [61150,61152]:
                    r=ONE//2-B
                    h,l=price(state,r,set())
                    H,L=price(live,r,set())
                    hi=(3*ONE-2*B)*(1+len(booked))+B*len(good)-ONE*(1+len(booked))+H-h
                    lo=ONE*len(good)+L-l
                    self.assertLessEqual(lo,0)
                    self.assertLessEqual(1001*(hi-debt*len(fresh))-lo,0,state)
                    self.assertLessEqual(96*hi+4*lo,0,state)
        self.assertEqual(costs,{0,2600,5400,7800})
