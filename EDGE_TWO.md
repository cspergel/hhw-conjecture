# Two exclusions after six triples with one intersection

**Unreviewed computer-assisted research draft.** Assume [TRIPLE_MENU](TRIPLE_MENU.md)
and [AC_CLOSE](AC_CLOSE.md), including their earlier hypotheses. This
applies in either core whenever the six hits are triples with one
intersection. The seventh choices AC0 and CD0 already fail. Here
A1 and 5 fail too. The resulting upper list is **3, 4, A2, A3, C1,
C2, AB0, AB1**. This says nothing about the feasibility of these eight.

Use masks 7,28,224,1792,14336,114688 on (8,26). A and B intersect,
C through F are isolated. A digit counts fresh items. Check every
eighth split at height 16 up to identical membership columns, allowing
contacts with shared items. Apply the [checker](test_pair_seventh.js)
to each child through four levels at height 15. M denotes miss and H
hit. All direct exclusions below use depth seven at height 15.

## A1, mask 131073

A miss leaves 50,247 assignments on (8,24) with pools
3,14,112,896,7168,57344. This pair meeting a triple is a reusable
obstruction in its own right. The 12 surviving splits reduce to six
by permuting the four isolated triples.

| Representative | Other masks | Failing side |
|---|---|---|
| 5 | | H |
| 65537 | | H |
| 20 | 132,1028,8196 | H |
| 65552 | 65664,66560,73728 | M |
| 458752 | | M |
| 196612 | | H |

## Five fresh, mask 4063232

A hit leaves 55,620 assignments. Exchange A and B and permute C
through F. The 23 surviving masks reduce to eight.

| Representative | Other masks | Failing side |
|---|---|---|
| 4194313 | | M |
| 33 | 257,2049,16385,40,264,2056,16392 | H |
| 4325377 | 4325384 | H |
| 29360129 | 29360136 | H |
| 29491200 | | M |
| 4587520 | | H |
| 131104 | 131328,133120,147456 | M by contraction |
| 12582944 | 12583168,12584960,12599296 | M by contraction |

Both exceptional misses shrink C to an isolated pair. Contract it
for one test. Both leave five triples with one intersection and a
larger isolated pool at height 14. The first has 13,824 possibilities
on (7,23) with a four-set. The second has 14,040 on (7,22) with a
five-set. Screen each next split through six levels on its children.
The respective lists are (786464,786688,788480) and
(16416,16640,18432). Each list is a single class under permutations
of the three isolated triples. Both representatives fail on a miss
at height 13 through eight levels.

Run [test_edge_two.js](test_edge_two.js) with Node. It compares full
child incidence columns before using any symmetry. These are local
exclusions and do not settle either core.
