# One miss common to two eighth queries

**Unreviewed computer-assisted research draft.** Continue [AC_FOUR](AC_FOUR.md)
in either history reaching the AC0 hit. The two eighth queries
131096 and 163848 have isomorphic misses. In either miss, test nine
has at most two types. One forces another specific query on its hit.

## Common state

Start with (3,13,50,448,3584,28672,98308). Both queries use the
private bit of 13, a private bit of 50 or 98308 and one
fresh bit. On a miss the three pairs and one triple form a path
with the triple at an end. Three more triples are isolated. There
are 22,059 assignments on (8,23) at budget 15. For example use
P = (3,5,10,112,896,7168,24580).

In these tables H means hit and M means miss. Query masks refer
to the compressed labels at the time of the query. A screen of
depth d at height h tests capacity, then checks each child at height
h-1 through d levels. One failing child is enough.

## Seventeen ninth queries before symmetry

At P the depth-seven screen gives the following exhaustive table.
Permute the three isolates.

| Mask | Other masks | Answer followed | Reason or remaining question |
|---|---|---|---|
| 144 | 1040,1152 | H | Tenth-query check |
| 8200 | | H | Tenth-query check |
| 8208 | 8320,9216 | H | Only 98336 remains at test ten |
| 32776 | | M | Fix forced bit 2 |
| 32784 | 32896,33792 | M | Contract pair 48 |
| 98320 | 98432,99328 | H | Tenth-query check |
| 106496 | | M | Four consecutive pairs |
| 229376 | | M | Same P on 20 items |
| 491520 | | H | Tenth-query check |

After 32776 M, fixing the singleton leaves the 10,800-assignment
state of [AC_END](AC_END.md) at budget 14. After 32784 M, contracting
48 leaves the 5,967-assignment state in [AC_MISSES](AC_MISSES.md)
at budget 13. The 229376 miss leaves 11,502 assignments at budget
14 as in AC_MISSES. These transfers use isomorphism of the full
families with the same universe size.

## Tenth-query checks

After each ninth hit below, screen the next queries at height 14
through depth six. The table lists representatives and sufficient
answers. All indicated children fail at height 13 through seven
levels except the first row, where no eleventh split survives
a depth-seven screen. The [research tests](test_ac_chain.js) give
the omitted equivalents and compare incidences.

| Ninth hit | Tenth masks and failing answers |
|---|---|
| 144 | 8224 M |
| 8200 | 98320 H, 491520 M |
| 98320 | 8200 H, 8224 M, 32800 M, 393248 M, 40960 M, 401408 M, 425984 M, 1966080 M |
| 491520 | 8200 M, 32776 H, 1572872 M, 8208 H, 32784 H, 1572880 M |

## The two unresolved ninth types

* 8208 joins the end triple to an isolate. On its hit the same
  depth-six screen leaves eleven masks. Of these, 32776 M, 160 H,
  32896 M, 114688 M and 491520 H fail through seven levels.
  The 16392 miss forces a defective and again gives the 5,967
  assignments above. The 16512 miss contracts 384 to give 3,212
  assignments on (7,20) with budget 12. No split survives seven
  child levels. Exchanging isolates accounts for three further
  masks. Only 98336 remains. Its hit at height 13 has 6,822
  assignments, with eight further masks after a depth-seven screen.
  On 192, 1088, 163904 and 917568 follow a miss. Each fails within
  the remaining 12 levels. This leaves 393224, 393344, 394240
  and 180224. The middle two are equivalent by exchanging isolates.
* 106496 takes one private bit of the end triple and two fresh
  items. On a miss this leaves four consecutive pairs and three
  isolated triples on (8,20). Screen at height 14 through depth
  six. Twenty masks fall into seven classes. For 8 M, 24 H,
  144 H, 49168 H and 114688 H no eleventh split survives the
  depth-seven screen. The two surviving classes have representatives
  16392 and 16400. On their hits, five and thirteen eleventh masks
  respectively survive the same screen. In fact both of those
  openings work for the miss as shown in
  [FOUR_PAIR_CONTROL](FOUR_PAIR_CONTROL.md). To refute 106496 at
  this node one must therefore refute its hit, or refute an earlier
  choice independently.

These restrictions apply to the eighth misses only. They do not
exclude either eighth query or assert any surviving query succeeds.
Run node test_ac_chain.js next to [the shared checker](test_pair_seventh.js)
and use the AC_END and AC_MISSES tests for the transferred bounds.
