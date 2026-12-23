# Testing the order of the six hits

**Unreviewed computer-assisted research draft.** This continues
[JOINED_HITS](JOINED_HITS.md) with its earlier hypotheses. The two
given positive triples count toward the six. Work in either (8,26)
core with budget 17 after test six. Use marked graph codes as in
[SIX_CENSUS](SIX_CENSUS.md). Each two digits give one edge. The first
r vertices, starting at zero, are the pairs.

## Which pool could have come last?

Delete each possible last vertex. The remaining marked graph must
be an allowed five-vertex prefix of at least one core. Apply two
more necessary conditions to each such prefix.

* If it has one pair, that pair already has two neighbors. This follows
  through four hits from FOREST_PREFIX and at five from
  [FIFTH_NEIGHBOR](FIFTH_NEIGHBOR.md).
* If it has two pairs, exclude the three-vertex path with a central
  pair plus a separate edge with one pair endpoint. The pair on the
  separate edge must be fifth. Its miss and an isolated-pair contraction
  give the 74,613-assignment obstruction in [THREE_PAIRS](THREE_PAIRS.md).

This eliminates seven two-pair graphs outright. They are 010234,
02031423, 021234, 02123435, 021324, 02132445 and 021345.

Among the other seven two-pair graphs only vertex 1 can come last,
except in 02031424 where vertex 5 is also possible. Among the six
one-pair graphs only vertex 0 can come last, except in 0102 where
vertices 3,4,5 are also possible. This is a necessary order test.

## When the last vertex is a pair

Use its miss. Keep all edge positions and shrink nonpairs to triples
before deleting the two tested items. All nonpair degrees in these
rows are at most three. The restricted assignments are therefore
valid even if some pools had larger widths. Unused items remain in
the universe.

In four cases contract an isolated positive pair on the miss.
That leaves seven defectives in 23 items at budget 16.

| Code | Remaining masks up to permutation | Earlier obstruction |
|---|---|---|
| 0123 | 7,56,448,1537 | THREE_DISJOINT hit on 1537 |
| 012324 | 7,56,448,521 | Require 9 positive inside 521, then use THREE_PAIRS hit on 448 |
| 020314 | 13,3,50,448 | THREE_PAIRS hit on 448 |
| 02031425 | 13,3,50,196 | THREE_PAIRS hit on 196 |

For the second row, 9 joins the first two triples and leaves the
third disjoint. The tests compare incidence patterns including the
unoccupied positions, with the universe size fixed.

For six further pair origins use both children of every capacity-
compatible split, checking through six levels at budget 16. Below
are all surviving query masks and an answer on which repeating the
same screen at the next split leaves no choices at all. The second
screen checks children at budget 15. H means hit and M means miss.

| Code | Assignments on sixth miss | Surviving masks and answers |
|---|---:|---|
| 011234 | 103475 | None |
| 0203123435 | 106394 | None |
| 011223 | 97183 | 4112 H |
| 02031234 | 99023 | 1056 H, 1152 H |
| 02031245 | 102026 | 1088 H, 1280 H |
| 02031424 | 93458 | 1040 M, 1152 H, 7168 H |

The last row eliminates only the pair origin. For the other order,
vertex 5 is an isolated nonpair. The pair at 1 must then come fifth,
since it has only one neighbor. This does not violate FIFTH_NEIGHBOR
because it is the second pair.

## The one-pair code 0112

After the pair miss the restricted masks are (3,112,896,7168,13)
on 24 items. There are 90,351 assignments. The depth-six screen
leaves eight choices.

* 8194 M forces a defective and leaves three disjoint triples on
  (7,21) at budget 16, excluded by [THREE_DISJOINT](THREE_DISJOINT.md).
* 20 H leaves no choice on the next screen. The same holds for
  132 and 1028 by permuting isolated triples.
* 8208 M leaves 16,4160,4608. Their H,M,M children fail through
  depths 8,7,7 respectively at budget 15. The same argument covers
  8320 and 9216 in place of 8208.
* 57344 H leaves only 196612, whose hit fails through depth seven
  at budget 15.

All masks use the current compressed labels. See the
[order tests](test_pair_orders.py) and [last pair tests](test_last_pair.py).
Run python -m unittest -v test_pair_orders test_last_pair.

## The two-pair code 020312

The sixth miss gives (3,5,224,1792,26) with 89,650 assignments.
Only five queries survive the depth-six screen.

* 2052 M forces the first position defective. Again this leaves
  three disjoint triples on (7,21) at budget 16.
* 2056 M and 14336 H leave no choices on the next screen.
* 2080 M leaves (3,5,96,26,896) on 22 items with 39,594 assignments.
  The next screen leaves only 32. Its hit fails at budget 15 through
  depth seven. Exchanging the two isolated triples covers 2304 M.

The [independent replay](test_order_replay.js) checks this row and the
six-row table directly from their listed or encoded miss states.
Run node test_order_replay.js. It uses inclusion-exclusion, generates
one query per vector of counts in the current incidence classes, and
applies the same isolated-pair identity. It does not regenerate the
earlier census or prove that identity.

## Upper bound after these tests

| Pairs | Disjoint start | Overlapping start |
|---|---|---|
| 0 | Empty graph or one edge | One edge |
| 1 | 0102 | None |
| 2 | 02031424 | 02031424 |

Thus at most four marked graphs remain in the union and at most two
in the overlapping core. In particular a lone pair is impossible
through six hits of the overlapping core. If two pairs occur in either
core, the first arrives through test four, the second fifth, and test
six is fresh of size three or four. Indeed, removing vertex 5 leaves
masks (3,20,41,194,268) at minimum widths, with 177,727 assignments.
A fresh five-set hit already has 135,411 assignments against 131,072
leaves. Larger pools only enlarge this hit family.

These are necessary conditions on six hits, not a count of complete
strategies or a proof of M(9,27).
