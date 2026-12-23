# The extension by 131096 fails on its hit

**Unreviewed computer-assisted research draft.** Assume the common
AC0 state and the reductions through [AC_FOUR](AC_FOUR.md).
The path in pool masks is 50, 3, 13, 98308. Query 131096 takes
private bits 16 and 8 from 50 and 13 together with a fresh bit.
Its hit leaves 27,999 assignments on (8,26) with height 15 available.

This argument is independent of the common eighth miss studied in
[AC_FORCED](AC_FORCED.md). In particular it works even if a height-15
tree for that miss exists.

## Thirteen ninth masks in nine classes

Allow every query, quotienting by identical pool memberships.
Check both children against capacity 16,384 and through six query
levels. The surviving masks are listed below. H means hit and M
means miss. The second column uses exchanges of the three isolated
triples. Depth is the total checked at budget 14 after test nine.

| Ninth mask | Equivalent | Answer | Exclusion |
|---|---|---|---|
| 1 | | H | Depth 7 |
| 262152 | | M | Depth 7 |
| 16 | | M | Depth 7 |
| 294944 | | H | Next split |
| 131136 | 131584,135168 | H | Next split |
| 786496 | 786944,790528 | M | Isolated pair |
| 163840 | | M | Depth 7 |
| 1966080 | | M | Depth 7 |
| 8126464 | | H | Depth 7 |

In the two next-split rows no query survives checking the
children at budget 13 through seven levels.

On 786496 M, a member of triple 448 and two fresh items are
removed. The remaining two members form the isolated positive
pair 192 after compression. Contract it for one test. The remaining
masks on (7,22) are (3,13,50,448,3584,12292,16408).
There are 7,113 assignments against 8,192 leaves. At height 13
no split survives checking both children through seven levels.
This completes the table.

## Consequence

At most four eighth types remain for this shared hit, namely
163848, 917512, 80 and 393280. The only remaining pair is 80.
These four possibilities are necessary conditions and do not give
strategies. In particular the number of six-hit graphs is still
bounded by three.

Run node test_ac_link.js alongside [the checker](test_pair_seventh.js).
The [research tests](test_ac_link.js) check the mask list and
compare full incidences on the selected children.
