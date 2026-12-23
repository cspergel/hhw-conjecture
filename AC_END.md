# Removing an extension of the end triple

**Unreviewed computer-assisted research draft.** Assume [AC_MISSES](AC_MISSES.md)
and the preceding reductions. Use the same (8,26) state after seven hits.
Consider query 425984, which takes one private position of the end
triple 98308 and two fresh items. Its miss leaves 23,868 assignments
on 23 items with budget 15. The masks are (3,32772,13,50,448,3584,28672).
The following checks use seven levels on both children of each
candidate split. It suffices that one side fails. Labels are compressed
after each answer.

## Ninth query

| Surviving mask | Equivalent masks | Side used | Reduction |
|---|---|---|---|
| 72 | 520,4104 | Miss | Contract 96 to the 5,967-assignment state in AC_MISSES |
| 80 | 528,4112 | Hit | No next split survives at budget 14 |
| 32776 | 98304 | Miss | Forced 4 leaves the linked pair and triple below |
| 196616 | | Miss | The path with 11,502 assignments in AC_MISSES |
| 196624 | | Miss | Four tenth masks below |

The 5,967-assignment state is the one obtained after contracting 96
on the earlier 72 miss from AC0, then missing 24584 in the projected
problem. It has seven defectives in 20 items at budget 13. The
11,502-assignment path has eight defectives in 20 items at budget 14.
Incidences are checked in each reuse.

## A pair and triple meeting once, plus three isolated triples

The masks are (3,26,224,1792,14336) on (7,20) with budget 14.
The family has 10,800 assignments. Only queries 36,260,2052 and 49156 survive
the split screen. For the first three, a miss and isolated-pair
contraction leave (3,28,224,770) up to permutation on (6,17)
at budget 12, excluded in AC_MISSES. The 49156 miss leaves
4,860 assignments on (7,17) at budget 13 with no surviving split.

## After 196624 misses

With (3,18,16388,13,224,1792,14336) on (8,20) and budget 14,
only masks 32784,32800,33024,34816 survive. A miss on 32784 forces
one defective and again gives the 4,860-assignment state.
The other three tests are equivalent by permuting isolated triples.
On 32800 M contract the isolated pair 96 to leave
(3,18,2052,13,224,1792) on (7,17) with 12 tests. The 2,721
assignments pass the leaf count, but the bounded checker excludes
this height at depth 12.

This leaves at most seven eighth-query types, masks 131096,
163848, 917512, 80, 917520, 32832 and 393280. These still arise
in both histories leading to the AC0 hit. No full six-hit graph is
eliminated by this exclusion alone.

Run node test_ac_end.js alongside test_pair_seventh.js and use
test_ac_misses.js for the reused obstructions.
[Research tests](test_ac_end.js) check full incidences, including
unused items, before applying a previously proved bound.
