# Excluding the triangle after AC0

**Unreviewed computer-assisted research draft.** Use the shared AC0
family and earlier assumptions in [AC_LINK](AC_LINK.md). The eighth
query 163848 creates a triangle on a hit, with vertices 13, 98308
and 163848. Its edges correspond to bits 4, 32768 and 8. The last
two triples are interchangeable. Triples 448, 3584 and 28672 are
isolated and interchangeable as well.

This removes the other eighth query with the miss in
[AC_FORCED](AC_FORCED.md), without needing to decide if that miss
can be solved. At most **three eighth types** remain in the shared
branch, 80, 393280 and 917512.

## Twenty-two ninth candidates in ten classes

Use masks (3,13,50,448,3584,28672,98308,163848) on (8,26).
There are 27,999 assignments and 15 tests left. Test every split up
to exchange of positions with identical pool memberships. The
screen checks capacity and applies the earlier checker through
six levels on both children. H means hit and M means miss.

| Ninth mask | Equivalent on the selected side | Side | Exclusion |
|---|---|---|---|
| 1 | | H | Depth 7 |
| 262148 | 262152 | M | Depth 7 |
| 458752 | | H | Depth 7 |
| 8126464 | | M | Depth 7 |
| 327696 | 393232 | M | Next split |
| 1835024 | | M | Next split |
| 1900544 | 1966080 | M | Next split |
| 786496 | 786944,790528 | M | Contract 192 |
| 65600 | 131136,66048,131584,69632,135168 | H | Two choices below |
| 80 | 528,4112 | H | Seven choices below |

The depth-seven entries fail at height 14. For each next-split row,
no tenth split survives checking both children through seven levels
at height 13. The 786496 miss leaves an isolated pair 192. Contract
it for one test. The 7,113 remaining assignments on (7,22) have no
split surviving a seven-level child screen at height 13. The count
also occurs in AC_LINK, but this calculation uses the actual masks.

## Two hit branches

Screen the tenth splits at height 14 through six child levels.
For each surviving mask below take the indicated answer. No eleventh
split survives checking its children through seven levels at height
12. The mask labels refer to the current compressed positions.

| Ninth hit | Tenth masks and answers |
|---|---|
| 65600 | 393232 M, 393344 M |
| 80 | 131076 M, 65544 M, 640 H, 4224 H, 327808 M, 393344 M, 458752 M |

For the two equivalent hits 640 and 4224 the count is 7,842.
The tests verify full incidences before reusing any exclusion.
Run node test_ac_triangle.js beside [the checker](test_pair_seventh.js).
[Research tests](test_ac_triangle.js) cover both tables.

Only the shared hit after AC0 is addressed here. The remaining three
eighth types are candidates, not known strategies or complete
six-hit graphs.
