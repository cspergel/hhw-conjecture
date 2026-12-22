"""Research tests for TWO_PAIR_BOUND.md. No search over the starting cores."""
from test_six_census import shape, count, excluded, reduce_state
from itertools import product
from unittest import TestCase
from pathlib import Path
import re
from test_shared_singleton import remaining

def census(r):
    for row in Path(__file__).with_name('SIX_CENSUS.md').read_text().splitlines():
        if row.startswith('| %d | '%r) and '\x60' in row:
            yield from re.findall(r'\x60(\d+)\x60',row)


def pools(code,r=2):
    return shape(6,[(int(a),int(b)) for a,b in zip(code[::2],code[1::2])],range(r))

def splits(code):
    # Count private contacts in each pool independently. The common
    # positions are the initial bits in shape(). All surplus items are free.
    p = pools(code)
    width = max(x.bit_length() for x in p)
    shared = (1<<(len(code)//2))-1
    choices = []
    for x in [v & ~shared for v in p]+[(1<<26)-(1<<width)]:
        group = [0]
        while x:
            group.append(group[-1] | (x&-x))
            x &= x-1
        choices.append(group)
    total = count(8,26,p)
    for flags in product(*choices):
        q = sum(flags)
        if not q:
            continue
        n = 26-q.bit_count()
        miss = tuple(x&~q for x in p)
        z = count(8,n,miss)
        if not 0<z<total or max(z,total-z)>65536:
            continue
        m,h = (n,reduce_state(miss)),(26,reduce_state(p+(q,)))
        assert count(8,*h)==total-z
        yield q,m,h


def clear():
    count.cache_clear()
    excluded.cache_clear()


def survives(m,h):
    result = not any(excluded(8,n,p,16,d) for d in (2,4,6) for n,p in (m,h))
    clear()
    return result


# Code, candidate count at capacity, then first-level survivors mapped
# to a failing seventh answer. M = miss and H = hit.
cases = {
    '0203121435': (8,{}),
    '020314243545': (8,{}),
    '020314242545': (6,{}),
    '0203121425': (7,{}),
    '0203141523': (11,{}),
    '02031415': (11,{28672:'H'}),
    '0203142545': (16,{14336:'M'}),
    '01021345': (11,{28672:'M'}),
    '0203142435': (17,{640:'H',14336:'M'}),
    '0203142425': (13,{320:'M',2560:'M',14336:'M'}),
    '0203123445': (19,{576:'M',6208:'H',6272:'H',768:'H',14336:'M'}),
    '0203142445': (13,{14336:'M'}),
    '0203121423': (11,{2304:'M'}),
    '02031214': (17,{48:'H',144:'H',4608:'M',28672:'M'}),
}

# Eighth splits remaining in the indicated seventh miss.
extra = {
    ('0203142545',14336): {2176:'M',3072:'M'},
    ('0203123445',14336): {320:'M',2304:'M',2560:'M'},
    ('0203142445',14336): {2176:'M',2560:'M'},
    ('0203121423',2304): {256:'H'},
    ('02031214',4608): {512:'H'},
}


class TwoPair(TestCase):
    def test_cut(self):
        codes = list(census(2))
        self.assertEqual(len(set(codes)),38)
        self.assertEqual({k for k in codes if count(8,26,pools(k))>105800},set(cases))
        self.assertEqual(max(count(8,26,pools(k)) for k in set(codes)-set(cases)),105554)
        self.assertEqual(count(8,26,pools('02031415')),count(8,26,pools('0203141523')))

    def test_queries(self):
        for code,(size,answers) in cases.items():
            with self.subTest(code=code):
                menu = list(splits(code))
                self.assertEqual(len(menu),size)
                self.assertEqual({q for q,m,h in menu if survives(m,h)},set(answers))

    def test_continuations(self):
        for code,(_,answers) in cases.items():
            for q,m,h in splits(code):
                if q not in answers:
                    continue
                with self.subTest(code=code,q=q):
                    n,p = m if answers[q]=='M' else h
                    options = extra.get((code,q),{})
                    self.assertEqual({a for a,_,_ in remaining(n,p,16)},set(options))
                    for a,answer in options.items():
                        if answer=='M':
                            child = n-a.bit_count(),reduce_state(tuple(x&~a for x in p))
                        else:
                            child = n,reduce_state(p+(a,))
                        self.assertTrue(excluded(8,*child,15,7))
                        clear()

    def test_structure(self):
        saturated = set()
        for k in set(census(2))-cases.keys():
            p = pools(k)
            if all(sum(bool(x&y) for y in p)==3 for x in p[:2]):
                saturated.add(k)
                self.assertTrue(p[0]&p[1])
        self.assertEqual(saturated,{'010213','01021324'})
        both = next(line for line in Path(__file__).with_name('SIX_CENSUS.md').read_text().splitlines()
                    if line.startswith('| 2 | Both |'))
        self.assertEqual(len(set(re.findall(r'\x60(\d+)\x60',both))-cases.keys()),17)
