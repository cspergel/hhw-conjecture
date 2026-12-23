# Closing the common 23-item obstruction

**Unreviewed computer-assisted research draft.** Assume the isolated-pair
identity and the earlier local reductions of [THREE_DISJOINT](THREE_DISJOINT.md)
and [FORCED_THREE](FORCED_THREE.md). With seven defectives on 23 items,
the following costs are necessary:

* Four disjoint positive triples require at least 17 tests.
* Three disjoint positive triples require at least 18 tests.

The second follows from the first. A height-17 strategy for three would
have to open with three fresh items by FORCED_THREE. The hit gives
four disjoint positive triples with budget 16.

## Two possible continuations of the four-triple family

Use masks 7,56,448,3584. FORCED_THREE leaves just two queries.
We follow a hit on each. F means a fresh item. In each child of height
15, permit all next queries. Screen splits by capacity and by applying
the [bounded checker](test_forest_prefix.py) to both children through
depth six. Only one answer needs to fail.

### Four F hit

Mask 61440 leaves 23,922 assignments. There are ten surviving queries
after the screen. Permuting the four triples reduces them to four.

| Mask | Other masks | Side used | Exclusion |
|---|---|---|---|
| 4097 | 4104,4160,4608 | Hit | Next-query screen through depth 7 |
| 196609 | 196616,196672,197120 | Hit | Same |
| 200704 | | Miss | Direct depth 7 |
| 983040 | | Miss | Direct depth 7 |

A next-query screen at depth seven here means enumerating every
capacity-compatible split at budget 14, then excluding at least one
answer through seven further levels at budget 13.

### One old position and two F hit

Mask 12289 leaves 24,084 assignments. The screen leaves 16 queries.
The table uses full incidence comparisons on the selected child, so
the indicated masks need not represent the same original query.

| Mask | Other masks | Side used | Exclusion |
|---|---|---|---|
| 10 | 66,514,4104,4160,4608 | Hit | Direct depth 7 |
| 16392 | 16448,16896 | Miss | Direct depth 7 |
| 49160 | 49216,49664 | Hit | Direct depth 7 |
| 245760 | | Hit | Same 13,824 assignments up to relabeling as 196609 above |
| 4098 | | Miss | Continuation below |
| 49154 | 53248 | Hit | Continuation below |

The common family arises by adding a separate four-set and a triple
touching one old triple, in either order. The tests check the entire
incidence structure. Equal assignment counts alone would not suffice.

* The 4098 miss has 11,988 assignments. At budget 14 the depth-six
  screen leaves only 28672. Its hit fails at budget 13 through depth eight.
* The 49154 hit has 13,284 assignments. The depth-seven screen leaves
  196616, 196672 and 197120. Permute the three isolated triples. The
  representative hit has 7,338 assignments and fails at budget 13
  through depth eight.

## Consequences for the original cores

By the order check in THREE_DISJOINT this excludes codes 0102, 010213,
02, 0212 and 0213 with **two** marked pairs. Each would need the
three-disjoint-triple family to fit 17 after contracting an isolated
pair on the fifth miss.

Also exclude code 01 with **one** marked pair. The pair cannot occur
through four, since it has only one neighbor. If fifth, use the same
fifth miss. If sixth, the five older pools are disjoint. Its miss
leaves a shortened pool and four other pools on (8,24). Retain a
pair and four triples. Contracting the pair leaves (7,23) with four
disjoint triples and only 16 tests. All restrictions keep surplus
positions available, so larger widths are covered as well.

All six codes were confined to the disjoint start in [PAIR_REUSE](PAIR_REUSE.md)
and [ONE_PAIR_EDGES](ONE_PAIR_EDGES.md). Under their assumptions the
resulting upper bounds are

| Pairs | Disjoint start | Overlapping start | Union |
|---|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1 | 6 | 5 | 6 |
| 2 | 14 | 12 | 14 |
| Total | 22 | 18 | 22 |

These are counts of marked graphs, not complete strategies.
[Research tests](test_joined_hits.py) check the local exclusions.
Run python -m unittest -v test_joined_hits test_forced_three test_three_disjoint.
This result remains conditional on the earlier reductions and does not
settle M(9,27).
