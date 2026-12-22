# Four disjoint positive triples on (8,24) require at least 19 tests

**Unreviewed research draft.** The first section is a local computer-assisted lower bound using the isolated-pair identity and the bounded checker. Its application to the (8,26) cores assumes [PAIR_SIX](PAIR_SIX.md) and the earlier-row hypotheses there. It does not determine M(9,27).

## 1. Five boundary checks

Let four disjoint triples on 24 items be positive and let there be exactly eight defectives. The 158,814 assignments fit the 262,144 leaves of a height-18 tree. Suppose such a tree exists.

Its first query cannot take two items from one triple. Require their pair positive, discard the implied triple and query, and contract the isolated pair. On (7,23) three disjoint positive triples have 67,509 assignments, more than the 65,536 leaves left after the query and contraction.

The query therefore takes one item from each of $a$ old triples and $j$ fresh items. For a fixed a, increasing j enlarges the hit family by inclusion and shrinks the miss family. More generally a failing hit excludes any superset of its query and a failing miss excludes any subset. Thus the following five checks at budget 17 suffice.

| a | j | Failing child | Assignments | Query levels checked |
|---:|---:|---|---:|---:|
| 0 | 2 | Miss | 89559 | 5 |
| 0 | 3 | Hit | 93717 | 7 |
| 1 | 1 | Miss | 68463 | 8 |
| 1 | 2 | Hit | 108576 | 7 |
| 2 | 0 | Hit | 106661 | 5 |

The last hit occurs as a restriction whenever a is at least two. These rows cover all informative queries and give the claimed lower bound. The comparisons are between subfamilies after a fixed answer, without any assumption of monotonicity in the number of overlaps.

## 2. Eliminate the wholly fresh fifth pair

Take the two exceptions of PAIR_SIX. There are four disjoint positive pools of size at least three on (8,26). A fifth query of size two leaves budget 18. On a miss, if every pool still has three positions, retain three from each and apply section 1. This eliminates the wholly fresh pair. In the other exception the pair must touch a triple A, leaving an isolated pair in A on a miss.

Contract this remaining pair. The other three pools on (7,23) must fit 17 tests. Disjoint widths 3,3,5 and 3,4,4 have respectively 89,819 and 95,384 assignments and both fail in eight query levels. By restriction the other pools are triples with at most one four-set. Denote the positive fifth pair on the hit branch by Q. It shares one point with A, and the other three pools are isolated.

## 3. Test six cannot be a singleton

The common point is already excluded by SIXTH. An exterior singleton miss or a miss leaving every old triple-sized or larger pool with at least three items contains the linked Q,A family of widths 2,3 plus three isolated triples on (8,25). A private singleton miss in A gives linked widths 2,2 plus three isolated triples. These fail at budget 17 in four and six query levels respectively.

A miss in the private position of Q forces the shared point defective. This leaves three disjoint triples on (7,24) costing at least 18 by FOREST_PREFIX. A miss in an isolated triple leaves a pair. Contract it for one test. The remaining (7,24) family has linked widths 2,3 and two disjoint triples after restriction. Its 47,149 assignments fail at budget 16 in nine query levels. This also handles a larger isolate elsewhere.

## 4. Taking two private items

If both private items are in an isolated pool, require their pair positive on a hit and contract it. The same linked widths 2,3 and two disjoint triples now occur on (7,25) at budget 16. The 58,294 assignments fail in seven levels.

The only other possibility is both private items of A. Requiring them positive makes A redundant and isolates Q. Contract both disjoint positive pairs. This leaves three disjoint pools on (6,24) at budget 15. If one is a four-set, the 27,621 assignments of widths 3,3,4 fail in six levels. If all three are triples, the projection has 22,491 assignments. The depth-ten check was inconclusive on this last family.

## 5. Five exceptional shapes

Thus for both starting cores test six must have width at least two. Together with PAIR_SIX the only possible failure of the one-private-item rule has four disjoint triples, Q meeting A, and both private A positions in test six. The shared position is forbidden. Write I for an item from any of the other three triples, F for a fresh position and Y for the private member of Q.

In addition to the two private A positions the following choices of padding fail on a hit at budget 17.

| Padding | Hit count | Levels |
|---|---:|---:|
| Two I from distinct triples | 120533 | 5 |
| I and F | 113266 | 7 |
| Y and F | 103788 | 7 |
| I and Y | 113266 | 5 |
| Three F | 113967 | 7 |

Two I from the same triple already fail by section 4. Supersets inherit the hit obstruction. Only **no padding, I, Y, F, or two F** remain. These are exceptions to the private-item rule, not the full menu of sixth queries. None is asserted feasible.

[Tests](test_four_triple_bound.py) verify the five initial boundaries and all later displayed obstructions, using the [existing bounded checker](test_forest_prefix.py). A polynomial product also checks the counts for all 64 nonempty first-query types in section 1 after the private-pair exclusion. The counts alone do not certify the deeper checks. Run python -m unittest -v test_four_triple_bound test_pair_six.
