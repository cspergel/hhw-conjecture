# One shared seventh hit fails in both cores

**Unreviewed computer-assisted research draft.** Assume the hypotheses
of [ONE_FOUR](ONE_FOUR.md). After six hits with one pair, test seven
must take **one private position of an end triple and two fresh items**.
The only other option, 98368, is impossible on its hit. The same
hit also excludes CD0 from [TRIPLE_MENU](TRIPLE_MENU.md), including
in the overlapping (8,26) core. The match is checked independently
of the query counts in [ONE_SEVENTH](ONE_SEVENTH.md).

## Common state

The seven positive masks are (3,13,50,448,3584,28672,98368).
They describe two triples joined by a pair, two triples intersecting
in one position, and two isolated triples. Either the central pair
or the last intersecting triple could have created this family.
There are 54,750 assignments on (8,26) with budget 16.

Count occupied defective subsets and fill the remaining positions by
binomial coefficients. Of the eighth-query representatives, 37 have
both answers at most 32,768. The depth-zero checker removes two by
contraction. Screening both children at budget 15 through six levels
leaves ten masks. The table uses the full permutation of the two
ends and the interchange of the intersecting triples. Query labels
are compressed after each answer.

| Eighth mask | Equivalent masks | Failing answer | Count on that side |
|---|---|---|---:|
| 20 | | Hit | 29283 |
| 132 | 144,32772,32784 | Miss | 26805 |
| 1966080 | | Miss | 25920 |
| 393220 | 393232 | Miss | 26514 |
| 393344 | 425984 | Miss | 26547 |

The first hit fails directly through seven levels. On the next two
misses no ninth query survives the depth-seven child screen.

## Two different misses with the same continuation

In the last two rows use the same screen to test all ninth queries.
After 393220 M only 16448 remains. After 393344 M only 16388 and
16400 remain, exchanged by reversing the three-pool path. Take a
miss on 16448 or 16388 respectively. Both give exactly

(3,5,96,8224,26,896,7168)

on 21 items with eight defectives and budget 14. The count is 12,705.
No tenth query survives checking both answers through seven levels
at budget 13. This excludes each ninth choice and completes the
eighth-query table.

## What is left

The only seventh mask after the one-pair graph is 98308 up to
symmetry. Its hit has 50,058 assignments, the AC0 hit of TRIPLE_MENU.
After six triples with just one edge there are now at
most ten seventh types, combining this result with [NO_FIVE](NO_FIVE.md).
These are still upper bounds. The three six-hit graphs remain open.

Run node test_cd_branch.js alongside test_pair_seventh.js.
The [research tests](test_cd_branch.js) compare capacity counts
against the recursive checker, verify the permutations, and check
the actual masks after both misses.
