# The overlapping core fails on the sixth miss

**Follow-up.** [U_FIVE](U_FIVE.md) forces five disjoint triples
in U and solves their continuation. [U_FOUR](U_FOUR.md) reduces
the core to the hit of a single forced pair after a fifth miss.

**Unreviewed computer-assisted research draft.** Under the earlier
prefix reductions, the overlapping core V of [TRANSFER section 6](TRANSFER.md)
on (8,26) requires at least **22 further tests**. This leaves
the disjoint core U in that reduction. In any height-21 solution
for U the first five positive pools, including the two given
triples, must be pairwise disjoint on the all-hit path.

The obstruction comes one step before the previously studied
six-hit family. In fact that family's 17-test budget is attainable
by [explicit trees](PAIR_TREE.md). No seventh-query exclusion
on the six-hit branch is needed here.

## A five-pool lemma

On 23 positions with eight defectives require five positive
triples. Two meet in one item and the other three are disjoint
from everything else. This problem needs at least **18** tests.

Use 26-bit physical labels with 114688 cleared. The positive
masks are 7,28,224,1792,14336. Of 84,492 assignments a split
at height 17 must leave between 18,956 and 65,536 misses.
The [explicit checker](test_sixth_miss.cpp) enumerates every
capacity-compatible informative query up to identical membership
columns. Apply the [EDGE_HIT](EDGE_HIT.md) test through eight
further query levels on each child, including the isolated-pair
reduction. Five masks survive. Each uses one fresh item and one
private item of a triple. Exchange 7 and 28 and permute the
three isolates independently.

| Query | Equivalent masks | Assignments on hit |
|---:|---|---:|
| 131073 | 131080 | 44,388 |
| 131104 | 131328, 133120 | 47,629 |

Both hits fail at height 16. For each hit use the same eight
child levels to obtain the following exhaustive list. Check the
specified answer at height 15 through nine levels.

| Earlier hit | Next query | Equivalent masks | Answer | Assignments |
|---:|---:|---|---|---:|
| 131073 | 34 | 258, 2050 | Hit | 25,413 |
| 131073 | 393216 | | Hit | 25,380 |
| 131073 | 1835008 | | Miss | 20,952 |
| 131104 | 393216 | | Miss | 21,115 |

The first hit creates the path 28,7,131073. Query 34 joins
the private middle position to an isolate. Query 393216 tests
the fresh member of the new pair with one more fresh item.
Query 1835008 uses three fresh items. On the second hit the
new pair instead meets an isolate. The same mask 393216 now
fails on the opposite answer. This proves the lemma by working
back from the four rejections.

## Application to both cores

Suppose a height-21 continuation exists after the two given
positives. Count them as tests one and two. Invoke [AC_CLOSE](AC_CLOSE.md)
for minimum width three through six hits, [FRESH_FOUR](FRESH_FOUR.md)
for at most one intersection, [SIX_WIDTHS](SIX_WIDTHS.md) for
sizes and [ISOLATED_FOUR](ISOLATED_FOUR.md) to exclude an
isolated four-set with one intersection. These are inherited
hypotheses, including their earlier-row dependencies.

If an intersection already exists through five hits, the sixth
query must therefore be a fresh triple. It cannot introduce
another intersection, and an isolated larger pool is excluded.
Its miss leaves exactly 23 items and 17 tests. Restrict each
of the five positive pools to a triple, retaining the shared
item in both incident pools. This selects a subfamily of
possible inputs, leaving all 23 items available. The lemma
contradicts the budget. This reasoning also covers an enlarged
endpoint at test five.

Core V already starts with an intersection. Core U must stay
disjoint through five hits, although an intersection at test
six has not been ruled out. This only treats one of the two
lower bounds required for the M(9,27) argument.

## What remains in U

For a fresh sixth triple, take its miss. The first five pools
are now disjoint on 23 items. The size restrictions above leave
four triples and one pool of width j. The same checker gives the
following additional results at height 17.

| j | Assignments | Result |
|---:|---:|---|
| 3 | 74,358 | Two possible next types after eight child levels |
| 4 | 88,803 | Rejected in nine levels from the state |
| 5 | 99,495 | Rejected in seven levels from the state |

For j=3 the next test can only be a fresh triple or one old
item with one fresh item. The checker uses pools
7,56,448,3584,28672 and clears 917504. The two representatives
are 1146880 and 32769, the latter with five choices of old pool.

A five-set in the first five would force a fresh sixth triple
by SIX_WIDTHS and is therefore excluded. A four-set among the
first five must be met by the sixth triple. Indeed a fresh
triple fails on its miss, a second large pool is excluded,
and meeting a different triple leaves an isolated four-set
with an intersection. The permitted contact uses one four-set
item and two fresh ones. Its miss reproduces the j=3 row.

Thus either the first five are disjoint triples or they are
four disjoint triples and a disjoint four-set with this forced
sixth contact. The five-triple case does not force test six
to be a fresh triple. These are restrictions on U, not its
exclusion.

## Verification

~~~sh
clang++ -O3 -std=c++17 -mpopcnt test_sixth_miss.cpp -o verify_sixth
./verify_sixth
node test_sixth_miss.js
~~~

The C++ check requires assertions. The [second check](test_sixth_miss.js)
uses the inclusion-exclusion implementation of [PAIR_SEVENTH](test_pair_seventh.js).
It compresses away the three cleared labels, so the first free
bit is 16384. It independently checks the first eight-level child screen
on the five-pool overlap, all five hit counts, the selected
next-answer counts and the disjoint row counts. The deeper
rejections are checked by C++ only.
The implementations share the mathematical capacity and
isolated-pair rules. Neither replays the entire prefix literature.
