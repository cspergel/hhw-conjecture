# Only one shared seventh query remains up to relabeling

**Unreviewed computer-assisted research draft.** Assume [SEVENTH_EDGE](SEVENTH_EDGE.md)
and all its earlier-row hypotheses for the two (8,26) cores. On six
positive answers, any shared contact at test seven must be edge 23
**paired with one fresh item** on the exact path of that note.
This does not require a strategy to make shared contact.

## The forced eighth test after a singleton miss

Use bit masks (49,3,70,140,264,528) in vertex order, with bit mask 4
for the shared item. On a singleton miss drop that bit. There are
51,613 assignments on (8,25) with 16 tests left. The unoccupied 16
positions are interchangeable.

For a family of size T and remaining height h, only queries with
miss count between T minus 2^(h-1) and 2^(h-1) need checking. Group
items by membership in the current pools and take initial segments of
each class. Extending a query can only decrease the miss count, so
prune below the lower endpoint. For each retained query try both
children with the bounded exclusions of [FOREST_PREFIX](FOREST_PREFIX.md)
at depths 2, 4 and 6. An exclusion on either answer suffices.

| Family | Assignments | Budget | Queries left up to membership classes |
|---|---:|---:|---|
| Singleton miss | 51613 | 16 | Three fresh positions |
| That triple misses | 24046 | 15 | None |
| That triple hits | 27567 | 15 | None |

Thus even the only remaining eighth test fails. In the miss row
there are 22 positions. In the hit row retain all 25 and add a
disjoint positive triple. This avoids having to solve the positive
child of the original singleton.

## The pair is still open

Use mask 1028 for the seventh pair. Its miss has 40,577 assignments
and its hit has 47,781. Applying the same first check to the hit leaves
29 query representatives. Among queries touching any shared position
only mask 2 survives, the singleton at edge 12. Among wholly fresh
queries only sizes three and four survive. This count uses membership
classes only, without further graph symmetries. Surviving a check gives
no upper strategy. Neither child is resolved here.

[Targeted tests](test_shared_singleton.py) reproduce all three exclusions
and the pair-hit restrictions. Run python -m unittest -v test_shared_singleton.
