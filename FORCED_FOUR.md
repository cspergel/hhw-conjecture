# A forced four-item query in the projection shared by five exceptions

**Unreviewed research draft.** Use the isolated-pair lemma of [DRAFT](DRAFT.md) and the bounded checker. The application assumes [FOUR_TRIPLE_BOUND](FOUR_TRIPLE_BOUND.md) and its predecessors. The five exceptions remain open.

## 1. A necessary projection

Write the first five positive pools as A = xab, Q = xy and three other disjoint triples, all on (8,26). The exceptional sixth tests all contain a and b. Restrict their hit to ab positive. Then A and the sixth test are implied. The two disjoint positive pairs ab and xy are isolated. Each contraction costs one and leaves a free spare. The remaining problem has six defectives on 24 items, three specified disjoint positive triples, 15 free positions and budget 15. It has 22,491 assignments.

**Any height-15 solution to this projected problem must open with four fresh items.** This is not an assertion of existence. Both answers to that query still need solutions of height at most 14.

## 2. Six checks

The following queries have an impossible child at budget 14. Old representatives in different triples and fresh positions are interchangeable within their respective classes.

| Query | Failing answer | Assignments | Sufficient checker depth |
|---|---|---:|---:|
| Three fresh | Miss | 12663 | 6 |
| Five fresh | Hit | 14445 | 6 |
| One old and one fresh | Miss | 11346 | 8 |
| One old and two fresh | Hit | 13182 | 10 |
| One from each of two triples | Hit | 14219 | 6 |
| Two in one triple | Hit | 16275 | 3 |

A failing hit rules out every superset, since the larger hit family contains the smaller. A failing miss rules out every subset by fixing any extra positions good. Thus the last four rows exclude all contacts with earlier triples. The first two leave only width four. Its miss has 10,179 candidates and its hit has 12,312.

## 3. Second query

Call the three original triples old. A miss removes the four tested positions. A hit retains them as a positive pool G. Both branches have eleven untouched positions. In a reduced tree do not ask a query containing a whole positive pool or positions known good. The following table gives the remaining second-query types after capacity and bounded child checks. Old positions must come from distinct triples.

| First answer | Old positions | Positions in G | Untouched positions |
|---|---:|---:|---|
| Miss | 0 | 0 | 3 or 4 |
| Miss | 1 | 0 | 1 or 2 |
| Miss | 2 | 0 | 0 |
| Hit | 0 | 0 | 4 or 5 |
| Hit | 0 | 1 | 2 or 3 |
| Hit | 1 | 0 | 1, 2 or 3 |
| Hit | 1 | 1 | 0 |

These five and eight types are necessary possibilities only. The checker tries all incidence counts, including two from the same old triple and up to three from G, and excludes a query if one child exceeds 8,192 leaves or fails within five further query levels. A deeper exploratory check on the four-set hit was stopped without a certificate. No lower bound above 15 is claimed here.

## 4. What is forced in the original tree?

If the seventh test avoids all four positions x,y,a,b, the first-query restriction applies directly. In fact, in each informative child of the restricted family the two positive pairs are still isolated. Contracting both gives that same answer child of the projected problem with budget 14. Consequently the seventh test must be four fresh items outside the three triples and the two pairs. A constant answer on the restriction would give a projected height of 14, already impossible by counting. If the eighth test also avoids the two pairs, the same reasoning in its children gives the table above after removal of known goods. Again a wasted test is impossible since both first-answer counts exceed 8,192.

For a seventh test touching a pair, the projection may skip that very test. It would be invalid to impose the forced projected opening on such an original query. Also, a position used only in the surplus padding of test six may be fresh on the restriction.

[Tests](test_forced_four.py) compare all enumerated splits with an independent polynomial product and verify the lower bounds using [the Python checker](test_forest_prefix.py). Run python -m unittest -v test_forced_four. Only the split counts have a second implementation.
