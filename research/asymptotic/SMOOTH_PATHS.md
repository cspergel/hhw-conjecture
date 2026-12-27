# Removing the path length limit from the inventory

Unreviewed extension of [Smooth inventory](SMOOTH_INVENTORY.md). The earlier P2 example is now paid. Allow any length of free path or of the single path attached to a triple. The terminal comparison still uses the packet estimate for isolated triples.

## Result and scope

For 2d < n ≤ 3d, T ≤ n, the modified construction gives a feasible prefix with

    T ≥ n − .844 R − O(√n).

Every counted query is a hit fixing one defective in a component **containing a triple and at least one other clause**. All pure positive path and cycle contacts can be handled without a loss when there is no such component involved. Further, no counted query is a singleton or touches any degree-two position. The coefficient is slightly larger than in the earlier draft and the path may differ. R here need not be comparable with its old value.

A degree-two position belongs to two active clauses. It is unrelated to the total number of times that item has been queried in the physical tree. An active clause always has a positive source containing it. The construction may strengthen that source. It does not dictate what an actual tester can infer.

## Prices

Use the notation, two endpoint prices and smoothed maximum of Smooth inventory. Keep T, Q, Y and A. Change Z to (3.322,1). Use the following H,L pairs for the remaining types, with m the number of edges.

| Shape | H | L |
|---|---:|---:|
| P2 | 2.302 | .45 |
| Pm, m ≥ 3 | m+.389 | .45m−.35 |
| D1 | 2.041 | 1 |
| D2 | 3.067 | 1 |
| Dm, m ≥ 3 | m+1.067 | .45m+.20 |
| Cycle of m ≥ 4 edges | m+.140 | .45m |

Continue to write P1 for immediate pair booking, P0 for no charge and D0 for an isolated triple. On closing P2 into a triangle, reserve two defectives with two bookings and one virtual slot. This costs 4u at the current weight, the same as two pair bookings. The first nonforced touch fixes one tested member defective, redeems one credit and leaves a pending pair. At termination use [Record prefixes](RECORD_PREFIX.md) for contraction, or its same first-touch argument with increasing exterior clauses. At least one good remains throughout. A triangle's spare, like a pair's spare, is not physically available until release.

## Paid moves

Use the old priorities for skips and pending groups. At z = 0 fix any tested member defective, deleting incident clauses. On the other weights apply the following options. A hit on a subset suffices even with arbitrary additional queried items. Every miss below requires the whole query as specified after removal of fixed goods.

1. Four free items, queries confined to free items, any singleton, and contacts at a degree-two position are paid. For a degree-two position simply fix it defective. On two positions from one isolated T or Q, or one from each of two such groups, use the previous pair or A operation. Also keep the previous operations on one isolated group and otherwise free positions.
2. For a free path Pm tested at an endpoint, the singleton can hit there or miss and force its neighbor. The outputs besides fixed labels are respectively P(m−1) and P(m−2). For a query on that endpoint and one fresh item, miss both and force the neighbor, or extend by the tested edge. For m ≥ 3 the extension alone pays. For m = 2 with at least two fresh items form D2 by requiring a triple at the endpoint and two fresh items.
3. Join two distinct free paths by a hit on one endpoint of each. Close a path if both of its ends are tested. This gives the booked triangle or a cycle as above. A later hit fixing a cycle vertex leaves a path with two fewer edges. For one free path endpoint and a tested item of T or Q, shorten Q to T retaining that item if necessary and join to make D(m+1). Alternatively fix the tested path endpoint defective, without changing the isolated group.
4. Join the far endpoint of Di to an endpoint of Pj to make D(i+j+1). Extend Dm, m ≥ 2, on an endpoint and a free position by a positive edge, including with further padding. For a singleton at that endpoint use the same two alternatives as for Pm with D in place of P. On a private triple singleton of Dm use a hit leaving Pm or a miss leaving P(m+1). A hit at the attachment vertex leaves P(m−1).
5. Cutting at an interior path vertex by a hit removes its two incident edges. The remaining segments are Pi and Pj, or Di and Pj on an arm, with i+j = m−2. A zero-length segment on the triple side retains its triple.
6. Keep the paid one-fresh-item pairs on Y and D1 in the earlier draft. For a remaining query choose a tested member of Y, A, Z or some Dm, fix it defective and count one unpaid contact. There must be such a member. Otherwise after the earlier rules the query could meet at most one isolated group or one free path endpoint, with the rest free, and the listed rules would apply. Its position has degree one. The cost excess is at most .844z.

All costs here are for (1) of Smooth inventory. To illustrate the repair, put s = (1−z)/z when z > 0. Divide the excess by z. The P2 endpoint plus fresh miss costs at most −.302 + 1.55s after subtracting the test. Extending to P3 costs .087 − .45s. Their nonpositive intervals meet since .087·1.55 < .302·.45. The old price of a fork was too low to pay the miss over this interval.

The exact checks are in `test_smooth_paths.py`. They test the short shapes and the affine lines for the options listed above. For the infinite ranges the following gives a finite reduction. In net costs every variable path length contributes 1 per edge at H and .45 per edge at L on both sides once in the long range. In a cut the input length is the sum of the outputs plus two. In a join the output length is the sum plus one. Hence the slopes in each unbounded length cancel separately, including at zero-length cases of the other segment. The one-index rules shift lengths by at most two and have constant differences for m ≥ 5. For two indices one may cap each independently at five. The script tests more than this range. The same cancellation bounds changes in the coefficient of z in the smoothed maximum, even on splitting a very long path. Each move uses boundedly many components, changed clauses and status decisions.

## Terminal probability and stopping

For Pm or Dm let F_m be the independent p-bit success probability multiplied by 2^m. The last path vertex splits into defective, or good with a defective neighbor. Hence

    F_(m+2) = 2p F_(m+1) + 4pq F_m.

The coefficients are nonnegative and sum to one. Check P3,P4 directly for the bound 2^(−.389), D2,D3 for 2^(−1.067). This gives every later length. Check D1, P2 and Z separately. For a cycle the normalized mass is the trace of the mth power of [[0,2p],[2q,2p]], by multiplying the endpoint transition weights around the cycle. Its eigenvalues are 1 and −4pq. Thus the mass after normalization is at least 1−(.619)^5 > 2^(−.140) for m ≥ 4.

All components have H at most their number of slots except cycles, for which H−L = .55m+.140 ≤ m. Thus the derivative bound when goods are scarce still applies. With unbounded components use the mean comparison in [Chains](CHAINS.md) §3. In a degree-at-most-two positive family, inserting a clause while preserving the degree bound changes the conditioned mean by at most one. Delete affected old clauses first, discard or restore free bits, then insert new clauses. Only boundedly many clauses change. Changing the isolation convention for a triple also costs only a bounded amount per affected component. The stopping gap therefore still has bounded increments. One may raise the fixed threshold from 100 to 1000 throughout.

For the entropy step replace the exterior multiset rounding by [Layer](LAYER.md). Exclude the isolated T packets. All remaining clauses have sizes two through four and degree at most two. At an integer within bounded distance of the exterior conditional mean the layer loses at most O(log n) bits relative to the product calculation. Choose the packet weight within one of μh and put the bounded correction in the exterior if its size tends to infinity. If the exterior stays bounded choose an attainable exterior count near the mean and put the bounded correction in the packets. For bounded packets one can fix them instead. This uses the same independent exterior convention as in Smooth inventory. The rest of the stopping and potential proof is unchanged.

## New gap

In Z test the last private triple position with one fresh item. Literal simplification after the miss, or after a hit on any nonempty subset, need not pay within the old shape list. The script reports this limitation of those options. Allowing a third attached edge is a natural possibility, but its later queries need separate checks. Contacts between already linked components also remain.

Run `python -B -m unittest test_smooth_paths test_smooth_inventory test_packets`. Passing checks do not establish the needed sublinear bound on R or independently certify the earlier proofs.
