"""Local accounting audit on labelled hypergraphs, independent of d."""
from itertools import combinations, combinations_with_replacement
from unittest import TestCase


def outcomes(edges, query, capped):
    """Yield cost, defectives, goods, bonus, surviving edges for each legal choice."""
    def incident(x):
        return sum(x in e for e in edges)

    high = [x for x in query if incident(x) == 2]
    if high:
        for x in high:
            yield 1, 1, 0, 1, [e for e in edges if x not in e]
    elif len(query) >= 3:
        for triple in combinations(query, 3):
            yield 1, 0, 0, 0, edges + [frozenset(triple)]
    elif len(query) == 2 and any(query <= e for e in edges):
        yield 2, 1, 0, 1, [e for e in edges if not query <= e]
    elif len(query) == 2 and capped:
        touched = [x for x in query if incident(x)]
        if not touched:
            yield 2, 1, 0, 0, edges
        for x in touched:
            yield 1, 1, 0, 0, [e for e in edges if x not in e]
    else:
        def reduce_pairs(active, cost, removed):
            shared = {x for p in active if len(p) == 2 for x in p
                      if sum(x in e for e in active) > 1}
            if shared:
                for x in shared:
                    yield from reduce_pairs([e for e in active if x not in e], cost, removed+1)
            else:
                pairs = sum(len(e) == 2 for e in active)
                yield cost+pairs, removed+pairs, len(query), 0, [e for e in active if len(e) != 2]

        yield from reduce_pairs([e-query for e in edges], 1, 0)


def audit(n=6):
    vertices = range(n)
    triples = list(map(frozenset, combinations(vertices, 3)))
    queries = [frozenset(q) for k in range(1, n+1) for q in combinations(vertices, k)]
    graphs = moves = 0
    for size in range(2*n//3+1):
        for group in combinations_with_replacement(triples, size):
            if any(sum(x in e for e in group) > 2 for x in vertices):
                continue
            graphs += 1
            for q in queries:
                for cap in (False, True) if len(q) == 2 else (False,):
                    for cost, r, g, z, result in outcomes(list(group), q, cap):
                        moves += 1
                        check = (all(len(e) == 3 for e in result)
                                 and all(sum(x in e for e in result) <= 2 for x in vertices)
                                 and 2*cost >= 4*r + g + int(g == 1) + 2*(len(result)-size+z)
                                 and (r <= g+z or (cap and r == 1))
                                 and (not cap or g != 2))
                        if not check:
                            raise AssertionError((group, q, cap, cost, r, g, z, result))
    return graphs, moves


class Audit(TestCase):
    def test_six_vertices(self):
        graphs, moves = audit()
        self.assertGreater(graphs, 100)
        self.assertGreater(moves, 10000)


if __name__ == "__main__":
    print("Graphs and local moves:", audit())
