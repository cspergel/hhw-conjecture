# No pair through six hits in either core

**Unreviewed computer-assisted research draft.** Conditional on the
earlier reductions, including the isolated positive pair identity
used in [FOREST_PREFIX](FOREST_PREFIX.md), this eliminates the
one-pair graph 0102. Both (8,26) cores now require pool sizes at
least three through six hits, counting the two given positives.
By [SIX_WIDTHS](SIX_WIDTHS.md) the two remaining intersection graphs have zero or one edge.
This does not prove M(9,27) or address the asymptotic argument.

## Why the same exclusion works twice

[PAIR_EIGHTH](PAIR_EIGHTH.md) and [CD_BRANCH](CD_BRANCH.md)
leave only one way for a pair to occur through six hits. It is in
the disjoint core, with masks (3,13,50,448,3584,28672). The seventh
query is forced to be 98308. Its hit coincides up to permutation
with AC0 in [TRIPLE_MENU](TRIPLE_MENU.md), as checked in
[ONE_SEVENTH](ONE_SEVENTH.md). Apply [AC_TRIPLE_ONLY](AC_TRIPLE_ONLY.md).
The eighth query must be 393280. Its hit gives

    3,13,50,448,3584,28672,98308,393280

on (8,26) with 15 tests left. There is a path 50,3,13,98308,
a separate intersecting pair of triples 448,393280, and two
isolated triples. Exchange the two triples of the separate edge
or the two isolates. Below we exclude this state. Thus AC0 also
fails when the six pools are triples with one edge.

## Independent count and a depth-zero exception

Enumerate the 10,848 subsets of at most eight occupied items that
hit every pool and can be filled to eight with seven unused items.
Weight each subset by the binomial number of fillings. The sum is
28,236. A miss must leave between 11,852 and 16,384 assignments.
[Independent test](test_ac_count.js) enumerates every query by
counts in eleven occupied membership classes and one fresh class,
using subset sums to evaluate misses. **59** qualify by raw capacity.

The depth-zero checker retains **58**. The difference is 98304.
It misses 12,129 assignments. A hit supersedes 98308 and creates
an isolated pair. There are 7,608 assignments per orientation with
exactly one of the two defective, plus 891 with both defective.
Contracting the pair leaves 8,499 possibilities at height 13,
exceeding 8,192. This explains the difference without any recursion.

## All ninth queries

Screen both children at budget 14 through six levels, allowing all
repeated contacts. The 30 survivors break down as follows. H means
hit and M means miss. Labels are compressed after every answer.
For each mask only one side needs to fail.

* Eight direct exclusions at depth seven. Use H for 1 and M for
  520,4104,32784,48,384,393216,1605632.
* Two transpositions. For 528 or 4112 take H. Exchange the two
  isolated triples as needed. Up to relabeling this is the hit on
  80 followed by the hit on 393728 in [AC_TRIPLE_ONLY](AC_TRIPLE_ONLY.md).
  Both histories have height 14. The test compares all membership
  columns under a permutation of pools. This reuse is one-way.
* Eight misses with no next split surviving seven child levels.
  These are 524312,557064,524424,655368,3670024,32896,163840,655488.
* Twelve hits in six classes below. The second column counts the
  tenth masks for the first representative after the indicated
  screening depth on the children. Check the selected tenth answer
  at height 13 through eight levels. Use M except where H is indicated.

| Ninth hit masks | Tenth masks | Depth | Use H on |
|---|---:|---:|---|
| 640,4224,131584,135168 | 6 | 6 | none |
| 3670144,3801088 | 6 | 6 | none |
| 524432,655376 | 10 | 6 | none |
| 3670032 | 25 | 6 | 524424,655368,524448,655392 |
| 16252928 | 24 | 4 | 17,16777217,32792,524424 |
| 1573376,1576960 | 22 | 6 | 131208,525320,4112,4224,5120,135168,528384 |

The last row creates two separate edges of triples in addition to
the path. Swapping the edges and reversing either edge reduces
the 22 masks to nine checks. Full child incidences are checked
before each reuse.

Run [test_ac_close.js](test_ac_close.js) with Node beside
[test_pair_seventh.js](test_pair_seventh.js). The default runs
everything. For separate replays use arguments base, joint, fresh
and twins, one per run. The last three cover the last three rows.
Depth zero in the direct list denotes the transposition to
[test_ac_pair.js](test_ac_pair.js), which depends on
[test_ac_triangle.js](test_ac_triangle.js). These earlier tests
must be run separately.

The remaining graph count ignores pool sizes and order. In
particular it does not count strategies. The overlapping core
still has the one-edge family, and the disjoint core can still
reach either graph.
