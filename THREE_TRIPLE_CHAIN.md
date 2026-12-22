# Three triple bounds remove all five exceptional sixth queries

**Unreviewed computer-assisted research draft.** Let $H_3(6,n)$ be the cost with six defectives and three specified disjoint positive triples. Under the [isolated-pair lemma](DRAFT.md), the local bounds here are

$$H_3(6,17)\ge14,\qquad H_3(6,20)\ge15,\qquad H_3(6,24)\ge16.$$

The application to the (8,26) cores also assumes [PAIR_SIX](PAIR_SIX.md), [FOUR_TRIPLE_BOUND](FOUR_TRIPLE_BOUND.md) and their earlier-row hypotheses. On the all-positive path, **through six tests every test has size at least two, no item occurs three times, and no two pools share more than one item**, even with earlier pairs. This does not establish acyclicity at test six or resolve M(9,27).

## 1. Why three smaller families suffice

The previous [forced opening](FORCED_FOUR.md) left a single possible first query at height 15 on 24 items. A miss on its four fresh positions leaves the 20-item family at height 14. There a miss on three fresh positions leaves the 17-item family at height 13. Proving the exclusions from the bottom up avoids the need to decide the large hit branches of those two queries.

The three families have 4,725, 10,179 and 22,491 assignments respectively. Write F for a fresh item, A and B for representatives of distinct triples and a for a second item from A. Labels can be permuted freely. For a fixed parent, a hit obstruction excludes supersets of the query and a miss obstruction excludes subsets. These follow by restriction of the child family to the assignments witnessing the original obstruction.

The table gives a failing child at each boundary. The integer after the answer is a sufficient query depth in the bounded checker. The child budgets are respectively 12, 13 and 14.

| Query | 17 items | 20 items | 24 items |
|---|---|---|---|
| Last impossible fresh miss | 2F, miss 7 | 3F, previous bound | 4F, previous bound |
| First impossible fresh hit | 3F, hit 7 | 4F, hit 7 | 5F, hit 6 |
| Last impossible miss through A | A, miss 3 | A+F, miss 7 | A+F, miss 8 |
| First impossible hit through A | A+F, hit 10 | A+2F, hit 7 | A+2F, hit 10 |
| AB | hit 7 | hit 7 | hit 6 |
| Aa | hit 3 | hit 7 | hit 3 |

Any query taking two old items contains AB or Aa. All other queries use one old item or none, with the adjacent fresh boundaries covering every width. Thus the six checks in the first column exclude height 13. The next two columns each require only five new checks, since the intervening miss is already excluded. This argument rules out a tree at the stated budget without claiming an optimal strategy at the next height.

## 2. Apply the last bound before any seventh query

In each exception four disjoint triples are positive, one written xab. Test five is the positive pair xy. Test six contains a and b, possibly with padding. Require ab positive on its hit. This implies both xab and the sixth answer. Discard those two clauses. The pairs xy and ab are now isolated from each other and the other three triples. Contract them successively, charging one test each and keeping a free spare from each.

The resulting (6,24) family needs at least 16 tests by section 1. Thus the sixth hit requires at least 18 more tests, exceeding its budget of 17. This argument is uniform in the padding. It never assigns the forced opening of a projected tree to an original query touching a contracted pair. Together with the earlier exclusions this removes all five exceptions.

## 3. Checks and limitations

Run python -m unittest -v test_three_triple_chain for the [sixteen boundary certificates](test_three_triple_chain.py). The count audit uses a product of positive-pool polynomials for the parent and miss. The depth checks use [the standard checker](test_forest_prefix.py). A depth limit by itself cannot exclude a family.

Run python audit_seventeen.py -v for a slower [explicit assignment audit](audit_seventeen.py) of the six base boundaries. It lists all 4,725 legal assignments and represents each position by the rows containing it. Hits are unions of columns restricted to the current rows. Misses use the complementary rows. It never renumbers positions. At each step it substitutes constant positions in the retained positive requirements and drops supersets of smaller requirements. Among the remaining live positions identical incidence vectors permit arbitrary permutations. Testing all counts from each class therefore suffices. A contracted isolated pair is checked by keeping the rows containing a fixed member and decrementing the budget. Both implementations rely on that mathematical lemma and incidence symmetry. The explicit audit does not independently rerun the later two columns.

The first calculation on the larger 24-item hit was stopped without a certificate. Nothing here uses its outcome. The decisive branch is the successive pair of fresh misses.
