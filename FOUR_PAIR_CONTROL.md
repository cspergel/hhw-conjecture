# A four-pair path has exact cost 14

**Unreviewed constructive research draft.** This is a local result
on the miss of 106496 in [AC_CHAIN](AC_CHAIN.md). It explains why
trying to refute that miss cannot eliminate the two parent orders.

Take eight defectives among 20 items. Require the masks
(3,5,10,8196,112,896,7168) positive. The first four constraints
form a path in the order 10,3,5,8196 and the three triples are
disjoint from that path and from each other.

There are **9,720 assignments**. Since 13 tests have only 8,192
leaves, at least 14 tests are necessary. There are two inequivalent
ways to open a height-14 strategy.

| First mask | Description | Miss | Hit |
|---|---|---:|---:|
| 16392 | Private path end and one fresh item | 4266 | 5454 |
| 16400 | One item in an isolated triple and one fresh item | 4308 | 5412 |

## Constructive check

The [test](test_four_pair_control.js) builds the trees while replaying
them on the full lists of assignments, enumerated directly from the
20-bit masks. Run node test_four_pair_control.js beside
[test_pair_seventh.js](test_pair_seventh.js).

At a regular node use the first split for which neither child fails
with depth equal to the remaining child budget. In place of treating a
negative lower-bound result as a proof of feasibility, explicitly
select a query, partition the original assignments by their answers,
and recurse on both lists. The query at a node depends only on the
current family and prior answers.

During relabeling, retain an array mapping each simulated item to its
original bit. An isolated singleton is known defective and drops
without a test. For an isolated pair, examine its first member. On a
hit, drop that defective and keep the second item as a free spare.
On a miss, the second is defective. Drop it and keep a known-good
spare, represented by a zero entry. Any later query omits that entry.
A query deterministic on the restricted list can simply be skipped.
The replay charges such queries anyway.

For each first mask the replay checks that every nonempty leaf has one
assignment, all 9,720 assignments reach leaves, and maximum depth is
14. This verifies the upper bound using actual OR answers. The lower
bound here needs only the assignment count.

## Limitation

Both openings solve the **miss** branch at its exact budget.
A strategy proposing 106496 must still handle the hit, with 12,339
assignments and budget 14. The smaller tree gives no upper bound
for that hit or for either starting core.
