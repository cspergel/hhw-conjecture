"""Literal-path checks for INTERLEAVED_RECORD.md. Python 3.10+."""
from functools import lru_cache
from unittest import TestCase


def bits(mask):
    while mask:
        yield mask & -mask
        mask &= mask-1


def moves(pool, good, bad, live, j, slack=0):
    q = pool & ~good
    if not q or q & bad:
        yield bool(q), good, bad, live, j, 'forced'
        return
    contacts = [(i, row & q) for i, row in enumerate(live) if row & q]
    double = [(i, part) for i, part in contacts if part.bit_count() >= 2]
    if double:
        for i, part in double:
            yield True, good, bad, live[:i]+(part,)+live[i+1:], j, 'shrink'
    elif j and q.bit_count() <= 2+slack and all(live[i].bit_count()>2 for i,_ in contacts):
        yield False, good|q, bad, tuple(r & ~q for r in live), j, 'miss'
    elif contacts:
        for i, part in contacts:
            yield True, good, bad|part, live[:i]+live[i+1:], j, 'fix'
    else:
        assert q.bit_count() >= (3 if j else 2)
        yield True, good, bad, live+(q,), j+1, 'open'


def mass(n, d, good, bad, live):
    from math import comb
    k = d-bad.bit_count()
    free = n-(good|bad).bit_count()-sum(row.bit_count() for row in live)
    coef = [comb(free,i) for i in range(min(k,free)+1)]
    for row in live:
        nxt = [0]*(k+1)
        for i,x in enumerate(coef):
            for b in range(1,min(k-i,row.bit_count())+1):
                nxt[i+b] += x*comb(row.bit_count(),b)
        coef = nxt
    return coef[k] if k<len(coef) else 0


class Interleaved(TestCase):
    def test_restrictions(self):
        from itertools import combinations
        for n,d in [(6,2),(9,3)]:
            words=[sum(c) for c in combinations(bits((1<<n)-1),d)]
            for g,b,rows in [(0,0,(7,)),(0,0,(3,)),(1,2,())]+(
                    [(0,0,(7,56)),(0,0,(7,24)),(1,2,(28,)),(3,0,(12,48))] if d==3 else []):
                j=b.bit_count()+len(rows)
                def family(g,b,rows):
                    return {a for a in words if not a&g and a&b==b and all(a&r for r in rows)}
                before=family(g,b,rows)
                for pool in range(1,1<<n):
                    for hit,x,y,R,k,name in moves(pool,g,b,rows,j):
                        after=family(x,y,R)
                        self.assertTrue(after and after<=before)
                        self.assertEqual(len(after),mass(n,d,x,y,R))
                        self.assertTrue(all(bool(a&pool)==hit for a in after))
                        self.assertEqual(k,y.bit_count()+len(R))

    def test_prefix_accounting(self):
        for d in range(2,60):
            for j in range(1,d):
                for t in range(j+1):
                    L=j+(j-t)+j
                    self.assertEqual(L+t,3*j)
                    self.assertGreaterEqual(3*d-2*j-j,3*(d-j))

    def test_certificate(self):
        import gzip, hashlib, os, sys
        from pathlib import Path
        path=Path(os.environ.get("HHW_927",Path(__file__).resolve().parents[2]/"hhw_927.bin.gz"))
        if not path.exists():
            self.skipTest("set HHW_927 to the certificate path")
        data=gzip.decompress(path.read_bytes())
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "e6d416922b0e74105fdb5466cf347624e1bd1ec5c37edbaefab2be5647a5b378")
        if sys.byteorder!='little':
            self.skipTest('preorder replay requires little endian')
        tree=memoryview(data).cast('I')
        @lru_cache(None)
        def right(i):
            k=i+1
            pending=1
            while pending:
                pending+=1 if tree[k] else -1
                k+=1
            return k
        ends=[]
        def replay(i,g,b,rows,j,path):
            B=len(path)-j-b.bit_count()
            if j:
                self.assertLess(B,j)
                self.assertLessEqual(g.bit_count(),2*B)
                self.assertLessEqual(mass(27,9,g,b,rows),2**(25-len(path)))
            if j==9:
                ends.append((path,B,g.bit_count(),tuple(r.bit_count() for r in rows)))
                return
            self.assertTrue(tree[i])
            for hit,x,y,R,k,name in moves(tree[i],g,b,rows,j):
                replay(right(i) if hit else i+1,x,y,R,k,path+name[0])
        replay(0,0,0,(),0,'')
        print('Record traces',len(ends),ends[:4])
        self.assertEqual(ends,[('ofooooofomfmfoffmo',3,6,(3,3,3))])

    def test_crossing(self):
        from math import comb
        # log2(3125/256)>4-25/64 and log2(6/5)>.26
        self.assertGreater(3125**64,256**64*2**(256-25))
        self.assertGreater(6**50,5**50*2**13)
        for k in range(1,45):
            self.assertGreaterEqual(comb(5*k,k)*(5*k+1)*256**k,3125**k)
            for e in range(k+1):
                self.assertGreaterEqual(comb(5*k+e,k)*5**e,comb(5*k,k)*6**e)

    def test_banked_misses(self):
        # A singleton miss allows one subsequent width-three miss.
        self.assertEqual(next(moves(7,0,0,(56,),1))[5],'open')
        self.assertEqual(next(moves(7,0,0,(56,),1,1))[5],'miss')
        # The allowance cannot override a pair resolution.
        self.assertEqual(next(moves(7,0,0,(9,),1,1))[5],'fix')
