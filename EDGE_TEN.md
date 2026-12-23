# The ninth pair cannot touch the triangle

**Unreviewed computer-assisted research draft.** Continue
[EDGE_NINE](EDGE_NINE.md) at height 15 on (8,26) with masks
7,28,224,1792,14336,114688,131081,786464. Of the two surviving
pairs **only 320 remains**. It joins the separate edge to an
isolate. The proof excludes the hit on 258, so it also excludes
that nine-pool incidence pattern in any order at the same height.

Use [the checker](test_pair_seventh.js) with the isolated pair
lemma of [DRAFT](DRAFT.md). A menu of depth d tries all queries
up to identical membership columns and checks each child through
d levels. A rejection depth starts at the selected answer. Every
miss uses compressed labels for the next query. Contraction of
an isolated pair costs one test, removes one defective and leaves
the other position available. The [test](test_edge_ten.js) also
checks the item exchanges on the full pool families.

## What the tenth query can do

On 258 H there are 14,763 assignments and 14 tests left. The
pair connects triangle vertex 7 to triple 1792. Interchange
the other triangle vertices 28 and 131081, the ends 224 and
786464 of the separate edge, and the isolates 14336 and 114688.
These three independent swaps group the 26 representatives of
the depth-six menu as follows. H denotes hit and M miss.

| Mask | Class size | Exclusion |
|---:|---:|---|
| 1048656 | 4 | M depth 7 |
| 1049104 | 2 | M depth 7 |
| 1179664 | 1 | M depth 7 |
| 1050112 | 1 | M depth 7 |
| 15729152 | 1 | H depth 7 |
| 786496 | 2 | H depth 7 or common miss below |
| 1048768 | 2 | Common miss |
| 17 | 2 | M has empty depth-seven menu |
| 3407936 | 1 | Four-set below |
| 2112 | 4 | Separate edge to isolate |
| 2064 | 4 | Second link from triangle |
| 2560 | 2 | Extension from 1792 |

For 786496 and 1048768 the misses are identical after compression.
Both remove the two private positions of one end of the separate
edge. Its shared position is forced, so the other end is already
hit. Losing a private position there is equivalent to losing a
fresh one. Delete the forced singleton 32. The 7,113 assignments
on (7,22) at height 13 have an empty depth-seven menu.

The four-set 3407936 takes a private member of each end and two
fresh positions. Its miss leaves 6,969 assignments at height 13.
Only 262145 and 262148 survive the depth-seven menu. Exchange
the two triangle vertices away from the link. On 262145 M the
3,333 assignments fail at height 12 through nine levels.

## The common 1,824-assignment obstruction

On 2112 M contract isolated pair 3072. Call the resulting problem
L. At height 12 on (7,23) it has 3,779 assignments and masks

    96,130,7,28,896,7168,8201,49184

The depth-seven menu contains only 65808 and 73984. Exchange
items 1 with 4 and 16 with 8192. The miss on 65808 gives

    12,48,66,192,7,1792,2057,12304

on (7,20) at height 11. Its 1,824 assignments fail through
nine levels. This last state recurs below and also on the
contracted 2064 miss followed by 65824 M. The latter identity
alone would not exclude 2064.

## Two links from the triangle

Instead take 2064 H. The two pair links now leave different
triangle vertices and end at two interchangeable triples.
There are 7,744 assignments at height 13. The depth-six menu
is 262720,266304,15728704,15990784. Exchange the two links for
the first two choices and the ends of the separate edge for
the last two.

On 15728704 M the checker rejects height 12 at depth eight.
On 262720 M there are 3,783 assignments at height 12. The only
choice in the depth-seven menu is 918528. Its miss leaves
1,805 assignments at height 11, rejected at depth nine.

## Extending the first link

Finally take 2560 M and contract 3072. The 3,763 assignments
at height 12 on (7,23) have masks

    258,768,7,28,224,7168,8201,49184

The depth-seven menu has nine choices. Exchange the unlinked
triangle vertices or the ends of the separate edge.

| Mask | Class size | Reason at height 11 |
|---:|---:|---|
| 65537 | 2 | H depth 8 |
| 73744 | 1 | M depth 8 |
| 65616 | 4 | M gives the same 1,824 assignments above |
| 1088 | 2 | H leaves 1,980 assignments with empty depth-eight menu |

This exhausts the tenth tests. Run `node test_edge_ten.js`.
The result still allows AB1 if its forced eighth and ninth
choices work. It does not decide the other seventh families.
