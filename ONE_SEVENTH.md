# Four seventh queries after one pair

**Unreviewed computer-assisted research draft.** Assume [PAIR_EIGHTH](PAIR_EIGHTH.md)
and its earlier hypotheses. This concerns the remaining one-pair graph
0102 in the disjoint (8,26) core. Test seven can have only the following
forms, up to permutations. The end triples meet the central pair.
The three isolated triples meet no other pool. Fresh items are outside
the six pools.

| Query | Mask | Miss | Hit |
|---|---:|---:|---:|
| Four fresh items | 491520 | 38745 | 52380 |
| One member of an isolated triple and two fresh | 98368 | 36375 | 54750 |
| One private member of an end triple and two fresh | 98308 | 41067 | 50058 |
| One private member of an end triple and one member of an isolated triple | 68 | 37497 | 53628 |

None is asserted feasible. The number of six-hit graphs remains three.

## Coverage and the four-cycle

Use (3,13,50,448,3584,28672) on 26 items with eight defectives and
budget 17. The two given triples count toward the six hits. By
[SEVENTH_PAIRS](SEVENTH_PAIRS.md) and [SIXTH_PATH](SIXTH_PATH.md),
shared points and repeated contacts in a pool are excluded. Take a
private member of zero to two ends and a member of zero to three
isolates, then zero to eleven fresh items. For the 91,125 assignments,
a miss must have between 25,589 and 65,536. Nineteen choices qualify.

Taking one private item from each end gives mask 20 before padding.
On a hit require this pair positive, regardless of padding. The four
pools 3,13,50,20 have two different covers of size two, masks 17 and 6.
Both avoid the three isolates. By [CHOICE](CHOICE.md) this costs
at least one plus the cost of three disjoint triples on (6,24).
[THREE_TRIPLE_CHAIN](THREE_TRIPLE_CHAIN.md) gives 16 for the latter
as a lower bound. The total exceeds 16. This excludes 20, 32788 and
98324. The tests also check 32788 directly.

## Local child checks

The following masks have an answer failing at budget 16 through
the indicated number of query levels. The depths need not be minimal.

| Answer | Levels | Masks |
|---|---:|---|
| Miss | 2 | 4, 64 |
| Miss | 4 | 98304 |
| Miss | 7 | 32772 |
| Hit | 6 | 1015808, 229440, 32836, 32788, 229380 |
| Hit | 7 | 576 |

A hit on 33344 contains the bad hit on 576. The 32772 miss has
masks (3,5,26,224,1792,14336) on 24 items, also obtained in
[PAIR_ORDERS](PAIR_ORDERS.md) after the sixth miss for 020312 and
the hit on 14336.

## Two linked exclusions

The 32832 miss on 24 items leaves an isolated pair. Contract it to
obtain a central pair joining two triples and two isolated triples
on (7,23) at budget 15. The masks are equivalent to (3,13,50,448,3584).
No split survives seven child levels. This is also the family left
by 12544 H then 16400 M in PAIR_EIGHTH after fixing the singleton.
The two projections spend different numbers of tests to reach the
same 24,834 assignments with the same budget.

For 229376, three fresh items, follow the miss. On (8,23) at
budget 16 the depth-six child screen leaves 32832,33280,36864
and 229376. The first three are equivalent. On a miss contract
the isolated pair. The same five-pool family as above now occurs
on (7,20), with 12,738 assignments and budget 14. No split survives
six child levels. The last mask misses to the original six pools
on (8,20) at budget 15, also failing the depth-six child screen.

## Shared problems across histories

The tests check complete incidence signatures on the seventh hit,
permuting the pools and retaining unused positions. In each row both
families have budget 16. Only the indicated answer transfers.

| One-pair mask | Alternative starting state and seventh query |
|---|---|
| 98368 | One edge among six triples, then CD0 in [TRIPLE_MENU](TRIPLE_MENU.md) |
| 98308 | One edge among six triples, then AC0 in TRIPLE_MENU |
| 491520 | Five triples and a four-set disjoint, then a pair joining two triples |
| 229376 | Six disjoint triples, then a pair joining two triples |

The last equivalence does **not** exclude that pair after six disjoint
triples. The contradiction above for 229376 uses the miss.

Run node test_one_seventh.js with [the checker](test_pair_seventh.js)
in the same directory. The [research tests](test_one_seventh.js) use
the earlier isolated-pair identity and graph restrictions.
