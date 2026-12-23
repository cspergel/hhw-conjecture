# The common 23-item problem must open with a fresh triple

**Unreviewed computer-assisted research draft.** Assume the contraction
identity and earlier reductions of [THREE_DISJOINT](THREE_DISJOINT.md)
and [THREE_TRIPLE_CHAIN](THREE_TRIPLE_CHAIN.md). Write A and B for
items in two different positive triples, a for a second item of A's
triple and F for a fresh position. Multiple F always mean distinct
items. A hit exclusion applies to supersets and a miss exclusion
applies to subsets.

## A small two-triple bound

With six defectives in 20 items, two disjoint positive triples require
at least 16 tests. There are 17,011 assignments. At proposed height
15 use the following boundaries, checking budget 14 in each child.

| Query | Answer used | Reason |
|---|---|---|
| Aa | Hit | Depth 8 suffices |
| AB | Hit | Depth 8 |
| A and F | Miss | Depth 8 |
| A and two F | Hit | Depth 8 |
| Two F | Miss | Depth 8 |
| Three F | Hit | Three positive triples on (6,20) require 15 by THREE_TRIPLE_CHAIN |

These cover every possible width by inclusion. The local depths are
sufficient, without a claim of minimality.

## The forced opening

For seven defectives and three disjoint positive triples on 23 items,
at height 17 only three F or A and F survived THREE_DISJOINT.
On a miss of A and F, 21 positions remain. The isolated positive
pair contracts for one, leaving two disjoint triples on (6,20) with
budget 15. The preceding bound rules that out.

Thus three F is forced. Its hit gives four disjoint positive triples
with 38,367 assignments and height 16 available. This is an opening
constraint after contraction, not an order imposed on the original
strategy.

## The next choice on a hit

Four disjoint triples on (7,20) require at least 16 tests. At proposed
height 15 the same six boundaries in the table apply. Use depth eight
on Aa, AB, A and two F, two F, and three F, with the answers in the
table. On a miss of A and F, contract the shortened pair. The remaining
three triples on (6,17) would need to fit 13, violating THREE_TRIPLE_CHAIN.

Now take four disjoint triples on (7,23) at proposed height 16.
Hits on Aa, AB, A and three F, or five F fail in eight levels at
budget 15. A miss on A and F contracts to three disjoint triples on
(6,20) with budget 14. A miss on three F gives the impossible (7,20)
case just established. Only two queries remain:

| Query | Miss assignments | Hit assignments |
|---|---:|---:|
| A and two F | 14,283 | 24,084 |
| Four F | 14,445 | 23,922 |

This still leaves both choices unresolved. Ruling them both out would
exclude all five original graph codes in THREE_DISJOINT, irrespective
of the first fresh triple's miss. They remain included in the current
upper bound of 28.

Run python -m unittest -v test_forced_three test_three_triple_chain.
[Tests](test_forced_three.py) check the bounded exclusions and the
shapes before contraction. No global result about M(9,27) is asserted.
