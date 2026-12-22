# A common fifth miss for five two-pair graphs

**Unreviewed computer-assisted research draft.** Continue [PAIR_REUSE](PAIR_REUSE.md)
with its graph, contraction and earlier-row hypotheses. Use the disjoint
starting core. This reduces a common subproblem. It does not remove any
of the 28 graphs from that note by itself.

## Why these five graphs lead to one family

For 0102, 010213, 02, 0212 and 0213, try each vertex as the sixth pool.
Deleting it must leave an admissible marked prefix from SIX_CENSUS.
All surviving prefixes have exactly one pair and just one edge, incident
with the pair. The pair must be fifth since an earlier pair would have
two neighbors. Thus the first four pools were disjoint. The fifth miss
shortens one pool and leaves the other three intact.

Retain two positions of the shortened pool and three in each other pool.
The isolated pair costs one test to contract, leaving seven defectives
among 23 items, with three disjoint positive triples and budget 17.
This restriction is valid even when an original pool was larger. The
opening below is in the contracted problem. It need not literally be
the next test in the original strategy.

## Two remaining openings

Write F for an unused position and A for one position in a triple.
For this restricted problem on 67,509 assignments only these first
queries survive up to permutation:

| Query | Miss count | Hit count |
|---|---:|---:|
| Three F | 29142 | 38367 |
| A and one F | 29843 | 37666 |

A failing hit excludes supersets, and a failing miss excludes subsets.
The following reductions cover the other queries.

1. A hit on two items of the same triple fails budget 16 in four
   query levels. A hit on one item from each of two triples leaves
   two triples joined by a positive pair, alongside a disjoint
   positive triple. This is the 44,933-assignment family already
   excluded by the hit on mask 448 in [THREE_PAIRS](THREE_PAIRS.md).
   The tests compare whole incidence patterns.
2. A singleton A fails on its miss in six levels. A miss on two F
   leaves the same three triples on 21 items. Section 3 excludes it.
3. Four F fail on a hit. At budget 16 the next-query screen leaves
   only a private position with one F, or three F. The former misses
   fail in seven levels and the latter miss in eight. A with three F
   also fails on a hit, with no surviving next query after screening.
4. A with two F fails on a hit as detailed below.

## Three disjoint triples on 21 items require at least 17 tests

For a proposed height of 16 the following is a complete boundary
table. In the first row with two contacts from one triple use two
distinct positions. B denotes a position in another triple. The last
column is sufficient depth at budget 15.

| Query | Failing side | Depth |
|---|---|---:|
| Two F | Miss | 6 |
| A | Miss | 4 |
| Two in one triple | Hit | 2 |
| A and B | Hit | 6 |
| Three F | Hit | 6 |
| A and one F | Hit | 8 |

## The hit on A and two F

Use masks 7,56,448 for the triples and 1537 for this query.
For each current problem retain only splits passing capacity and
the [bounded checker](test_forest_prefix.py) on both children through
six levels. The 45,199-assignment hit leaves ten masks. Five suffice
by comparing the actual families on the chosen answer. The tests
use the compressed labels of the checker after each answer.

| Next mask | Also covers | Answer | Further queries left at depth seven |
|---|---|---|---|
| 10 | 66, 520, 576 | Hit | None |
| 514 | | Miss | 3584 |
| 2050 | 2560 | Miss | None |
| 2056 | 2112 | Miss | 8 |
| 14336 | | Miss | 2050, 2056, 2112, 2560 |

The rows with no queries left are checked directly through depth eight
at budget 15. For every further query listed, the hit fails at budget
14 through eight levels. This is a finite local exclusion only.

Run python -m unittest -v test_three_disjoint test_three_pairs. The
[new tests](test_three_disjoint.py) include redundant small checks and
independent inclusion-exclusion counts. Neither of the two remaining
openings has a certified strategy here.
