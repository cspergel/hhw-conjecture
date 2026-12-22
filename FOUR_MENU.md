# After a fresh four-set, 24 eighth queries remain

**Unreviewed research draft.** Assume [TRIPLE_MENU](TRIPLE_MENU.md) and [NO_FIVE](NO_FIVE.md) with their earlier hypotheses. In the (8,26) family take intersecting positive triples A,B and isolated positive triples C,D,E,F, followed by a fresh positive four-set G. There are 47,250 assignments and 16 tests left. This case remains open.

## Coverage

The eighth query avoids the common position and takes at most one private position per pool except A and B. Keep both exceptions, including simultaneous use. Represent the endpoint counts in decreasing order by the empty string, A, AB, Aa, AaB or AaBb. Lowercase letters mean second private items. Use an initial segment of CDEF, optionally G, then a digit counting fresh items from zero to five. This leaves 6 times 5 times 2 times 6 minus one, or 359 nonempty types.

A miss must leave between 14,482 and 32,768 assignments. Of the 46 qualifying types, the following 19 have direct exclusions at budget 15.

| Sufficient depth | Failing miss | Failing hit |
|---|---|---|
| 1 | | AaC0 |
| 2 | | A5 |
| 3 | 3 | G5, AG3, ACG0, AaG0 |
| 4 | G1, C0, A1 | CG2, AB3, AaB1, AaBb0 |
| 5 | | C4, CD1, AC2, Aa2, ABG1 |

Three more misses reproduce [NO_FIVE](NO_FIVE.md) exactly. Replace the seventh four-set by a five-set and move one fresh item of the eighth query into that set, keeping it in the eighth query too. On a miss the added item is good, so all positive requirements and the remaining universe are identical. The fresh 4 becomes G3, C1 becomes CG0, and A2 becomes AG1. Only the miss transfers. In particular this argument cannot transfer the entire seven-hit obstruction, since a strategy for the smaller seventh pool need not handle the extra assignments.

## Surviving types

| Earlier positions used | Queries |
|---|---|
| None | 5 |
| G alone | G2, G3, G4 |
| Isolated triples, possibly G | C2, C3, CG0, CG1, CD0 |
| One endpoint item, possibly other pools | A3, A4, AG0, AG1, AG2, AC0, AC1 |
| One item from each endpoint, possibly other pools | AB0, AB1, AB2, ABG0, ABC0 |
| Two items from A | Aa0, Aa1, AaB0 |

In particular a wholly fresh eighth query must exhaust all five fresh positions. These are necessary conditions. The pair projection on the last row would require excluding five disjoint triples and a four-set on (7,25) in 14 tests. Bounded checks through ten query levels were inconclusive there. A deeper exploratory run was stopped without a result.

## A failed symmetry

Aa1 and AaB0 both split into 20,196 misses and 27,054 hits. A miss forces the shared position defective because both private A items are good. B is then satisfied, so the extra good item in B or outside is interchangeable. The misses are isomorphic.

The hits are not isomorphic under any item permutation. Within each hit family count assignments missing each possible singleton. Exactly three positions give 14,904 misses for Aa1, while four do for AaB0. This invariant separates the families even though the child counts agree. It does not show that their optimal heights differ.

[Tests](test_four_menu.py) check every split by inclusion-exclusion and by polynomial multiplication conditional on the shared bit. They also check the direct obstructions, equality of normalized transferred misses and the singleton invariant. Run python -m unittest -v test_four_menu. The deeper exclusions use the existing checker and cited lower bounds.
