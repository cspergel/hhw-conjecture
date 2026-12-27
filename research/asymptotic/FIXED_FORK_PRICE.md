# A fixed price for two-leaf stars under arbitrary slope changes

Unreviewed local research draft. Uses BEYOND_PAIRS for pending pairs and FORK_CREDIT for the middle-policy handoff. All slopes in the main result lie in [.70,.76]. This is a segment estimate. It does not replace the global bound in STAR_CENTERS.

## Result

Use ordinary blocks of at most L queries. At the start of each one choose any slope u in the interval, based on the history. Put a=1+2u, b=1−u and λ=log₂(8/7). Let c and h count disjoint two-leaf and three-leaf stars carried into a block, with primes for the output counts. A star is a center joined to its leaves by required positive pairs. Its center is reserved for counting purposes only. Earlier pending pairs use separate hidden slots as in BEYOND_PAIRS.

Write t for ordinary tests, P for newly booked pending pairs, G for newly negative labels, D for the net increase in fixed or reserved defectives, r for the number of exceptional witnesses defined below, and B for the number of stars with at least four leaves fixed at exit. There is a feasible selected path with the following bound summed over a segment of M blocks, using the reserves below. Subscripts 0 and M denote the initial and final inventories. Let A count newly fixed defectives over the segment, excluding pending redemptions.

    Σ(t+P) ≥ Σ(aD+bG) + λ(c₀−c_M) + .035(h₀−h_M)
             − .007 A − .006 ΣB − 3Σr − M.                    (1)

Here ΣB≤A, and A≤d in an exact-count tree. Thus the two small error terms together cost at most .013 per newly fixed defective. If there are no three-leaf or larger stars at any checkpoint including the input, both terms can be omitted entirely. A fork present for a thousand blocks incurs no repeated price. The final inventory deductions must still be paid. The left side equals actual ordinary tests plus bookings. To convert to actual path length add the initial outstanding pair count and subtract the final outstanding pair count, allowing additional skipped queries.

## Choosing the product measure

For x=2^(−a), let p solve

    F₂(p)=p+(1−p)p²=(8/7)x.                                   (2)

For j≥2 write Fⱼ=p+(1−p)p^j. Put q=1−p. The increasing polynomial F₂ has a unique solution in (.174,.188) throughout the interval by endpoint comparisons. We have p≤x since x(1−x)≥1/7 throughout the range of x, so F₂(x)≥(8/7)x. Also q≤2^(−b). To check the latter set y=2^(−b), so x=1/(8y²). Then 8y²F₂(1−y) decreases for y>.8, as both y²(1−y) and y³(1−y)² do. At u=.70, 1−y<.18775 and F₂(.18775)<(8/7)2^(−2.4).

The price of an input or output two-leaf star is now exactly λ for every u. Moreover

    .028 < γ(u)=log₂(F₃/x) < .035,    log₂(Fⱼ/x)<.006 for j≥4.

Indeed Fⱼ/x=(8/7)(1+qp^(j−1))/(1+qp). The ratios for j=3,4 decrease on [.174,.188]. The numerator derivative before multiplying by 8/7 is at most 2p or 3p² respectively, and the denominator derivative is 1−2p. Thus even after multiplying by the denominator (<1.2), the former is smaller. Check endpoints by rational powers as in test_fixed_fork_price.py. Larger j only decrease the numerator.

## Endpoint certificate

Apply all new negatives to the incoming stars and ordinary positives. Take the union F of singleton labels, discard pools meeting F, duplicates and proper supersets. In the remaining family choose a minimum label set R hitting each pool of size at least three, each triangle and each three-edge simple path in the pair graph. Hit the vertex union of each configuration. Let r=|R|. Remove all sets meeting R. The remaining graph has no cycle or path of length three, hence is a union of stars and single edges. Isolated labels impose nothing.

Fix F and R defective. Fix the centers of stars with at least four leaves defective. Keep stars with two or three leaves as constraints, and book each single edge as a pending pair. No orientation of a retained star has been fixed. Put f=|F|. Then

    D=f+r+B+c′+h′+P−c−h.

This is nonnegative since choosing all output centers and one witness per pending pair in addition to the permanent fixings covers the input stars, which were disjoint. This certificate continues to imply every old answer. Input and output stars may use the same labels or intersect differently.

For each output endpoint the probability of the corresponding ordinary transcript, under independent bits conditioned on the input stars, is at most

    p^f q^G (2p)^P F₂^(c′−c) F₃^(h′−h) ∏_{large stars} Fⱼ.

The numerator uses only disjoint necessary events. In particular it does not require R or any chosen large-star center to be defective. The denominator is the exact mass of the starting requirements. The argument works even if some output edges were already present at the input.

By the prefix-code inequality some transcript of length t has probability at least 2^(−t−1) among those with G≤20L. Indeed for any specified G negatives the conditional probability is at most q^G by monotonicity of the input requirements, and the omitted mass is at most 2^L(.826)^(20L)<1/2. This gives

    t+P ≥ aD+bG + λ(c−c′) + γ(u)(h−h′) − .006B − 3r − 1.

For unrestricted complete blocks one may omit the tail cutoff and the one-unit loss.

## Why the three-leaf correction does not accumulate per block

An input three-leaf star with no newly fixed defective among its four vertices must retain all three original edges. A negative endpoint would force the opposite endpoint defective. A singleton, an R deletion or a larger-star center removing an edge would also give a fixed defective on that edge. A pair can only cease to be minimal through such a singleton. Hence the three edges are present and their common center must still be the center of an output three-leaf star, since a larger star would have had its center fixed. Distinct surviving stars give distinct output centers.

Thus (h−h′)₊≤f+r+B, by disjointness. For either sign of the difference,

    γ(u)(h−h′) ≥ .035(h−h′) − .007(f+r+B).

Summing proves (1), with A=Σ(f+r+B). No restriction on the order or number of slope changes was used.

## Exact-count reserves independent of the fork inventory

After pending-pair contraction let N denote the remaining population including every vertex of the retained stars and one virtual free slot per pending pair. The actual defective count on these positions is k+c+h. Write g=N−k−c−h. It suffices to start each block with k,g≥44L. The number of input stars need not be bounded by L.

For a consistent prefix with G≤20L, choose the center of each input star unless negative, in which case use all its leaves, costing at most two extra defectives per such center. Add a witness for each ordinary positive. This costs at most c+h+2G+L. There are enough slots to fill to the prescribed count outside the negatives. In fact there is slack on both sides, precluding an early identification leaf or missing branch. Virtual slots lift by the pending-pair convention. For the chosen certificate r≤L since one label from each new residual positive suffices to leave a subgraph of the original star forest. In that forest there are no forbidden configurations. After deleting R, the minimum cover of the remaining star forest costs at most the above witness budget minus f, because F is mandatory and absent from the forest. Thus D≤2G+L+r≤42L and the certificate itself extends. The next block requires a fresh check of the reserve condition.

## Handoff and limits

Since λ<.193<.2, the middle policy of FORK_CREDIT at u=.70 can pay λ per inherited two-leaf star discharged under its hypotheses. This includes a return from arbitrary higher slopes in the interval. It does not justify dropping untouched stars, any outstanding three-leaf inventory, or the tail of the exact-count tree. The weighted sum Σ(aD+bG) is not automatically the total population. In particular (1) does not prove a new unconditional asymptotic cutoff or settle strict HHW.
