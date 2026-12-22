# Twelve seventh queries and a restriction on the eighth

**Unreviewed research draft.** Assume [ISOLATED_FOUR](ISOLATED_FOUR.md) and its earlier hypotheses. Consider the (8,26) six-hit family with intersecting triples A,B and four isolated triples C,D,E,F. This is forced in the overlapping core when the first six pools have size at least three. Its remaining budget is 17. All results here are necessary conditions only.

## Seventh query

[SEVENTH section 2](SEVENTH.md) leaves one private representative at most from each triple, with no common item. Take the first 0 to 2 of AB and the first 0 to 4 of CDEF. Append a digit for the number of fresh positions, from 0 to 9. This gives 149 nonempty types. Of 86,805 assignments at least 21,269 and at most 65,536 must miss, leaving 28 types.

The following 12 remain after the exclusions below. The miss counts determine both child sizes by subtraction.

| Query | Miss | Query | Miss |
|---|---:|---|---:|
| 3 | 49221 | A1 | 50247 |
| 4 | 39555 | A2 | 40905 |
| 5 | 31185 | A3 | 32778 |
| C1 | 44010 | AC0 | 36747 |
| C2 | 36180 | AB0 | 44793 |
| CD0 | 32055 | AB1 | 36342 |

Direct exclusions at budget 16, grouped by sufficient depth in [the checker](test_forest_prefix.py), are as follows.

| Depth | Failing miss | Failing hit |
|---|---|---|
| 1 | | CD2 |
| 2 | | ACD0, AB3, ABC1 |
| 3 | A0 | |
| 4 | 2 | 6, C4 |
| 5 | C0 | A4, AC2 |
| 6 | | AB2, ABC0 |

Three more hits fail by forgetting the order of positive answers. The following are isomorphisms of the entire seven-pool family at budget 16.

* C3 joins a triple to a four-set alongside a separate edge. Swap which of the joined pools was queried last to obtain C2 in [ISOLATED_FOUR](ISOLATED_FOUR.md).
* CD1 gives a three-vertex path plus an edge and two isolates. Delete a path end to see the matching case followed by a private endpoint and two fresh items in [SEVENTH](SEVENTH.md).
* AC1 gives a four-vertex path and three isolates. Delete a path end to see the endpoint extension in [FRESH_FOUR](FRESH_FOUR.md).

## Eighth query after a seventh hit of size at least three

This covers 3, 4, 5, C2, A2, A3 and AB1. No eighth query can contain a shared position. In addition it can take at most one private item per pool, **except possibly two private items from A or B after 3 or 4**.

Indeed an eighth hit has budget 15. If a shared item was queried, restrict it to be defective. Exactly five other pools remain on (7,25). Restrict them to triples retaining their intersections. If disjoint, apply the five-triple exclusion of SEVENTH section 2. With one edge the count is 33,966. Extra overlaps only increase this lower bound by the separation argument in [PLATEAU](PLATEAU.md).

If two private members of a pool were queried, require their pair positive. This implies both that pool and the new hit, making the pair isolated. Its contraction costs one and leaves six pools on (7,25) with budget 14. If they still intersect, shrink to triples preserving all intersections. With one edge 14,040 assignments remain and the depth-seven check excludes 14 tests. With two disjoint edges, a two-edge path or a triangle the counts are respectively 19,407, 17,361 and 19,170, all above 16,384.

Thus the removed pool must cover every edge. For C2 and AB1 there is no such pool. For A2 and A3 the only cover is the middle triple, with just one private item. For fresh queries only A or B can cover the edge. After 5 this leaves five triples and a five-set disjoint, with 14,580 assignments, excluded at depth four. After 3 or 4 this particular projection remains inconclusive.

[Tests](test_triple_menu.py) compare all splits by two counting methods, check the direct obstructions, match full incidence signatures under pool permutations, and check the eighth-query projections. Run python -m unittest -v test_triple_menu. Transferred lower bounds rely on the cited tests. The eighth-query argument does not cover a seventh pair or a negative seventh answer.
