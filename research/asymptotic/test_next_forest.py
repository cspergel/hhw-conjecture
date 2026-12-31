"""Exhaustive row-forest check for NEXT_FOREST.md."""
from itertools import combinations
from collections import Counter
from unittest import TestCase


def check(s):
    rows=dict(X='xab',Y='ycd',Z='zeu',L='xy',U='azw',S=s+'123')
    labels=sorted(set(''.join(rows.values())))
    inc={a:{v for v in rows if a in rows[v]} for a in labels}
    adj={v:{w for w in rows if v!=w and set(rows[v])&set(rows[w])} for v in rows}
    def path(v,w,seen=''):
        if v==w:return v
        for u in sorted(adj[v]-set(seen)):
            p=path(u,w,seen+v)
            if p:return v+p
    def match(A):
        if not A:
            yield ''
            return
        a=min(A)
        yield from match(A-{a})
        for b in sorted(A&adj[a]):
            for rest in match(A-{a,b}):yield a+b+rest
    counts=Counter()
    private=[]
    for a in labels:
        if len(inc[a])==1:
            private.append(a)
            continue
        assert len(inc[a])==2
        rest=set(rows)-inc[a]
        assert any(len(m)==2 for m in match(rest))
        counts['shared']+=1
    for a,b in combinations(private,2):
        p=path(next(iter(inc[a])),next(iter(inc[b])))
        if not p:
            counts['apart']+=1
            continue
        r=len(p)+1
        A=set(rows)-set(p)
        for m in match(A):
            B=A-set(m)
            l=r//2+len(m)//2
            E=sum(len(rows[v])-2 for v in B)
            if l>=3 or (l==2 and E>=3) or (l==1 and E>=4):break
        else:raise AssertionError((s,a,b,p))
        counts[r]+=1
    return counts

class Checks(TestCase):
    def test_cover(self):
        for s,expected in zip('bcew4',[
                (5,2,3,14,4,0),(4,6,3,4,5,6),(4,5,6,5,2,6),
                (5,0,13,0,10,0),(8,3,4,2,4,0)]):
            counts=check(s)
            self.assertEqual(tuple(counts[c] for c in range(2,8)),expected)
            self.assertEqual(counts['apart'],24 if s=='4' else 0)
            self.assertEqual(counts['shared'],4 if s=='4' else 5)

    def test_orders(self):
        rows=list(map(set,('xab','ycd','zeu','123')))
        for s in 'bcew4':
            self.assertTrue(rows[-1]<=set(s+'123'))
            for first,second in [('xy','azw'),('az','xy')]:
                self.assertEqual(sorted(len(r-set(first)) for r in rows),[2,2,3,3])
                self.assertTrue(set(first).isdisjoint(second))
                remain=[r-set(second) for r in rows]
                self.assertEqual(sorted(map(len,remain)),[2,2,3,3])
                self.assertEqual(sorted(len(r) for r in remain if r&set(first)),[2,3])
                self.assertTrue(set('xy')<=set(first+second))
                self.assertTrue(set('az')<=set(first+second))
