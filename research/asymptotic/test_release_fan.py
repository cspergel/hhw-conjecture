"""Exact layer and temporal checks for RELEASE_FAN.md."""
from fractions import Fraction
from itertools import product
from unittest import TestCase


def layer_rows(k,remote):
    # d is the shared hub. u,v,w are connector, center, leaf.
    n=1+3*k+2*remote
    rows=[[[0,0] for _ in range(n+1)] for _ in range(k+1)]
    for word in product(range(2),repeat=n):
        d=word[0]
        if remote:
            c,b=word[-2:]
            if not (d or c) or not (c or b):
                continue
            if not d and b:  # pessimistically omit all such successes
                continue
        arms=[word[1+3*i:4+3*i] for i in range(k)]
        if not all((d or u) and (u or v) and (v or w) for u,v,w in arms):
            continue
        for j in range(1+sum(v for u,v,w in arms)):
            rows[j][sum(word)][b if remote else d]+=1
    return rows


def worst(k,remote):
    return min(Fraction(2*p,p+m) for row in layer_rows(k,remote)
               for m,p in row if m+p)


class Fan(TestCase):
    def test_hub(self):
        self.assertEqual(worst(2,False),Fraction(6,5))
        self.assertEqual(worst(3,False),Fraction(11,7))

    def test_remote(self):
        self.assertEqual(worst(3,True),1)
        # Two complete arms fail even counting all successful words.
        a,b=layer_rows(2,True)[0][5]
        self.assertEqual((a,b),(10,7))
        # The omitted d=0,b=1 case needs at least 2*2+2 ones.
        self.assertGreater(2*2+2,5)

    def test_orders(self):
        # Relax all other restrictions. Each branch mask has bits
        # 1 for d-c, 2 for c-b, 4 for b-a. Count a path only once.
        k=4
        seen={(0,)*k}
        todo=list(seen)
        while todo:
            state=todo.pop()
            for i,x in enumerate(state):
                for edge in (1,2,4):
                    if x & edge:
                        continue
                    if edge==1 and state.count(7)>=2:
                        continue
                    if edge==2 and x&4:
                        continue
                    if edge==4 and x&3==3 and state.count(7)>=3:
                        continue
                    nxt=state[:i]+(x|edge,)+state[i+1:]
                    if nxt not in seen:
                        seen.add(nxt)
                        todo.append(nxt)
        self.assertEqual(max(state.count(7) for state in seen),3)

    def test_tilt(self):
        # Integer coefficient vectors in ascending order.
        def mul(a,b):
            c=[0]*(len(a)+len(b)-1)
            for i,x in enumerate(a):
                for j,y in enumerate(b):
                    c[i+j]+=x*y
            return c
        u=mul([1,3,1],[1,3,1])
        v=mul([0,2],[4,4,1])+[0]
        self.assertEqual([x-y for x,y in zip(u,v)],[1,-2,3,4,1])
        self.assertGreater(4**1000,3**1000*2**415)
        self.assertGreater(11**100,7**100*2**65)
