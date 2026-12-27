# Paying together for closed groups of nested blocks

Unreviewed structural draft. FREE_FORKS excludes a K₂,₃ subgraph among the raw side pairs. Here is an additional qualification allowing up to four other complete K₂,₃ blocks in that graph under explicit closure and padding conditions. One group receives one joint calculation. No helper hit is charged once for its own block and again for its role in another block.

## Physical history condition

As in SIX_SOURCES, read queries after removing positions already negative at the time of the query. Choose a primary induced K₂,₃ with the usual six distinct positive sources. Each source is its final edge, optionally with one extra. These extras are distinct and have all tested negative by evaluation.

Take k−1 further copies on disjoint sets of five positions, also disjoint from the primary support and its extras. Require all of the following.

* Each further copy has six positive sources, one per edge. Each is its final edge plus a nonempty set of positions that have cleared by evaluation, including at least one primary extra.
* Through evaluation, the only positives touching the union of all these source pools are the designated 6k occurrences. This includes the positions in the padding. Misses may be mixed and sources may interleave.
* For k = 2 or 3, no further size restriction is needed. For k = 4, each source has width at most three. For k = 5, every block, including the primary, uses all six primary extras once each, one per edge, in any permutation.

For instance, five disjoint copies can each use the same six padding positions, with a different matching of positions to edges in each copy. The thirty hits can occur in any order followed by a miss on all six positions. A source in one copy can be a helper of a source in every other copy. The construction describes the history, without claiming it is an efficient strategy.

These are additional sufficient conditions only. The upper-epoch argument still assumes J = o(n²) for the exceptional packing in the previous drafts, with this alternative added. It gives the same conditional T ≥ n − o(n) in 2d < n ≤ 3d. No priority claim or unconditional theorem is intended.

## Projection and group ownership

First consider a primary copy surviving in the ordinary projection. Its six sources are ordinary or incoming as in SIX_SOURCES. A further block may survive only in part. Its projected residual pairs are precisely the cross edges between its accessible vertices, ignoring isolated vertices. Indeed an ordinary residual pair has accessible endpoints. Conversely a positive with both final endpoints accessible cannot be omitted because of a permanent defective or a still hidden edge. Redemption leaves a permanent witness, which cannot lie in the deleted padding. A pre-epoch occurrence retained this way is certified by an incoming edge. Its literal pair witness must be the very same occurrence, since no other occurrence can have that final pair. Thus its padding has already cleared at epoch start. This is the accessible-pair argument of SIX_SOURCES applied edge by edge. In particular one may delete vertices in this comparison, but one may not arbitrarily delete edges and still use the table below.

Every projected nonempty component is therefore a complete bipartite graph with one or two vertices on one side and up to three on the other. Each contains at most one whole incoming fork since two disjoint forks need six vertices. No incoming edge runs between blocks. Discard detached incoming-only forks if desired, counting their blocks as empty. Every ordinary occurrence in a further block still contains a primary extra, whose primary source must also be ordinary. Hence the retained occurrences are in a single component of the incidence relation joining positive sources that share a position at query time, including their padding. No other positive meets that component. A component of the incidence relation is larger than a component of the final pair graph in general.

Use this projected description for the ordinary qualification, including the incoming-fork count condition below for the five-block rule. At the physical level it suffices to know that each qualifying primary passing to the ordinary history supplies such a witness. If several choices qualify in one incidence component, take one witness for that component. Its complete blocks include every possible charged copy there since the final pair components are disjoint and have at most five vertices. Apply the group payment when a qualifying primary there needs it, replacing any separate hit or helper charges for the complete blocks it covers. If a primary is deleted and no surviving reduction needs this new qualification, use the earlier rules as usual.

No positive outside the component can spend a hit from it through an extra or helper incidence. The earlier connected-copy charges of SHARED_HELPERS also stay within a single positive incidence component. An old reduction using only selected hits on its connected copy likewise stays inside that component. Mixed misses share only by distinct positions as before. Each full block can cost at most one join reduction, by CLOSING_PAIRS. The no-other-positive condition on the primary support preserves the earlier protection against two qualifying pairs joined to one independent triple.

If just the primary survives complete, use the ordinary calculation of FREE_FORKS. The other retained blocks are proper vertex restrictions and contain no K₂,₃. Their ordinary positives are helpers of the primary and the initial side edges are covered by the incoming convention. Isolation of the whole incidence component supplies ownership here. This case concerns the projected side graph, even if the original side graph had complete copies.

## Joint product for at least two full blocks

Let r ≥ 2 count the full projected blocks before exceptional deletion, e the total projected edge count and j the number of incoming forks. There are n = e−2j ordinary hits. Put q = 1−p, F = p+qp² and H = p²+p³−p⁵. The masses of the terminal edge events on independent p-bits are

| Component | Edges | Mass |
|---|---:|---|
| Empty | 0 | 1 |
| K₁,₁ | 1 | 2p−p² |
| K₁,₂ | 2 | F |
| K₁,₃ | 3 | p+qp³ |
| K₂,₂ | 4 | 2p²−p⁴ |
| K₂,₃ | 6 | H |

A complete bipartite edge family is satisfied exactly when all positions on at least one side are defective. Let M be the product of the masses in the table over the blocks. For conditional hit probabilities hᵢ at the actual ordinary source tests,

    ∏ hᵢ ≥ M / Fʲ.

Initially the local mass is Fʲ. At each hit the local mass is multiplied by hᵢ. A negative answer can only decrease the independent mass of the increasing requirements when the newly good positions are deleted. Positives outside the component are disjoint. Finally the blocks have disjoint surviving supports and all padding is good, giving M. This telescopes without independence of the shared extras under the history-conditioned law.

Each K₁,₁, K₁,₃ or K₂,₂ supplies a separate .025 by the nonfork estimate of NETWORK_HELPERS. If any of its edges is lost to the exceptional cover, take one unused-source allowance instead, worth at least .038 after the earlier deduction. Count at most one credit per such component. Let b be their number. None is itself a charged full block. These terminal credits do not consume any node divergence. When b ≥ r they already suffice.

## Bounding the departure from balanced tests

Write z = .50954 and let V be a lower bound for M/Fʲ. For n probabilities with product at least V, the arithmetic-geometric mean inequality and convexity give squared cost at least

    n max(0,V^(1/n)−z)².

Use this directly for k ≤ 3 or j > 0. For k = 4 or 5 with j = 0, the first hit uses free positions and has probability at most x = 1−(1−p_high)³ < z. Count (z−x)² and apply the product bound to the rest with V/x. Take the better of this and the plain bound.

For k = 5 any incoming source implies a primary extra cleared before the epoch. Each full block has an occurrence using that extra, necessarily before the clearing miss. That edge is incoming, so the incoming fork containing it is in the same block. Thus j = 0 or j ≥ r.

When k = 5 and j = 0 the second hit is also a triple. If disjoint from the first remaining clause its probability is at most x. Otherwise it meets a remaining position of a positive triple or shortened pair. Its marginal is at least 1/(1+q+q²), and conditioning it good leaves increasing constraints. The hit probability is at least

    y = 1−q²(1−1/(1+q+q²)) > z

using q at the lower p endpoint. The first positive can lose only its extra before this test. The low case gives 2(z−x)² plus the product bound for n−2 hits with V/x².

For the high case let t be the smaller of y and a downward-rounded (V/(xy))^(1/(n−2)). The cost is at least

    (z−x)² + (y−z)² + (n−2)max(0,t−z)².

For t ≤ z just use the first two hits. Otherwise the inequality

    (h−z)² ≥ (t−z)² + 2t(t−z) ln(h/t)

follows from the tangent to the square and ln u ≤ u−1. Apply it at t to the later hits and at y to the second. The second log is nonnegative and its coefficient at y is at least the coefficient at t. The sum of these logs is nonnegative by the product bound. This proves the estimate even when the second probability exceeds y. Take the worse of the two cases, then the better of this and the earlier bounds.

## Price comparison and checks

Use the grid and multipliers of FREE_FORKS. On the short interval the exact exposed-block allowance needed here is .0244 rather than the earlier rounded .025. Each complete copy is a whole five-vertex component, so no larger join price is needed. LIVE_PADDING gives .016 for the graph factor and at most 7 times .0012 from the second inequality. The test rechecks both comparisons. Terminal nonfork credits remain .025. Outside the short interval use the earlier per-cell prices.

Run `python -B -m unittest test_nested_blocks test_shared_zero test_network_surplus test_live_padding`. The new script encloses M below and Fʲ above using opposite endpoints. It rounds roots down to millionths by integer power comparisons. It checks 3,200 combinations of grid cell, unordered block shapes and incoming count for r ≥ 2 and b < r, including some impossible histories. The smallest margin over the total required price exceeds .000309. It occurs at the high cell with two full blocks, three bare forks and no incoming edges. The count excludes the immediate b ≥ r case and the single-full-block reduction, which relies on FREE_FORKS.

## A projected criterion without a block count limit

For a closed projected group of this form with arbitrarily many full blocks, suppose the number of proper nonempty components is at most half the number of full blocks. No first-hit or second-hit restrictions are needed for this calculation. Add two dummy factors z for each incoming fork. Since z² ≥ F, the augmented product is at least M, its length is e, and its squared cost is unchanged.

Assign two distinct full blocks to each proper component, without reuse. For each grid cell the script checks a common v > z with H ≥ v⁶ and H² times each proper mass at least v raised to twelve plus its edge count. Multiplying gives M ≥ v^e. Hence the cost is at least e(v−z)² ≥ 6r(v−z)². The script verifies the price per block, even using .025 in the short interval.

This last ratio condition is on the ordinary projection. It need not survive arbitrary loss of physical vertices and is not a general physical qualification. In particular the argument does not remove the side restriction for arbitrary incident positive pools, arbitrary raw side graphs, or unrestricted large groups with many partial components.
