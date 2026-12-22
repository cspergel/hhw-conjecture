"""Independent finite-family checker for THREE_TRIPLE_CHAIN.md."""
from itertools import combinations
from functools import lru_cache
from unittest import TestCase


def family(n):
    clauses = tuple(frozenset(range(i,i+3)) for i in (0,3,6))
    rows = [s for s in combinations(range(n),6)
            if all(not p.isdisjoint(s) for p in clauses)]
    cols = [0]*n
    for j,s in enumerate(rows):
        for i in s:
            cols[i] |= 1 << j
    return (1 << len(rows))-1,cols,clauses


def checker(cols):
    @lru_cache(maxsize=24000)
    def fails(rows,clauses,budget,depth):
        total = rows.bit_count()
        if total <= 1:
            return False
        if total > 2**budget:
            return True
        live = [i for i,c in enumerate(cols) if 0 < (c & rows) < rows]
        fixed = {i for i,c in enumerate(cols) if c & rows == rows}
        active = {p.intersection(live) for p in clauses if p.isdisjoint(fixed)}
        # Remove implied requirements only for symmetry and pair detection.
        groups = tuple(p for p in active if not any(q < p for q in active))
        assert all(len(p)>=2 for p in groups)
        for p in groups:
            if len(p)==2 and all(p==q or p.isdisjoint(q) for q in groups):
                sub = rows & cols[min(p)]
                assert 0 < sub < rows
                return fails(sub,clauses,budget-1,depth)
        if depth == 0:
            return False
        equiv = {}
        for i in live:
            sig = tuple(i in p for p in groups)
            equiv.setdefault(sig,[]).append(i)
        classes = sorted(equiv.values(),key=len)
        half = 2**(budget-1)

        def inspect(j, query, hits):
            if j == len(classes):
                amt = hits.bit_count()
                if not amt or amt==total or total-amt>half:
                    return True
                options = [(hits,clauses+(frozenset(query),)),(rows^hits,clauses)]
                if amt < total-amt:
                    options.reverse()
                return any(fails(child,ps,budget-1,d)
                           for d in dict.fromkeys([min(1,depth-1),depth-1]) for child,ps in options)
            if not inspect(j+1,query,hits):
                return False
            for i in classes[j]:
                hits |= rows & cols[i]
                if hits.bit_count()>half:
                    break
                query += (i,)
                if not inspect(j+1,query,hits):
                    return False
            return True
        return inspect(0,(),0)
    return fails


class ExplicitAudit(TestCase):
    def test_seventeen(self):
        r,cols,p = family(17)
        self.assertEqual(r.bit_count(),4725)
        for ids,d,size in [([9,10],-7,2484),([9,10,11],7,3024),
                           ([0],-3,2679),([0,3],7,3222),
                           ([0,1],3,3591),([0,9],10,2787)]:
            q = frozenset(ids)
            hits = 0
            for i in q:
                hits |= cols[i]
            selected = hits if d>0 else r^hits
            ps = p+(q,) if d>0 else p
            self.assertEqual(selected.bit_count(),size)
            fails = checker(cols)
            self.assertFalse(fails(selected,ps,12,0))
            self.assertTrue(fails(selected,ps,12,abs(d)),ids)
            fails.cache_clear()


if __name__ == '__main__':
    import unittest
    unittest.main()
