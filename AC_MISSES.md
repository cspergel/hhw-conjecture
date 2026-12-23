# Six exclusions by misses in the shared AC0 branch

**Unreviewed computer-assisted research draft.** Assume [AC_BRANCH](AC_BRANCH.md)
and its earlier hypotheses. The common state after seven hits has
masks (3,13,50,448,3584,28672,98308) on (8,26), with 16 tests
remaining. This draft reduces the 14 eighth-query types to at most
eight. The one-pair graph still has an unresolved continuation.

A screen at height h enumerates all query count vectors by incidence
class and checks both children at budget h-1 through seven levels.
A single failing child suffices. The [tests](test_ac_misses.js) use
the earlier [bounded checker](test_pair_seventh.js). A positive
answer is H and a negative answer is M. Masks are local to the
current state after relabeling.

## Four exclusions from the same path

Let P consist of three consecutive positive pairs followed by a
triple, plus three isolated triples. The path uses a different
shared position for each adjacent pair. One labeling of P is
(3,5,10,112,896,7168,24580).

| Eighth query | Eighth miss | Only next query after screening | Result used |
|---|---:|---|---|
| 24 | 26568 | None | P on 24 items |
| 32776 | 26568 | None | P on 24 items |
| 393232 | 25380 | 196616 | Its miss gives P on 20 items |
| 1966080 | 24570 | 32776 | Its miss gives P on 20 items |

At budget 15 on 24 items P has no split surviving the screen.
At budget 14 on 20 items it has 11,502 assignments and again
no split survives. The tests check these two heights separately.
The two ways of reaching each size agree up to full item
incidences, including unused items.

## The fifth exclusion, 72

A miss removes one private item of the middle triple and one item
of an isolated triple. Contract the remaining isolated pair 96 for
one test. This gives seven defectives in 23 items at budget 14.
The masks (3,5,26,224,1792,6148) have 12,609 assignments.

The screen leaves seven queries. Reversing the path and permuting
the isolated triples give three cases. The tests compare full
incidences on the selected side.

| Query | Equivalent on selected side | Answer | Consequence |
|---|---|---|---|
| 40 | 264,2080,2304 | H | No split survives at budget 13 |
| 24584 | 26624 | M | Only 4104 survives at budget 13 |
| 122880 | None | M | Only 8224 and 8448 survive at budget 13 |

For the last row the two misses are equivalent. Contract the
isolated pair 96 after 8224 M. On (6,16) with masks
(3,5,26,224,772) there are 1,504 assignments. The bounded checker
excludes budget 11 with depth 11.

For the middle row take 4104 M. Fix the forced position 2 defective
at no test cost. The resulting (6,17) masks (3,28,224,770) must fit
12 tests. The screen leaves 1028 and 1056. Their hits are equivalent.
After 1028 H the height-11 screen leaves just 2049, 3072 and 14336.
Their respective H, H and M children fail at budget ten through ten
levels. This completes the fifth exclusion.

## A control that really fits

The opposite answer 1028 M leaves a positive isolated pair 12.
Contract it at cost one. The resulting (5,14) state with masks
(3,28,98) has **exact cost ten**. The 699 assignments exceed the
512 leaves at height nine. For the upper bound the test includes a
preorder list of 698 internal query masks. It independently enumerates
all five-subsets satisfying the three masks and replays the tree,
checking both branches are nonempty and every leaf is a singleton
by depth ten. This control does not rely on a failed lower-bound
search to infer solvability. It establishes the cost of the projection
only.

## Five follow-ups reduce to one case

For 32784 M the masks are (3,18,16388,13,224,1792,14336)
on 24 items. At budget 15 the screen leaves exactly 17, 32769,
24, 16392 and 49152. Every one of their misses leaves a forced
singleton. Fix it defective without using a test. Up to relabeling,
all five resulting states are two intersecting pairs and three
disjoint triples on (7,21). No triple touches a pair. The masks
(3,5,56,448,3584) give 11,988 assignments, and no query survives
the screen at budget 14. The tests compare item incidences under
all necessary pool permutations rather than relying on equal counts.

## Remaining cases

The surviving eighth masks are 131096, 163848, 917512, 80,
917520, 32832, 393280 and 425984. All use at least one old item.
Both an eighth pair and an eighth four-set are still possible
under this test. Run node test_ac_misses.js in the repository root.
These results apply to both histories giving the shared hit.
They do not remove an entire six-hit graph.
