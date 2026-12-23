# Eighth-query tests for the two-pair history

**Unreviewed computer-assisted research draft.** Continue [PAIR_SEVENTH](PAIR_SEVENTH.md)
under all its earlier hypotheses. Work on the same six-hit state in
either (8,26) core. Test seven has to be one of 12320, 12352 or 12544.
In each case follow its hit. The respective counts are 56,119, 56,989
and 53,908. There are 16 tests left.

**Result.** All three seventh queries fail. Thus no pair occurs
through the first six hits in the overlapping core, and at most one
occurs in the disjoint core. This does not establish M(9,27).

## Method

Enumerate the eighth splits by membership classes, retaining only
splits with both child counts at most 32,768. Exclude either child
by six levels of the bounded checker at budget 15. This uses no
assumption about whether a query touches shared or previously
tested positions. An independent count enumerates
defective subsets of the 14 occupied items and adds the binomial
multiplicity on untested items. Summing over submasks of each query
complement gives 26, 25 and 26 capacity-compatible representatives
respectively. After depth-zero reductions there are 25 each. The
tests compare the generated masks and counts at these steps.

The table lists every surviving eighth mask and
the side to take. H means hit, M means miss. An ordinary entry
fails through seven levels at budget 15. An asterisk means that
every ninth query was tested, checking its children through seven
levels at budget 14.

| Seventh hit | Eighth masks and selected answers |
|---|---|
| 12320 | 272 M, 16400 M, 4160 H\*, 49216 M+, 768 H, 4352 M, 49408 M\* |
| 12352 | 16392 M, 272 M, 16400 M, 4128 M, 49184 M\*, 49280 M\*, 49408 M |
| 12544 | 16400 M\*, 96 H\*, 4128 H\*, 49184 M+, 4160 H, 49216 M (path case), 16640 H, 53248 H, 245760 H (four fresh) |

For example, take 12352 then 49184. The hit has 29,766 assignments,
and masks 200704 and 212992 survive a depth-seven screen of its next
split. The miss has 27,223 assignments and no split survives that
screen. Similarly, after 12352 then 49280, the hit has 29,095
assignments and survives that screen, but the miss has 27,894 and
fails. The side with fewer assignments can supply the contradiction.
No feasibility conclusion follows from a surviving screen.

## The same ninth query in two different families

The two entries marked M+ need another step. The misses leave
23 items with budget 15. In each case the depth-seven child
screen leaves only 57344, three fresh items. A miss there keeps
the same masks on 20 items with budget 14.

| Seventh then eighth | Remaining masks | On 23 items | On 20 items |
|---|---|---:|---:|
| 12320, 49216 | 3,20,66,41,140,1792,6176 | 26353 | 12652 |
| 12544, 49184 | 3,9,20,98,140,1792,6272 | 25683 | 12615 |

In both cases the depth-seven child screen now leaves no choices.
The tests check these two states separately.

## Two last branches after 12544

**Four fresh.** On the hit of 245760 there are 29,758 assignments.
The depth-six child screen at height 15 leaves only 4128 and 790528.
Their misses fail at height 14 through seven levels.

**Path case.** The miss on 49216 leaves 25,318 assignments on 23
items, with masks (3,20,66,41,140,1792,6272). The depth-seven child
screen at height 15 leaves four ninth queries. The table gives the
selected answer, any reduction, and the resulting parameters. No
split survives a depth-seven child screen for any resulting row.

| Ninth query | Answer | Reduction | Defectives | Items | Budget | Assignments |
|---|---|---|---:|---:|---:|---:|
| 8200 | H | None | 8 | 23 | 14 | 13827 |
| 8256 | M | Forced bit 2 | 7 | 20 | 14 | 12233 |
| 8448 | M | Isolated pair 768 | 7 | 20 | 13 | 6699 |
| 57344 | M | None | 8 | 20 | 14 | 12421 |

A miss on 8256 leaves (2,20,41,76,896,3136). Fixing the singleton
uses no test. A miss on 8448 leaves (3,20,66,768,41,140,3200).
Mask 768 is disjoint from every other positive requirement. Its
contraction costs one test, keeps one spare and takes the item count
from 21 to 20. The counts in the table are after these operations.

## Consequence

There is no eighth query after any of the proposed seventh hits.
This excludes the two-pair history, not just a particular ordering
of its later tests. Combine with [PAIR_ORDERS](PAIR_ORDERS.md) and
[PAIR_WIDTHS](PAIR_WIDTHS.md).

| Core | Remaining marked graphs through six hits |
|---|---|
| Disjoint | Empty graph, one edge without pairs, or 0102 with one pair |
| Overlapping | One edge without pairs |

The overlapping core now forces **four successive fresh triples**
after the two specified overlapping triples, along the all-hit branch.
This leaves 86,805 assignments and 17 tests. The earlier
[TRIPLE_MENU](TRIPLE_MENU.md) and [NO_FIVE](NO_FIVE.md) concern that
state. The union over the cores has at most three marked graphs,
which may include many strategies or none.

Run node test_pair_seventh.js and node test_pair_eighth.js in the
same directory. The [eighth-query tests](test_pair_eighth.js) import
the [seventh-query checker](test_pair_seventh.js). Lowercase h and m
in the tests denote the starred answers. The calculations share
that checker and the isolated-pair identity. They are not independent
proofs of those inputs.
