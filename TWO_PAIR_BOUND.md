# Two disjoint pairs cannot both have every position shared

**Unreviewed computer-assisted research draft.** Assume the reductions
of [SIX_CENSUS](SIX_CENSUS.md) and [SIXTH_PATH](SIXTH_PATH.md), including
the earlier-row and isolated-pair hypotheses. Count six positive pools
including the two given triples of either (8,26) core. The remaining
budget is 17. Suppose exactly two of the six pools are pairs.

**Result.** If the two pairs are disjoint, at least one contains a
private position. If both pairs have degree two, they must intersect,
and only codes 010213 and 01021324 remain. Thus in this latter case
both pairs occur in tests five and six. Indeed a pair through four
already had two neighbors at birth, leaving no item for a later pair
without a triple occurrence. The direct intersection also means the
fifth pair met exactly one earlier pool. By the marked-edge argument
in [PAIR_SIX](PAIR_SIX.md) that neighbor had no earlier incident edge.

## What is being counted

The check eliminates 14 of the 38 marked graphs with two pairs. It
applies to all exact widths and orders represented by each eliminated
graph. Together with the unchanged rows of SIX_CENSUS this yields
the following **upper bounds**, with overlap between the columns.

| Number of pairs | Disjoint start | Overlapping start | Union |
|---|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1 | 19 | 16 | 19 |
| 2 | 24 | 17 | 24 |
| 3 | 11 | 4 | 11 |
| Total | 56 | 38 | 56 |

## Why one check handles every realization

Keep each shared position. In each nonpair retain enough private
positions to reach the larger of three and its degree. Require each
shortened pool positive. This is a subfamily of the six-hit state,
still on 26 items. It does not constrain the preceding miss strategies.
All discarded positions remain available as free items in this
restriction. No shared item changes status. Hence the original seventh
query still avoids every shared position by SIXTH_PATH.

The minimal family sizes in this check all exceed 65,536. A seventh
query constant on the restriction therefore fails immediately. For
every nonconstant query take a count of private positions from **each**
pool and a count of free positions. All choices at fixed counts are
equivalent by independent permutations. This includes multiple contacts
with one pool and arbitrary padding. If one child of this restricted
split fails at budget 16, the full strategy also fails. We make no
assumption about which test was sixth.

## Local certificates

For reproducibility, select the graphs in the old two-pair list with
**minimal** assignment count above 105,800. This cutoff describes
the checked set. It is not an information bound. Column two counts
seventh splits with at most 65,536 assignments on each side. Column
three counts those surviving child checks at depths 2, 4 and 6.

| Code | Capacity | Left for continuation check |
|---|---:|---:|
| 0203121435 | 8 | 0 |
| 020314243545 | 8 | 0 |
| 020314242545 | 6 | 0 |
| 0203121425 | 7 | 0 |
| 0203141523 | 11 | 0 |
| 02031415 | 11 | 1 |
| 0203142545 | 16 | 1 |
| 01021345 | 11 | 1 |
| 0203142435 | 17 | 2 |
| 0203142425 | 13 | 3 |
| 0203123445 | 19 | 5 |
| 0203142445 | 13 | 1 |
| 0203121423 | 11 | 1 |
| 02031214 | 17 | 4 |
| Total | 168 | 19 |

For each of the 19 survivors, choose the answer indicated in the
cases table of [the tests](test_two_pair_bound.py). Enumerate eighth
queries on that child, now allowing shared items. Apply capacity
and bounded child checks through depth six. Fourteen chosen children
have no candidate. The other five leave nine eighth queries altogether.
For each, the answer in the extra table fails at budget 15 in seven
further query levels of [the checker](test_forest_prefix.py).

For example 02031415 consists of two separate components, each a
pair meeting two triples. Only a fresh triple survives the first
check. Its 58,087-assignment hit has no next query under the second
check. Adding edge 23 gives 0203141523 with exactly the same initial
113,263 assignments by count, but no seventh split survives the first
check. Equal counts alone do not justify identifying these states.

## Remaining two-pair graphs

Use the codes of SIX_CENSUS, with vertices 0 and 1 marked.

* Both starts: 01021324, 010234, 01023435, 02031234, 0203123435,
  02031245, 02031423, 0203142325, 02031424, 02031425, 02031445,
  021234, 02123435, 021324, 02132425, 02132445, 021345.
* Disjoint start only: 0102, 010213, 02, 020312, 020314, 0212, 0213.

The surviving graphs may admit no strategy. This result does not
decide M(9,27). Run python -m unittest -v test_two_pair_bound.
