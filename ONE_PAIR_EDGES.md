# With one pair, at most three positions can be shared

**Unreviewed computer-assisted research draft.** Under the hypotheses of
[SIX_CENSUS](SIX_CENSUS.md), [SIXTH_PATH](SIXTH_PATH.md) and
[SEVENTH_PAIRS](SEVENTH_PAIRS.md), consider six positive pools in
either (8,26) core, including the two given triples. Suppose exactly
one is a pair. The budget after six hits is 17.

## Structural restrictions

At most three positions are shared. More strongly, if both members
of the pair are shared, **all five nonpair pools are mutually disjoint**.
The pair meets two of them in one item each. This is the only case
left for a pair occurring through test four, since it already has
two neighbors at birth. It cannot occur in the overlapping core:
the two given triples intersect. Thus in the overlapping core with
exactly one pair it must occur fifth or sixth and share just one item.

The remaining codes in the notation of SIX_CENSUS are

* Both starts: 0112, 011223, 011234, 0123, 012324.
* Disjoint start only: 01, 0102.

Read 01 as an edge from the unique pair (vertex 0) to vertex 1.
Vertex 0 has degree two only in 0102. These lists are upper bounds.

## Why binary contact is enough for the exclusions

Every one of the twelve excluded graphs has no vertex common to
every edge. The seventh query avoids shared items by SIXTH_PATH.
Two private items from one pool would force every old edge to meet
that pool by SEVENTH_PAIRS. Consequently at most one private
position per pool can be selected, with arbitrary fresh padding.

Retain each edge and complete nonpairs to their minimum possible
width, the larger of three and their degree. Require the smaller pools
positive. This gives a subfamily still on 26 items. A surplus queried
position becomes free in this restriction. Thus the restricted seventh
query is still covered by binary choices on the nonempty private
classes and a fresh count. A constant query fails since every
restricted parent here exceeds 65,536 assignments. No assumption
on order or original nonpair widths is required.

## Bounded checks

At the seventh split discard a query if either child exceeds 65,536
or fails at budget 16 in the first six levels of the bounded checker.
The table gives the counts after capacity and after that screen,
before identifying permutations between pools.

| Code | Capacity | Survive screen |
|---|---:|---:|
| 01021314 | 8 | 0 |
| 01021324 | 11 | 0 |
| 01122324 | 16 | 5 |
| 01122334 | 20 | 4 |
| 01122345 | 16 | 3 |
| 01123435 | 17 | 5 |
| 01232425 | 11 | 0 |
| 01232434 | 19 | 0 |
| 01232435 | 12 | 0 |
| 010234 | 16 | 2 |
| 010213 | 25 | 9 |
| 012345 | 23 | 9 |

For the final two rows, identical incidence patterns up to a
permutation of the five nonpairs reduce nine choices to eight and
five respectively. The test compares the multisets of position
memberships including the proposed query under each permutation.
This check distinguishes equal counts from actual isomorphisms.

For every remaining representative the [tests](test_one_pair_edges.py)
specify a failing seventh answer. On that child allow unrestricted
eighth queries. Apply capacity and six levels again, then use the
listed extra child checks at budget 15 and depth seven. The matching
012345 needs one further step in this proof. Using the compressed
labels of the checker after each answer, take seventh hit 320 and
eighth hit 49168. Only ninth mask 212992 remains after the screen.
Its miss and hit have 14,194 and 15,934 assignments. The hit fails
at budget 14 in seven further levels. The count alone would allow it.

## Updated census

The exclusions here and in [THREE_PAIRS](THREE_PAIRS.md) give the following upper bounds.

| Pairs | Disjoint start | Overlapping start | Union |
|---|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1 | 7 | 5 | 7 |
| 2 | 24 | 17 | 24 |
| Total | 33 | 23 | 33 |

The two columns overlap. A graph can represent many histories or
none. The count does not measure the fraction of a proof completed.
The larger two-pair group and both no-pair shapes remain unresolved.

Run python -m unittest -v test_one_pair_edges. The tests use the earlier
[recursive checker](test_forest_prefix.py) and assume its contraction
lemma and the preceding census.
