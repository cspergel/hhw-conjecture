# A six-pool path after AC0

**Unreviewed computer-assisted research draft.** Under [AC_END](AC_END.md)
and the earlier assumptions, exclude the eighth query 32832 in both
histories reaching the AC0 hit. This leaves at most six eighth types.

The query joins a private position of triple 98308 to a member of an
isolated triple 448. On a hit, six positive pools form the path

50, 3, 13, 98308, 32832, 448.

The second and fifth pools are pairs. Each consecutive intersection
is one distinct item. Two isolated triples, 3584 and 28672, complete
the eight constraints. The resulting 29,253 assignments need to fit
15 tests on (8,26).

## All ninth queries

Enumerate all splits by membership classes, including contacts with
shared positions. Both answers must leave at most 16,384 assignments.
After applying the [checker](test_pair_seventh.js) through four levels
on each child, thirteen masks remain. Reverse the path or exchange
the two isolated triples. The table records one impossible answer per
class. Depth is measured at budget 14, including the first four levels.

| Ninth mask | Equivalent mask | Answer | Depth |
|---|---|---|---:|
| 24 | 65664 | Miss | 5 |
| 144 | | Miss | 5 |
| 393232 | 393344 | Miss | 5 |
| 1966080 | | Miss | 5 |
| 196616 | | Miss | 7 |
| 131208 | 196624 | Hit | 5 |
| 917512 | 983040 | Hit | 5 |
| 393728 | 397312 | Hit | 5 |

The [tests](test_ac_path.js) check the full selected children up
to item and pool permutation, not just the counts. Since both
answers are required for every split, this removes the entire hit.

The remaining eighth masks are 131096, 163848, 917512, 80,
917520 and 393280. Only 80 is a pair. These are upper bounds on
the options in the common branch. No six-hit graph has yet been
eliminated by this argument.

Run node test_ac_path.js beside test_pair_seventh.js.
