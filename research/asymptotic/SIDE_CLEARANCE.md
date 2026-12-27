# Side graphs with vertex deletions

Unreviewed research draft extending [Nested clearance](NESTED_CLEARANCE.md). The side graph can now contain arbitrary connected components without **induced** K₂,₃ alongside the disjoint full blocks. These components may have induced four-vertex paths before the exceptional cover is removed. This does not eliminate those paths from the exceptional statistic.

## History and scope

Use the primary block, shared padding, marks and isolation of Nested clearance. Allow a simple graph on the other surviving positions. Its components may be K₂,₃ or any graphs with no induced K₂,₃. Use exactly one secondary positive per edge, with that edge as its final residual. As before each such positive includes some primary padding, and if it has only one padding position then that position must be marked. All padding has cleared by evaluation. Only the designated positives may touch the union through evaluation.

For example a clique on arbitrarily many side positions may coexist with a chain and several full blocks, all using the same marked position. A clique on five vertices contains K₂,₃ as a subgraph but has no induced copy. This example describes incidence alone.

Keep the ordinary projection, with the primary surviving complete. The accessible-pair argument in [Nested blocks](NESTED_BLOCKS.md) uses uniqueness of each final pair and applies to every side edge here. The projected graph on each support is induced on its accessible vertices. Thus a side component without induced K₂,₃ cannot acquire one. A pre-epoch retained pair is already direct. Incoming pairs occur in whole disjoint forks. Ordinary secondary sources are still joined to ordinary primary sources via padding. Ignore detached incoming-only forks. Use one joint payment within the positive incidence component as before. All induced copies there belong to the designated full blocks, so this extension adds no competing owner of a join charge.

Apply Nested clearance to the original primary and the side blocks originally equal to K₂,₃, including all their partial projections. The argument below bounds the extra factors from all other side components in that **same** calculation. We use the previous graph estimates and accounting, including [Network helpers](NETWORK_HELPERS.md), [Shared helpers](SHARED_HELPERS.md) and [Shared zero](SHARED_ZERO.md). In particular each unused edge source supplies at least .038 after the second estimate, and each surviving connected nonfork with an edge and neither forbidden induced graph supplies .025. These statements concern the graph after the exceptional vertex cover is removed.

## A lower estimate for cographs

Use the same p, q, y, v, c, D, A, F and 16 cells as Nested clearance. Put w = .57 on the first fifteen cells and .62 on the last. For a graph G write m(G) for its edge count and P(G) for the probability that every edge is hit under independent p-bits. A connected graph without an induced four-vertex path (a connected cograph) satisfies

    P(G) / v^m(G) ≥ w.

This lower estimate also holds in the presence of induced K₂,₃. The separate .025 credit requires their absence.

For orders two through six the test enumerates all profiles of edge count, independent set counts by size and connectivity. A cograph is obtained from singletons by disjoint union and complete join, by the disconnected-complement property used in [Dense blocks](DENSE_BLOCKS.md). Union multiplies independence polynomials and join adds them and subtracts one. If the counts are a_j, the required probability is the sum of a_j q^j p^(n−j) because the good set is independent. This increasing event has its smallest probability at the lower endpoint of each cell. Singletons give ratio one.

For order at least seven split the graph as a join of two nonempty graphs of orders k ≤ l. Thus l ≥ 4. Require every vertex on the smaller side defective and satisfy the internal edges on the larger side. At most floor(l/2) nontrivial components there need induction. The normalized probability is at least

    (p/v^l)^k w^floor(l/2).

Internal edges on the smaller side only improve this bound. The checks give p/v⁴ > 1, p w²/v⁴ > w and w > v². Take k = 1 for a lower bound. The expression increases from l = 4 to 5 and increases on each parity class thereafter, proving the claim.

## Keeping the removed edges in the probability calculation

Write G for the additional projected side graph **before** exceptional deletion, and G' for the induced subgraph left by that deletion. This argument needs vertex deletion. It would fail to justify the attachment count for arbitrary edge deletions. Let a edges be lost. Keep their hits in the probability calculation. Positive association under the original independent bits gives

    P(G) ≥ A^a P(G').

This is a terminal comparison only. It does not assume positive association under the conditional law at a query. Normalize by v per edge. As before each incoming fork multiplies the comparison by v²/F ≥ 1 when passing to ordinary hits. We may discard that improvement, except that a wholly incoming isolated fork cancels exactly.

There are three cases for the nontrivial components of G', which has no induced four-path by the cover construction.

* Each nonfork contributes at least w by the preceding lemma. Use one .025 surplus per such component.
* A bare fork incident to a lost edge contributes F/v². Do not use any removal gain on this fork. There are at most a such forks. Indeed a lost edge has at most one endpoint in G', so distinct touched forks can choose distinct lost edges.
* Every other bare fork was already an entire component of G. If ordinary, include its two arms in the marked and unmarked removal estimates of Nested clearance. If incoming, cancel it. A mixed fork is impossible here because an incoming edge has its sibling in G.

The last case is essential. There may be arbitrarily many untouched forks and no unused edge sources. At a removal, fix the other padding bits. Untouched forks factor from the remaining graph on surviving positions. For all remaining side requirements the ratio is at least one by monotonicity. Thus shared padding does not alter the previous pointwise multiplication or require a second use of any removal gain.

If b counts the new nonfork components, the extra terminal factors beyond the untouched forks are at least

    w^b R^a,     R = (A/v)(F/v²).

Here F/v² ≤ 1, so including it once per lost edge is conservative. The a unused sources are distinct from sources of retained edges. The two comparisons needed in the logarithmic payment of Nested clearance are

    .025 + D c ln w > 0,
    .038 + D c ln R > 0.

The test uses the lower endpoints for A and F. For 0 < x ≤ 1 set t = (x−1)/(x+1). The odd power series gives ln x ≥ 2t + 2t³/[3(1−t²)] since all remaining terms are nonpositive and their denominators are at least three. With this bound the two margins exceed .004265 and .008661 respectively. No additional negative test is charged. Below .169 the previous direct graph comparison still applies.

## Checks and remaining question

Run `python -B -m unittest test_side_clearance test_nested_clearance test_nested_blocks test_shared_zero test_network_surplus test_live_padding`. The new tests compare the recursive profiles against all labeled graphs through five vertices, check the attachment count on all five-vertex graphs and vertex subsets, and check the rational inequalities in all cells. The connected profile counts at orders two through six are 1, 2, 4, 9 and 20. These count profiles, not isomorphism classes.

This is a local extension of the conditional asymptotic argument. Overlapping induced K₂,₃ copies, unrestricted outside contacts and general residual pools remain outside this rule. The bound J = o(n²) on the maximum path sum of exceptional packing sizes is still an assumption. Even an unconditional T ≥ n − o(n) would allow a saving of one test and would not settle exact optimality for n < 3d.
