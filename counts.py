"""Exact counts for positive triples. Bit i represents item i."""
from fractions import Fraction
from itertools import product


def polynomial(n, edges):
    """Coefficient j counts hitting sets of size j on n labelled items."""
    edges = tuple(edges)
    if n < 0 or any(e <= 0 or e >= 1 << n for e in edges):
        raise ValueError("edge outside universe or empty")
    counts = [0] * (n + 1)
    for mask in range(1 << n):
        if all(mask & e for e in edges):
            counts[mask.bit_count()] += 1
    return counts


def multiply(left, right):
    result = [0] * (len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def moments(coefficients):
    """P(all edges hit), E[size | all hit] under iid Bernoulli(1/4)."""
    n = len(coefficients) - 1
    weights = [c * 3**(n-i) for i, c in enumerate(coefficients)]
    total = sum(weights)
    return Fraction(total, 4**n), Fraction(sum(i*w for i, w in enumerate(weights)), total)


def blocks():
    """Two adjacent triples and mutually disjoint unmatched neighbours.

    Label neighbours by order of first appearance on the unshared slots.
    Zero denotes an unused slot. Repeated identical central triples allowed.
    """
    for overlap in range(1, 4):
        slots = 6 - 2*overlap
        for labels in product(range(slots+1), repeat=slots):
            if any(x > 1 + max(labels[:i], default=0) for i, x in enumerate(labels)):
                continue
            if any(labels.count(x) > 3 for x in set(labels) - {0}):
                continue
            n = 6 - overlap
            edges = [7, (1 << overlap)-1 | ((1 << (3-overlap))-1) << 3]
            for x in range(1, max(labels, default=0)+1):
                edge = sum(1 << (overlap+i) for i, v in enumerate(labels) if v == x)
                while edge.bit_count() < 3:
                    edge |= 1 << n
                    n += 1
                edges.append(edge)
            yield n, tuple(edges)


if __name__ == "__main__":
    cases = list(blocks())
    print("Blocks:", len(cases), "assignments:", sum(1 << n for n, _ in cases))
    results = [moments(polynomial(n, edges)) for n, edges in cases]
    print("Minimum normalized probability factor:",
          min(p * 2**len(e) / Fraction(37, 32)**(len(e)-2)
              for (_, e), (p, _) in zip(cases, results)))
    print("Maximum mean excess per triple:",
          max((mu-Fraction(n, 4))/len(e) for (n, e), (_, mu) in zip(cases, results)))
