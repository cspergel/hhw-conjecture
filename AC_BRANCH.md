# The AC0 hit and the remaining one-pair history

**Unreviewed computer-assisted research draft.** Under [CD_BRANCH](CD_BRANCH.md)
the only seventh query after a pair among the first six is 98308.
Its hit also occurs after AC0 in the one-edge six-triple state.
The common positive masks are (3,13,50,448,3584,28672,98308)
up to relabeling, as checked in [ONE_SEVENTH](ONE_SEVENTH.md).

There are 50,058 assignments with eight defectives on 26 items
and budget 16. Any eighth query **avoids shared items and takes
at most one private item per pool**. At most fourteen types survive
up to symmetry.

## Mask dictionary

Call 13 the middle triple, 50 the end next to the pair and 98308
the end next to the middle triple. The path in order is 50,3,13,98308.
Use 8 for the private position of the middle, 16 for a private
position of 50, 32768 for a private position of 98308, and 64 for
one position in an isolated triple. Fresh bits start at 131072.

| Occupied part | Permitted fresh counts after screening | Masks |
|---|---|---|
| None | 4 | 1966080 |
| Middle | 3 | 917512 |
| End next to pair | 2,3 | 393232,917520 |
| End next to middle | 2 | 425984 |
| Isolated | 2 | 393280 |
| Middle and end next to pair | 0,1 | 24,131096 |
| Middle and end next to middle | 0,1 | 32776,163848 |
| Middle and isolated | 0 | 72 |
| Both ends | 0 | 32784 |
| End next to pair and isolated | 0 | 80 |
| End next to middle and isolated | 0 | 32832 |

## Audit

The occupied-support count with binomial filling on unused positions
gives 64 representatives meeting capacity. Compare all those miss
counts with inclusion-exclusion. Depth-zero checks including
contractions leave 61. Checking the children of every split through
six levels at budget 15 leaves 28 representatives. This screen includes
shared and repeated positions. Besides the table, allowing separate
choices of each of the three isolated triples, the remaining masks
are 1, 48, 163856, 131136, 131584 and 135168.

* A hit on 1 fixes one defective and discharges 3 and 13. The five
  remaining triples are disjoint on (7,25). Their 25,920 assignments
  fail at budget 15 by [SEVENTH section 2](SEVENTH.md).
* On 48 H the pair implies 50. Contract the isolated 48 for one test.
  On (7,25) the masks (3,13,448,3584,28672,98308) have 13,824
  assignments. At budget 14 no split survives a depth-seven child
  screen.
* 163856 H fails through seven levels at budget 15.
* 131136 M fails through seven levels at budget 15. The last two
  masks give isomorphic misses by exchanging isolated triples.

Run node test_ac_branch.js alongside test_pair_seventh.js.
The [tests](test_ac_branch.js) check the counts, representative
list and symmetry permutations. They use the earlier disjoint-triple
result for 1 H. The table gives necessary conditions, with no claim
that any of the fourteen splits admits a full strategy. An exclusion
of this shared hit would rule out the one-pair graph entirely.
