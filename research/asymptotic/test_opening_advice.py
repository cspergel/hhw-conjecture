"""Finite genuine-path checks for OPENING_ADVICE.md."""
from collections import defaultdict
from fractions import Fraction as Q
from math import prod
from random import Random
from unittest import TestCase
from test_layer_replay import tree


class Advice(TestCase):
    def test_genuine_paths(self):
        rng = Random(482)
        events = set()
        for n in range(5,10):
            mask = (1<<n)-1
            for k in range(1,n-1):
                clauses = [7, 3<<(n-2)] if k>=2 else [7]
                latent = [(d,d|y) for d in range(mask+1) if d.bit_count()==k
                          and all(d&q for q in clauses)
                          for y in (1<<i for i in range(n)) if not d&y]
                for delay in (0,1,2):
                    nodes = {}
                    paths = dict(tree(sorted({x for d,x in latent}),mask,rng,nodes))
                    sums = defaultdict(int)
                    for d,x in latent:
                        used = goods = h = ignored = 0
                        active, sizes, advice = [], [], []
                        stored, hits = clauses.copy(),clauses.copy()
                        for i,hit in enumerate(paths[x]):
                            q = nodes[paths[x][:i]] & ~goods
                            if hit:
                                hits.append(q)
                            else:
                                goods |= q
                            if i>=delay and q.bit_count()>=2 and not used&q:
                                used |= q
                                if hit:
                                    h += 1
                                    nxt = [u&~q if 0<u&q<q else u for u in stored]
                                    ok = all(u&(d if a<len(clauses) else x)
                                             for a,u in enumerate(nxt))
                                    if (q&x).bit_count()==1 and ok:
                                        stored = nxt
                                        active.append(q)
                                        sizes.append(q.bit_count())
                                        events.add('tracked')
                                    else:
                                        advice.append(i)
                                        events.add('blocked' if (q&x).bit_count()==1
                                                   else 'multi')
                            elif any(0<u&q<u and u&q&x for u in active):
                                advice.append(i)
                                ignored += 1
                                events.add('ignore')
                                continue
                            else:
                                active = [u&~q if 0<u&q<u else u for u in active]
                            if hit:
                                stored.append(q)
                        c = len(hits)-len({u&x for u in hits if (u&x).bit_count()==1})
                        self.assertLessEqual(len(advice),c)
                        self.assertLessEqual(sum(u.bit_count()>1 for u in active),ignored)
                        weight = prod(Q(b,u.bit_count()) for b,u in zip(sizes,active))
                        self.assertGreaterEqual(weight,Q(2)**(h-len(advice)))
                        sums[tuple(advice)] += weight
                    self.assertLessEqual(max(sums.values()),len(latent))
        self.assertEqual(events,{'tracked','multi','blocked','ignore'})
