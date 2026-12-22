"""Bounded child checks for SEVENTH.md. No full search on either (8,26) core."""
from itertools import product
from unittest import TestCase
from test_forest_prefix import count, excluded, reduce_state
from test_sixth import shape

MATCH = [(0,1),(2,3)]
PATH = [(0,1),(1,2)]


def types(edges):
    # One private position per selected pool, plus fresh positions.
    pools = shape(6, edges)
    occupied = max(x.bit_length() for x in pools)
    singles = [x & ~sum(1 << j for j in range(len(edges))) for x in pools]
    total = count(8,26,pools)
    for flags in product(range(2), repeat=6):
        if edges == MATCH:
            blocks = sorted([sorted(flags[:2],reverse=True),sorted(flags[2:4],reverse=True)],reverse=True)
            rep = blocks[0]+blocks[1]+sorted(flags[4:],reverse=True)
        else:
            rep = [max(flags[0],flags[2]),flags[1],min(flags[0],flags[2])]+sorted(flags[3:],reverse=True)
        if tuple(rep)!=flags:
            continue
        old = sum((x & -x)*f for x,f in zip(singles,flags))
        for fresh in range(27-occupied):
            q = old | (((1 << fresh)-1) << occupied)
            width = q.bit_count()
            if not width:
                continue
            miss = reduce_state(tuple(x & ~q for x in pools))
            z = count(8,26-width,miss)
            if max(z,total-z) <= 2**16 and 0 < z < total:
                yield (width,''.join(map(str,flags)).rstrip('0') or '-'), (26-width,miss), (26,reduce_state(pools+(q,)))


# Trim trailing zeros in the six-position mask. '-' means all fresh.
MATCH_PROOF = {(2,'11'):'M7',(2,'101'):'H7',(2,'10001'):'H3',
               (2,'1'):'M5',(3,'1'):'H7',(1,'00001'):'M1',
               (2,'00001'):'M6',(3,'00001'):'H1',(3,'-'):'M6',(4,'-'):'H5'}
PATH_PROOF = {(2,'11'):'M7',(3,'11'):'H6',(2,'101'):'H6',
              (2,'1001'):'H6',(2,'1'):'M6',(3,'1'):'?',
              (2,'0101'):'?',(3,'0101'):'H2',(2,'01'):'M3',
              (3,'01'):'?',(4,'01'):'H4',(1,'0001'):'M1',
              (2,'00011'):'H2',(2,'0001'):'M6',(3,'0001'):'iso',
              (3,'-'):'M5',(4,'-'):'?'}


class Seventh(TestCase):
    def test_projection(self):
        self.assertTrue(excluded(7,25,shape(5,[]),15,8))
        self.assertGreater(count(7,25,shape(5,[(0,1)])),2**15)
        count.cache_clear()
        excluded.cache_clear()

    def check_menu(self, edges, proof):
        entries = list(types(edges))
        self.assertEqual(len(entries),len(proof))
        self.assertEqual({k for k,_,_ in entries},set(proof))
        for key, miss, hit in entries:
            code = proof[key]
            if code=='iso':
                # Seven triples with the same path of length two, edge and two isolates
                # as the H7 entry (3, '1') in the matching menu.
                def incidence(state):
                    n,pools = state
                    self.assertEqual(n,26)
                    self.assertEqual([x.bit_count() for x in pools],[3]*7)
                    self.assertLessEqual(max(sum(x>>i & 1 for x in pools) for i in range(n)),2)
                    self.assertTrue(all((x&y).bit_count()<=1 for i,x in enumerate(pools)
                                        for y in pools[:i]))
                    return sorted(sum(bool(x&y) for y in pools if y!=x) for x in pools)
                other = next(h for k,m,h in types(MATCH) if k==(3,'1'))
                for state in hit, other:
                    self.assertEqual(incidence(state),[0,0,1,1,1,1,2])
                continue
            if code=='?':
                continue
            n,p = hit if code[0]=='H' else miss
            self.assertTrue(excluded(8,n,p,16,int(code[1:])), (key,code))
            count.cache_clear()
            excluded.cache_clear()

    def test_two_edges(self):
        self.check_menu(MATCH,MATCH_PROOF)

    def test_path_sizes(self):
        p = shape(6,PATH)
        for j,d in [(0,6),(1,7),(3,4)]:
            enlarged = tuple(x | ((i==j)<<16) for i,x in enumerate(p))
            self.assertTrue(excluded(8,26,enlarged,17,d))
            count.cache_clear()
            excluded.cache_clear()

    def test_adjacent(self):
        self.check_menu(PATH,PATH_PROOF)
