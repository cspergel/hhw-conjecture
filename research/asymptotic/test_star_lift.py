"""Exact comparisons for STAR_LIFT.md."""
from unittest import TestCase
from test_pendant import game


def clutters(n,first=1,family=()):
    yield family
    for mask in range(first,1<<n):
        if all(mask&other!=other for other in family):
            yield from clutters(n,mask+1,family+(mask,))


def extensions(n,words,edges,lifted):
    bit=1<<n
    for i,w in enumerate(words):
        allowed=bit-1-w
        missing=0
        for edge in edges:
            if not edge&w:
                allowed&=edge
                missing+=1
        row=sum(1<<a for a,v in enumerate(lifted)
                if v&w==w and (v^w)&(allowed|bit))
        yield i,row,missing,allowed


def pairs(rows):
    # Enumerate nonempty subfamilies of the admissible old words.
    fam=[(0,0)]
    for i,r in rows:
        inc=[(u|1<<i,v|r) for u,v in fam]
        yield from inc
        fam.extend(inc)


def check(n,weak=False):
    cases=list(clutters(n))
    total=0
    for d in range(n):
        words,h=game(n,d)
        lifted,H=game(n+1,d+1)
        seen=set()
        for edges in cases:
            key=[]
            for i,w in enumerate(words):
                a=0
                for e in edges:
                    if not e&w:
                        a|=e
                allowed=(a or ((1<<n)-1-w))|(1<<n)
                row=sum(1<<j for j,v in enumerate(lifted)
                        if w&v==w and (v^w)&allowed)
                key.append((i,row))
            if weak:
                key=[(i,r) for i,r,m,a in extensions(n,words,edges,lifted) if a]
            sig=tuple(key)
            if sig in seen:
                continue
            seen.add(sig)
            for s,w in pairs(key):
                total+=1
                if H(w)<=h(s):
                    raise ValueError((n,d,edges,s,w,h(s),H(w)))
        print(n,d,len(cases),len(seen),total,H.cache_info().currsize,flush=True)
        h.cache_clear()
        H.cache_clear()
    return total


def largest(words,allowed,w):
    a=allowed[w]
    while a:
        b=a
        for v in words:
            if not v&a:
                b&=allowed[v]
        if a==b:
            return a
        a=b
    return 0


class Star(TestCase):
    def test_all_core_families(self):
        self.assertEqual([check(n) for n in range(1,6)],[1,6,63,2235,1447700])

    def test_simulation(self):
        for n in range(1,6):
            for d in range(n):
                words,h=game(n,d)
                lifted,H=game(n+1,d+1)
                for core in range(1,1<<n):
                    rows=[]
                    for i,w in enumerate(words):
                        additions=(1<<n) if w&core else core
                        row=sum(1<<j for j,b in enumerate(lifted)
                                if b&w==w and (b^w)&additions)
                        rows.append((i,row))
                    for s,w in pairs(rows):
                        self.assertGreaterEqual(H(w),h(s),(n,d,s,core))
                h.cache_clear()
                H.cache_clear()

    def test_smaller(self):
        self.assertEqual([check(n,True) for n in range(1,5)],[1,6,51,1304])

    def test_weak_exception(self):
        words,h=game(5,1)
        lifted,H=game(6,2)
        family=0
        legal={}
        for i,r,m,a in extensions(5,words,(3,5,26,28),lifted):
            self.assertTrue(a)
            legal[words[i]]=a
            family|=r
        self.assertTrue(all(not largest(words,legal,w) for w in words))
        self.assertEqual(h(31),3)
        self.assertEqual(H(family),3)
        big={v for i,v in enumerate(lifted) if family>>i&1}
        self.assertEqual(big,{6,9,17,33,34,36,40,48})
        def trace(w):
            return (1,bool(w&8),bool(w&(1 if w&8 else 16))) if w&9 else (
                0,bool(w&2),bool(w&4))
        self.assertEqual(len(set(map(trace,big))),8)

    def test_greatest_core(self):
        # Arbitrary nonempty legal replacement sets on the old layer.
        from itertools import product
        for n in range(1,5):
            for d in range(n):
                words,_=game(n,d)
                masks=range(1,1<<n)
                choices=[[a for a in masks if not w&a] for w in words]
                for values in product(*choices):
                    legal=dict(zip(words,values))
                    for w in words:
                        c=largest(words,legal,w)
                        if c:
                            self.assertFalse(c&w)
                        for a in masks:
                            if w&a:
                                continue
                            valid=all(v&a or not a&~legal[v] for v in words)
                            if a==c:
                                self.assertTrue(valid)
                            if valid:
                                self.assertEqual(a&c,a)
