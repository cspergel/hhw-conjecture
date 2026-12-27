# Closed groups of arbitrarily many nested blocks

Unreviewed structural research draft. The product estimate in NESTED_BLOCKS discarded a gain whenever a padding position was set good. Keeping that gain removes the group-size and survival-ratio restrictions for the closed family defined below. There is no restriction on the number of extra positions on a secondary source beyond the incidence condition below. This proof of the local payment does not use the FREE_FORKS state search.

## History condition

Read every positive query after stripping already negative positions. A primary induced K₂,₃ has six positive sources, one per edge, each equal to its final edge with arbitrary padding that has cleared by evaluation. Fix one order within each simultaneous removal. Mark the last padding position to clear on each padded primary edge. There are at most six distinct marks. Several edges can mark the same position.

Allow any finite number of additional K₂,₃ blocks with pairwise disjoint five-vertex supports disjoint from the primary support. Each secondary source is its final edge together with padding that all clears by evaluation. Each such query contains at least one position used as primary padding. If it has just one padding position, that position must be marked. Other padding can be shared without restriction. Through evaluation the only positive queries touching the union of these pools are the six designated occurrences per block. Negative tests may be mixed. Hits and removals may interleave.

The result concerns a closed collection of vertex-disjoint blocks connected through padding. It does not cover arbitrary graphs on the side positions or positive contacts outside the collection. As before, this is an additional qualification in a conditional T ≥ n − o(n) argument for 2d < n ≤ 3d. The assumption J = o(n²) on the exceptional count remains open.

## What is counted

Use the ordinary projection and ownership argument of NESTED_BLOCKS. For clarity, each pair of accessible opposite vertices retains its unique source, since it cannot have been paid by a permanent witness or still hidden group. An incoming source must already be that pair, by the uniqueness of the literal witness. All remaining projected edges have accessible endpoints. Each nonempty projected block is therefore the complete bipartite restriction to the accessible vertices. This reasoning uses the projection convention of SIX_SOURCES, before exceptional deletion. An arbitrary deletion of edges would not justify this list of shapes.

Assume the primary survives complete. Every ordinary secondary source still uses a primary extra whose own selected hit must be ordinary. If that primary source were incoming, its extra would already have cleared before the epoch. Detached incoming-only forks can be discarded. Every other projected block is connected to the primary through a positive incidence. Pay the entire incidence component once, replacing other charges there, even if several choices of primary were available. Other charged components cannot use these hits, since sharing a hit or one of its positions would join the positive incidence components. This proof charges no negative test. Outside the component the earlier width-sharing rules are unchanged.

Write p for the product parameter, q = 1−p and z = .50954. Define

    A = 1−q²,   F = p+qp²,   H = p²+p³−p⁵.

These are the masses of a single edge, a two-edge fork and a full block. Let r ≥ 1 count full blocks, b count proper components of types K₁,₁, K₁,₃ and K₂,₂, and ignore empty restrictions. The other proper components are bare forks. Each of the b components supplies .025 by NETWORK_HELPERS, or at least that much from an unused source if an edge is lost to the exceptional cover. Count only one such credit per component. Each full block needs at most one join payment. No assumption relates r, b or the number of forks.

## The removal identity

Track the independent mass of all retained requirements so far, removing newly good positions. A positive hit multiplies the mass by its conditional hit probability h. At a zero on X let M₀ and M₁ be the current requirement masses with X fixed good and defective, respectively, integrating all other unremoved positions. The old mass was qM₀+pM₁. The new one is M₀. Write

    G_X = q + p M₁/M₀ ≥ 1.

Sequentialize each mixed miss in the order used for marking. All ratios are well defined along feasible paths. With j initial forks and terminal mass M, telescoping to evaluation gives

    ∏ h = (M / Fʲ) ∏ G_X.

The h factors are ordinary positive contacts in the component. Outside positives have disjoint support. Each G is a ratio of product masses, not a new allocation of node divergence.

At each removal fix the other padding bits temporarily. The requirements on different blocks then factor. Within one block each prior hit imposes its residual edge or is already satisfied by padding. A uniform lower bound M₁ ≥ t M₀ obtained for every setting of the other padding survives integration. Thus factor comparisons can be multiplied across blocks **before** averaging, even though the padding bits need not be conditionally independent. Untargeted factors have ratio at least one.

Assign each ordinary edge of a projected bare fork or isolated edge to the last position of its padding to clear. Every such edge is secondary, so there is at least one such position. The assignment uses the sequential order within ties. Incoming-only forks have no assignment and cancel against their own initial mass.

## Three elementary gains

**Isolated edge.** At its assigned removal the edge changes from automatic when X is defective to required when X is good. The ratio M₁/M₀ on this block is 1/A.

**Bare fork.** Each arm assigned to X gives a factor at least A/F. If the other arm is enforced, the ratio is A/F. If absent or automatic the ratio is 1/A ≥ A/F. If both arms are assigned to X the joint ratio is 1/F ≥ (A/F)². These use F ≥ A².

**Primary.** At the removal of a marked X still present in the epoch, choose one primary edge xy that marked it. Its hit has occurred because the source queried X, and all its other padding has already cleared. It changes from automatic to required. Hold the other edges at their X = 0 requirements when bounding the X = 1 mass from below. This only decreases that mass, even if X activates several edges simultaneously. The ratio on the primary is at least

    1 + p q²/(2−p²) ≥ τ,      τ = 1.058.

To prove it, condition on the other padding. Of the remaining edges let a ≤ 2 be the number imposed from x to other vertices, and d ≤ 1 the number imposed from y to other vertices, naming x on the two-vertex side. On the three other vertices let W denote the event of the imposed edges away from x,y, and U,V the events that all the respective a,d neighbors are defective. Write B = Pr(WUV). The mass of the assignments excluded by requiring xy is q²B. The retained mass is

    p² Pr(W) + pq [Pr(WU) + Pr(WV)]
      ≤ B [p²/p^(a+d) + pq(p^(−d)+p^(−a))]
      ≤ B (2−p²)/p.

The inequalities follow by requiring additional defective bits in increasing events. The worst bracket is at a = 2, d = 1. Using H for the retained mass regardless of the imposed edge subset would be incorrect. In particular taking only the edges incident to x or y can be worse than imposing all five.

## A uniform bound for the extra positions

For factors tᵢ ≥ 1,

    q + p ∏ tᵢ ≥ ∏ (q+p tᵢ).

For two factors the difference is pq(t₁−1)(t₂−1). Iterate. Use this to split off each isolated edge and each fork arm assigned to an unmarked position. For a marked position keep the primary gain and all its assigned fork arms together.

Use the 16 price cells of FREE_FORKS. Index them by i = 0,…,15 starting at .169, with width .001 except for the last cell [.184,.1842]. Set

    y = .511 + .0008i for i < 15,   y = .532 for i = 15,
    c = 2y(y−z),                   v = y / (1+(y−z)/(2y)).

Normalize each ordinary hit by v. For full blocks the terminal factor per block is at least H/v⁶. For a nonempty component with j' incoming forks and e edges, normalization actually gives its terminal mass divided by v^e, times (v²/F)^j'. The last factor is at least one on the cell. Ignore wholly incoming forks as above.

For each ordinary bare fork distribute √F/v to each of its two arms. If k arms have the same marked position as last padding position, their combined normalized factor, including that removal, is at least

    f(k) = (√F/v)^k [q + p τ (A/F)^k].

For fixed p this is a positive weighted sum of two geometric sequences. By log-convexity its successive ratios are nondecreasing. The script verifies f(7) > f(6) at the lower endpoint of each cell. To see why that endpoint suffices for every k, rewrite f as

    q (√F/v)^k + p τ (A/(v√F))^k.

Both bases increase with p here. For the second base, A²/F = p(2−p)²/(1+p−p²) has positive derivative since (2−3p)(1+p−p²) > p(2−p)(1−2p) on [.169,.1842]. Also A ≥ F, so moving weight from the first base to the second cannot decrease the sum. Hence the minimum over all k and all p in a cell is bounded below by the minimum at the lower endpoint over k = 0,…,6.

Take g to be this minimum rounded down to billionths and capped at one. There are at most six marked removals. Their joint factor is at least g⁶, even if far more than six arms use them. Since r ≥ 1, the full blocks together with these removals give at least B₀^r, where

    B₀ = H g⁶/v⁶ > 1.

For every fork arm assigned to an unmarked position, use instead

    L = (√F/v)(q+p A/F).

This is also increasing by the same two-base argument. Crucially, that arm's hit had at least two padding positions by the marking condition. Its width was at least four. Thus h ≥ 1−q⁴ > y by positive association with the increasing requirements on remaining bits. The extra squared cost from this hit will cover any loss from L below one.

Each of the b other proper components gives at least

    P = min{(qA+p)/v, (p+qp³)/v³, (2p²−p⁴)/v⁴}.

The first entry uses the isolated-edge gain. All three entries increase with p. If u counts the arms assigned to unmarked positions, the resulting single comparison is

    ∏ (h/v) ≥ B₀^r L^u P^b.

The terminal product, incoming factors and removals are each used once. No padding relabeling or bound on the number of distinct unmarked positions is required.

## From the product to the required payments

For every h > 0 use

    (h−z)² ≥ c ln(h/v) + (h−y)².

Indeed subtract the final square, expand at y, and apply ln(h/y) ≤ h/y−1 and ln(y/v) ≤ y/v−1, using c(y/v−1) = (y−z)². Retain the final square on the u wide hits, and drop it elsewhere. With multiplier D = 2.88(100/103−.003), subtracting .354 inside the parentheses on the last cell as in SHARED_ZERO, the following comparisons suffice:

    D c · 2(B₀−1)/(B₀+1) > price per full block,
    (1−q⁴−y)² + c(1−1/L) > 0,
    .025 + D c(1−1/P) > 0.

Here ln x ≥ 1−1/x for x > 0 and ln x ≥ 2(x−1)/(x+1) for x ≥ 1. The first line pays every full block. The second pays for every unmarked last removal on an ordinary fork arm using its own wide hit. The third uses each nonfork credit only on its own component. Below .169 the earlier graph estimate needs no payment.

## Reproduction and limitations

Run `python -B -m unittest test_nested_clearance test_nested_blocks test_shared_zero test_network_surplus test_live_padding` from this directory. The new checks use rational arithmetic and downward-rounded square roots. The minimum margins in the three displayed comparisons exceed .001199, .000044 and .019047 respectively, in their displayed units. Tests include the 32 primary edge subsets at five probabilities, all nine fork-arm cases on a grid, and two directly enumerated 15-bit configurations with a shared removal and interacting padding.

The shared-primary test also checks all 3⁶−2⁶ = 665 strict inclusions of active edge sets at each of three probabilities. The single-edge test records equality for the three other incident edges alone, refuting the stronger trial ratio 1.099.

This replaces the earlier group-size and survival-ratio bounds for this closed family. It does not address arbitrary overlapping supports, general residual side graphs or arbitrary outside positives. The local payment no longer needs the large fork search, but its use in the global conditional argument still depends on the earlier graph, projection, accounting and averaging proofs. None of this is an independent review of those proofs.
