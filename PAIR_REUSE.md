# Five further two-pair exclusions

**Unreviewed computer-assisted research draft.** Assume the reductions
and checker of [SIX_CENSUS](SIX_CENSUS.md), [SIXTH_PATH](SIXTH_PATH.md)
and [THREE_PAIRS](THREE_PAIRS.md). Use the same six-hit graph codes.
The disjoint and overlapping (8,26) cores have 17 tests left here.

## Two exclusions from the opposite answer

For 02031445 or 02132425 consider first the possibility that the sixth
query was a pair. In either case a miss leaves the following restriction
with eight defectives among 24 items:

* One positive pair meets two disjoint positive triples at distinct
  positions.
* A separate positive pair meets a third triple at one position.

This is the 100,829-assignment sixth miss of 030415 in THREE_PAIRS,
which fails at budget 17. In the graph 02031445 the restricted masks
from the census generator are (3,132,98,772,25) or (3,516,98,388,25).
In 02132425 they are (6,9,194,772,49). The tests compare full
incidences with the earlier (3,12,194,772,49), permuting pools and
retaining even the empty membership classes. Equal counts would not
have sufficed.

If the sixth query was larger, delete its vertex. Of the possible
five-vertex prefixes in the census, the only such deletion is vertex
5 in 02031445. That leaves a path with the pair in the middle and
a separate pair-triple edge. Section 1 of THREE_PAIRS excludes this
prefix on its fifth miss, using the 74,613-assignment obstruction.
This alternative order is necessary to check before removing 02031445.

## Three direct exclusions

On the remaining three graphs use the [TWO_PAIR_BOUND](TWO_PAIR_BOUND.md)
restriction to minimum widths. Shared items remain shared, and surplus
items become available as fresh padding. Enumerate every count of
private items from each pool, including repeated contacts, and every
fresh count. Shared contacts are already excluded. Each child needs
at most 65,536 assignments. Only keep splits where neither side fails
a bounded check through six levels at budget 16.

| Code | Assignments | Within capacity | Left for next check |
|---|---:|---:|---:|
| 01021324 | 105443 | 17 | 4 |
| 01023435 | 105554 | 21 | 7 |
| 0203142325 | 104806 | 16 | 7 |

For each surviving seventh split the hits dictionary in the
[research tests](test_pair_reuse.py) gives the answer to retain.
Enumerate unrestricted eighth queries on that child, checking capacity
and six levels at budget 15. On every remaining split one side fails
within seven levels at that budget. The checks use the earlier Python
checker. No native search result is required for the exclusions.

## Updated upper bounds

Combine with [ONE_PAIR_EDGES](ONE_PAIR_EDGES.md). These five exclusions
occur in both lists. Count each graph only once in the union.

| Pairs | Disjoint start | Overlapping start | Union |
|---|---:|---:|---:|
| 0 | 2 | 1 | 2 |
| 1 | 7 | 5 | 7 |
| 2 | 19 | 12 | 19 |
| Total | 28 | 18 | 28 |

The two-pair codes left are 0102, 010213, 010234, 02, 020312, 02031234,
0203123435, 02031245, 020314, 02031423, 02031424, 02031425, 0212,
021234, 02123435, 0213, 021324, 02132445 and 021345.
Only 010234 can have intersecting pairs in the overlapping core.
Surviving these checks gives no upper strategy.

Run python -m unittest -v test_pair_reuse. For the reused exclusions
also run python -m unittest -v test_three_pairs.
