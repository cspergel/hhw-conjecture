# The seventh query cannot be five fresh items after the one-edge triple prefix

**Unreviewed research draft.** Conditional on [TRIPLE_MENU](TRIPLE_MENU.md), including the isolated-pair lemma and the earlier-row assumptions. The six-hit family has eight defectives among 26 positions, with positive triples A,B sharing one position and four isolated positive triples C,D,E,F. Its budget is 17.

Of the previous twelve seventh queries this excludes 5. The remaining wholly fresh seventh queries are 3 and 4. The other nine types and earlier pairs remain open here.

## The eighth query

Suppose the fresh five-set G hits. There are 55,620 assignments and 16 tests left. By TRIPLE_MENU the eighth test uses no shared point and at most one member per pool. There are four untouched items. Use the first 0 to 2 of AB, the first 0 to 4 of CDEF, optionally G, and 0 to 4 fresh items. This gives 149 nonempty types. Each letter specifies one private item and the digit counts fresh items.

A miss must have between 22,852 and 32,768 assignments inclusive. Exactly fourteen types qualify. Levels denote sufficient checker depth at budget 15, except for the two explicit projections below.

| Query | Miss | Hit | Failing answer | Levels |
|---|---:|---:|---|---:|
| 4 | 30510 | 25110 | Miss | 3 |
| G2 | 31212 | 24408 | Miss | 3 |
| G3 | 26514 | 29106 | Miss | 6 |
| C1 | 30240 | 25380 | Miss | 1 |
| C2 | 26055 | 29565 | Miss | Project |
| CG0 | 25866 | 29754 | Miss | Project |
| A2 | 30105 | 25515 | Miss | 3 |
| A3 | 25245 | 30375 | Hit | 5 |
| AG0 | 30402 | 25218 | Miss | 4 |
| AG1 | 26028 | 29592 | Miss | 7 |
| AC0 | 25380 | 30240 | Hit | 6 |
| AB0 | 31725 | 23895 | Miss | 2 |
| AB1 | 26865 | 28755 | Miss | 6 |
| ABG0 | 23274 | 32346 | Hit | 1 |

## A shared projection

For C2 and CG0 take the miss. C becomes an isolated positive pair. Its contraction charges one test, removes one defective and replaces two positions by a single free spare. The remaining five triples A,B,D,E,F have just the original overlap. Write x for the size of the surviving G.

| Miss | x | Remaining n | Defectives | Candidates | Budget |
|---|---:|---:|---:|---:|---:|
| C2 | 5 | 22 | 7 | 14040 | 14 |
| CG0 | 4 | 23 | 7 | 13824 | 14 |

Both projected families fail at depth eight in the bounded checker. The counts alone would allow either. The second projection also excludes testing one isolated triple member and one fresh position after a fresh **four** hits seventh. That miss leaves exactly the same family after contracting the pair.

Thus every eighth query after a fresh five-set hit has an impossible answer. A seventh query must handle a hit as well as a miss, so the five-set is excluded.

## Reproducibility

Run python -m unittest -v test_no_five. [The tests](test_no_five.py) fix the order A through G by position labels. Equal-sized pools in a reduced state need not occur in this order. An exploratory enumeration that assumed the first two reduced pools were the endpoints missed cases. The corrected test checks the layout against the prior seventh hit and checks all 149 splits by inclusion-exclusion and a separate polynomial product conditional on the common bit. It verifies isolation and relabeling before the two projected checks. The deeper exclusions all use [the same Python checker](test_forest_prefix.py), so the split audit is independent only for counting.
