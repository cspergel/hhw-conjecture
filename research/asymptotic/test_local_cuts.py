"""Finite checks for local cuts. Standard library only."""
from functools import lru_cache
from itertools import combinations
from unittest import TestCase


def submasks(w):
    s=w
    while s:
        yield s
        s=(s-1)&w


def verify_projection(n,d):
    # y is bit 0, x is the new bit n.
    x,y=1<<n,1
    full=2*x-1
    words=[w for w in range(x) if w.bit_count()==d]
    count=0
    for mask in range(1,1<<len(words)):
        family=[w for i,w in enumerate(words) if mask>>i&1]
        lifts={w|a for w in family for a in [1<<j for j in range(n+1)]
               if not w&a and (w|a)&(x|y)}
        for w in family:
            direct=w|x
            swap=(w&~y)|y|(x if w&y else 0)
            assert direct in lifts and swap in lifts
            # All prefix tests avoiding x,y have the same outcomes.
            assert direct&~(x|y)==swap&~(x|y)
        # A simulated path that never touches x,y cannot keep
        # two W+x possibilities as the only two real candidates
        # just before its final query. Enumerate every prefix family.
        @lru_cache(None)
        def walk(actual):
            old=[w for w in family if w|x in actual]
            if len(old)<2:
                return
            assert len(actual)>=3
            for q in submasks(full&~(x|y)):
                pos=frozenset(v for v in actual if v&q)
                if pos and len(pos)!=len(actual):
                    walk(pos)
                    walk(actual-pos)
        walk(frozenset(lifts))
        walk.cache_clear()
        count+=1
    return count


class LocalCuts(TestCase):
    def test_lifts(self):
        n=sum(verify_projection(k,d) for k in range(1,6) for d in range(k))
        self.assertEqual(n,2223)

    def test_debits(self):
        # Base debt in units of 1/10000, max pending pairs,
        # initial charge count and cleanup waivers.
        cases=[(-6010,2,0,1),(-6010,4,0,1),(-6010,1,0,1),
               (-3005,2,0,0),(0,2,0,0),(-2020,2,0,0),
               (3990,2,1,0)]
        for base,limit,init,free in cases:
            for q in range(limit+1):
                m=init+max(0,q-free)
                self.assertLessEqual(m,3)
                self.assertLessEqual(base+3990*q,3990*m)
        self.assertGreater(2*3990,8420-2600)

    def test_histories(self):
        # Abstract incidence histories on four triple occurrences.
        # Free to reuse either port after deletion at its opposite end.
        # A fixed earliest death order suffices by relabeling.
        @lru_cache(None)
        def walk(live,used,edges,fresh):
            # Every newly opened edge is represented by a pair of
            # fresh-endpoint bits, none if both slots were recycled.
            # Consume history at intermediate cuts too. Each entry
            # records both endpoints (including recycled ones).
            dead=15-sum(1<<v for v in live)
            past=[(ends,f) for ends,f in fresh if ends&dead]
            m=len(past)
            self.assertGreaterEqual(sum((f&dead).bit_count() for _,f in past),m)
            # A destroyed edge used by a surviving occurrence can
            # remove at most one incidence at a dead occurrence.
            candidates=[i for i,(ends,_) in enumerate(past) if ends&~dead]
            for omit in range(1<<len(candidates)):
                skipped={i for j,i in enumerate(candidates) if omit>>j&1}
                choices={0}
                for i,(_,f) in enumerate(past):
                    if i not in skipped:
                        choices.update({s|(1<<v) for s in choices
                                        for v in range(4) if (f&dead&~s)>>v&1})
                self.assertGreaterEqual(3*max(s.bit_count() for s in choices),
                                        m-len(skipped))
            if not live:
                return
            v=min(live)
            walk(live-{v},used,tuple(e for e in edges if v not in e),fresh)
            if len(fresh)>=5:
                return
            for a,b in combinations(sorted(live),2):
                if (a,b) in edges:
                    continue
                # Allow even cyclic intermediate graphs in this test.
                occupied=[sum(v in e for e in edges) for v in range(4)]
                for i in range(int(used[a]==occupied[a]),1+int(used[a]<3)):
                    for j in range(int(used[b]==occupied[b]),1+int(used[b]<3)):
                        u=list(used)
                        u[a]+=i
                        u[b]+=j
                        walk(live,tuple(u),tuple(sorted(edges+((a,b),))),
                             tuple(sorted(fresh+(((1<<a)|(1<<b),(i<<a)|(j<<b)),))))
        walk(frozenset(range(4)),(0,)*4,(),())
