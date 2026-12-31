"""Finite checks for LAST_SWAP.md. No external packages."""
from functools import lru_cache
from itertools import combinations, product
from unittest import TestCase


def grid(r,s,base,columns=None):
    # A word has one absent X and one present Z, or is all X.
    x=(1<<r)-1
    words=[(x^(1<<i))|(1<<(r+j)) for i in range(r) for j in range(s)
           if columns is None or columns[j]>>i&1]
    if base:
        words.append(x)
    tests={sum(1<<i for i,w in enumerate(words) if w&q)
           for q in range(1,1<<(r+s))}
    full=(1<<len(words))-1

    @lru_cache(None)
    def avoid(state,length,hits):
        # Can some splitting tree keep EVERY path below at least
        # one of the two thresholds?
        if length<=0 and hits<=0:
            return False
        if state.bit_count()<=1:
            return True
        if hits<=0 and state.bit_count()>1<<(length-1):
            return False
        for q in tests:
            yes,no=state&q,state&~q
            if yes and no and avoid(yes,length-1,hits-1) and avoid(no,length-1,hits):
                return True
        return False

    if columns is None:
        L=r-1+(s-1+base).bit_length()
        assert not avoid(full,L,r-1+base)
        assert avoid(full,L+1,0)
    else:
        degrees=sorted((v.bit_count() for v in columns),reverse=True)
        for j,k in enumerate(degrees):
            assert not avoid(full,k-1+(j+base).bit_length(),k-1+base)
    avoid.cache_clear()


class LastSwap(TestCase):
    def test_exact(self):
        for r in range(1,6):
            for s in range(1,6):
                if r+s>8:
                    continue
                for base in (0,1):
                    grid(r,s,base)

    def test_irregular(self):
        for pattern in range(1,1<<9):
            cols=[(pattern>>(3*i))&7 for i in range(3)]
            if all(cols):
                for base in (0,1):
                    grid(3,3,base,cols)

    def test_prefix(self):
        # By relabeling take the first d items defective. Check
        # eligibility and preservation directly on short histories.
        seen=0
        for n in range(2,7):
            for d in range(1,n):
                D=(1<<d)-1
                full=(1<<n)-1
                for qs in combinations(range(1,1<<n),3):
                    protected=covered=0
                    for q in qs:
                        a=q&D
                        if not a:
                            covered|=q
                        elif a.bit_count()==1:
                            protected|=a
                    U=D&~protected
                    Z=full&~(D|covered)
                    if not Z:
                        continue
                    before=tuple(bool(D&q) for q in qs)
                    for i in range(d):
                        for j in range(d,n):
                            if Z>>j&1:
                                word=D^(1<<i)^(1<<j)
                                eligible=all((q&D)!=(1<<i) or q>>j&1 for q in qs)
                                self.assertEqual(tuple(bool(word&q) for q in qs)==before,eligible)
                                if U>>i&1:
                                    self.assertTrue(eligible)
                                seen+=1
        self.assertGreater(seen,100000)

    def test_sibling(self):
        # r unprotected items, d-r private singleton hits,
        # then a final miss on s goods. Verify the exact sibling.
        for d in range(1,6):
            for r in range(1,d+1):
                for s in range(1,6):
                    D=(1<<d)-1
                    known=D^((1<<r)-1)
                    sibling={w for w in range(1<<(d+s)) if w.bit_count()==d
                             and w&known==known and w&~D}
                    exchanges={D^(1<<i)^(1<<(d+j))
                               for i in range(r) for j in range(s)}
                    self.assertTrue(exchanges<=sibling)
                    if min(r,s)==1:
                        self.assertEqual(exchanges,sibling)

    def test_parallel_swaps(self):
        # Check retention counts for every collection of nonsingleton
        # edges on four original defectives and all alternative counts.
        n=4
        edges=[u for u in range(1,1<<n) if u.bit_count()>=2]
        masks={e:sum(1<<m for m in range(1<<n) if m&e) for e in edges}
        for sizes in product(range(3),repeat=n):
            counts=[]
            for kept in range(1<<n):
                ways=1
                for i,b in enumerate(sizes):
                    if not kept>>i&1:
                        ways*=b
                counts.append(ways)
            total=sum(counts)
            factors=[sum(c for m,c in enumerate(counts) if e&m) for e in edges]
            for family in range(1<<len(edges)):
                survival=total
                valid=(1<<(1<<n))-1
                for j,e in enumerate(edges):
                    if family>>j&1:
                        survival*=factors[j]
                        valid&=masks[e]
                actual=sum(c for m,c in enumerate(counts) if valid>>m&1)
                self.assertGreaterEqual(actual*total**family.bit_count(),survival)

    def test_block(self):
        # Disjoint triples 012 and 345, positive link 03.
        words=[w for w in range(64) if w.bit_count()==2 and w&7 and w&56]
        self.assertEqual(len(words),9)
        hits=[w for w in words if w&9]
        self.assertEqual(len(hits),5)
        for q in (6,48):
            self.assertTrue(any(w&q for w in hits))
            hits=[w for w in hits if not w&q]
        self.assertEqual(hits,[9])
