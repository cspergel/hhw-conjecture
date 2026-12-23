# AC0 forces a triple on test eight

**Unreviewed computer-assisted research draft.** Conditional on
[AC_TRIANGLE](AC_TRIANGLE.md) and its predecessors, the two cases
below leave only mask 393280, up to symmetry, in the shared AC0
state (3,13,50,448,3584,28672,98308) on (8,26). It takes one member
of an isolated triple and two fresh items. Its hit makes two
triples sharing one item. They can be interchanged. Its miss
leaves an isolated pair. Neither child is settled here.

## Method

Take a hit on test eight. At height 15 enumerate the ninth masks
up to equal membership columns, using the [checker](test_pair_seventh.js).
For each surviving mask it suffices to exclude one answer at
height 14. M denotes miss and H hit. Depth counts recursive test
levels with the capacity bound at the leaves. As in the checker,
remove forced singletons for free and contract isolated positive
pairs for one test, reducing the defective count by one in either
case. Subsequent masks use the resulting compressed positions.

The tests check all relabelings by matching pool sizes and the
multiset of full membership columns. Equivalent masks need only
give equivalent states on the selected side.

## Four items, mask 917512

There are 28,242 assignments. Checking both children through four
levels leaves 26 masks. The following rows list direct exclusions.

| Depth | M | H |
|---|---|---|
| 5 | 3178496,32505856 | 3145736,32832,33280,36864 |
| 6 | 1048584 | |
| 7 | 7340048,3145792,3146240,3149824,163840,393216,7471104 | 1048624,7372800 |

For every remaining ninth mask take M. After contraction, check
both children of every next split through seven levels. The table
gives all survivors for the first representative of each row.

| Ninth masks | Defectives | Height | Next masks and failing answer |
|---|---|---|---|
| 17,1048577 | 7 | 14 | none |
| 1179664 | 8 | 14 | none |
| 80,528,4112 | 7 | 13 | 196640,196864 M |
| 1081360 | 8 | 14 | 32800,33024,34816,786464,786688,788480 H |
| 131136,131584,135168 | 7 | 13 | 80,528,196672,197120 M |

Use depth eight on the indicated hits and ten on the misses.
In particular the last two rows with seven defectives reduce on
the indicated miss to six defectives with eleven tests available.

## Pair, mask 80

There are 27,945 assignments. Six levels on each child leave
20 masks. Reject 131112 and 384 on M, 163872 and 917632 on H,
all through seven levels. For 163848 H exchange the eighth and
ninth hits and apply [AC_TRIANGLE](AC_TRIANGLE.md) at height 14.

Take M on each row below. After contraction screen the next
splits through seven child levels. All listed survivors fail on
M through eight levels.

| Ninth masks | Next masks for first representative |
|---|---|
| 131208, separately 16, 32896 and 425984 | none |
| 520,4104 | none |
| 544,4128 | none |
| 917512 | 196624 |
| 131232 | 136,1032 |
| 917536 | 196616 |

For the last four masks use H and six levels on each next child.

* 640 or 4224. For 640 only 163848 and 132352 survive.
  On 163848 H reorder the three hits as 163848,80,640 and use
  AC_TRIANGLE at height 13. On 132352 M use depth eight.
* 393728 or 397312. For 393728 the survivors are 557088,525440,
  655488,3670144,3671040,1576960,3801088,16252928. All fail on
  M through eight levels.

Run [test_ac_quad.js](test_ac_quad.js) and
[test_ac_pair.js](test_ac_pair.js) with Node. In the pair test
depth zero marks the two exact state comparisons to the earlier
[test_ac_triangle.js](test_ac_triangle.js), which should also be
run. This result forces a choice locally. It does not settle
either initial core or the conjecture.
