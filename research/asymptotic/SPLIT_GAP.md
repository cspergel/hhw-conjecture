# Removing the proportional error by accounting for the actual answer probabilities

Local research draft, unreviewed. This replaces the upper probability step of BIASED_ANSWERS in the short interval 571/2000≤b≤2/7. It relies on the earlier deterministic policies, in particular CHAIN_PRICES, for other slopes. The new local probability calculation does not need any sparsity assumption.

## Conditional conclusion

With J as in AVERAGED_CONFIGURATIONS, if J=o(n²) and 2d<n≤3d, the proposed bound is

    T ≥ n − o(n).

Here J is the maximum over actual paths of the sum, over their post-test histories, of the maximum packing of individually ambiguous configurations at that history. A configuration is an inclusion-minimal positive pool of size at least three, a triangle of positive pairs or a three-edge simple path of positive pairs, after deleting negative labels and minimizing. Disjointness is on labels. This bound is about a class of trees. It does not settle exact optimality or exclude linear savings for unrestricted trees.

## Setup and selection goal

Use the checkpoint rule in HALF_PRICE and notation of BIASED_ANSWERS. Set z=.50954, s=1−z, R=z/s, τ=−log₂ s, a=3−2b. Choose independent defective probability p by

    F₂=p+(1−p)p²=R² s^(a−b/2),      q=1−p.

Condition the initial bits on the c disjoint incoming forks. Pending virtual slots are ordinary free bits until their physical names are supplied. Use the resulting probability law on a finite projected ordinary tree of depth at most M. Terminate on any missing branch or identification leaf as in the earlier projection. Do not discard the negative tail yet. All variables below, including the terminal certificate, are defined even on transcripts not extendible to the exact total. Zero-probability nodes can be ignored.

At a leaf let t,i denote the ordinary length and hits. Write G for newly negative labels, f for forced singletons after removing negatives, r for the exceptional cover size, P for single edges in the remaining star forest, B for stars with at least three leaves, c′ for two-leaf stars and Δ=c′−c. The exceptional cover meets all large minimal pools, triangles and three-edge paths. Define

    e=i−f−P−2Δ−3B ≥ 0,
    C=af+(a−1)P+(a−b/2)Δ+aB+bG,
    U=G+f+2P+3Δ+4B.

The source count e≥0 is proved in BIASED_ANSWERS. As D=f+P+Δ+B+r, the target is some admissible leaf with C≤t+1. We will first prove E[C−t]≤0.

## 1. Surplus from biased answers

Write h for the conditional hit probability at a node. Define

    K=E Σ_nodes on the path [h log₂(h/z)+(1−h) log₂((1−h)/s)].

This is also E log₂(probability of transcript / (s^t R^i)), by expanding each path probability into its conditional factors. The terminal mass bound of BIASED_ANSWERS applies to every leaf. Keep the extra factors on single edges and larger stars, and keep the excess hit count e. In the short interval

    .184 < p < .1842,    q ≤ s^(b−.000032),    p ≤ R s^a,
    2p−p² ≤ s^.03 R s^(a−1),    F₃ ≤ s^.03 R³ s^a,    R≥s^(−.03).

Consequently

    E[C−t] ≤ .000032 E[G] − K/τ − .03 E[e+P+B].                 (1)

All endpoint comparisons are detailed in the checks below. For b≤571/2000 the previous negative estimate already gives q≤s^b, since ln q−b ln s is increasing and q<s^b at that endpoint. Thus only the short interval needs this proof.

## 2. How many labels are needed at a leaf?

Use conditional expectations of the total defective count before and after the ordinary tree. A fork has mean number of defectives

    μ=(p(1+2p)+2qp²)/F₂.

Let g=μ/p−3 and g₁=q/p. Relative to independent bits the c initial forks contribute p g c extra defectives in expectation. At a leaf the negative labels cost pG, singletons contribute q f and the output forks add p g c′. Every additional requirement after imposing these disjoint events is increasing on the remaining bits. For the fork contribution this last assertion needs care: a product measure conditioned on a positive fork need not be positively associated. The next paragraph supplies the relevant bound with an explicit correction.

After choosing distinct sources for singletons, matching and three edges per large star, and two per output fork, at most e additional sources remain. Nonfork residual labels have conditional marginal at least p by monotonicity, since conditioning on all other bits leaves either the original Bernoulli bit or a forced one.

For an output fork, condition on all other labels. If the center-alone configuration is excluded, the conditional count is at least two, above μ. If it is allowed, every configuration containing the center is allowed. With the leaves-only configuration also allowed the mean is μ. Otherwise a negative contribution to the mean is possible. In this last case the deficit is (2−μ) times the excluded leaves-only mass divided by the allowed mass. Thus it equals (2−μ)p/q times the conditional probability of the center-alone configuration. The ratio p/q compares the two configurations before the extra restriction.

In the last case, whenever the center alone is present, changing to leaves only violates an extra source positive. That source has the center as its unique defective. It cannot be charged by another fork in this same assignment. Summing these probabilities by expectation bounds the total deficit by (2−μ)p e/q ≤ 2p e. Consequently

    E[G] ≥ E[g₁ f + g Δ − 2e].                                (2)

All incoming and outgoing mean comparisons are at fixed p. The argument does not presume independence at the leaf.

Set D₀=.8 and A=(3+g−D₀(a−b/2+bg))/2. Then 2.465≤A≤2.471 and

    E[U] ≥ A E[i]+.8 E[C]−10 E[e+P+B].                         (3)

Indeed substitute i=e+f+P+2Δ+3B in U−Ai−.8C and apply (2) to the positive coefficient 1−.8b of G. The Δ coefficient cancels exactly, even if Δ is negative. The f coefficient is 1+(1−.8b)g₁−A−.8a≥0. The remaining coefficients are at least −10.

## 3. How many labels can the queries introduce?

At a node remove labels in earlier negative tests. Let k be the remaining width. Call a test short if k≤6. Track all labels in the initial forks and all labels at their first appearance in a short test, regardless of the answer. A fresh triple means a width-three test with no already tracked label.

Pathwise, U is at most the total number of newly tracked labels, plus k per long miss and two per long hit. To see this, count the G negatives, f singletons, matching vertices, fork vertices and four vertices per larger star, and subtract 3c. All counted labels outside the initial forks and short tests are either in a long miss or in a singleton or pair coming from a long hit. In particular a huge positive pool is charged only for the one or two labels of its final residual source. The initial labels are subtracted even if they are no longer needed.

The conditional law of the remaining labels is independent p-bits restricted by positive clauses. It dominates independent bits coordinatewise by sequential coupling: in any order every next conditional probability of one is at least p given a feasible prefix. Therefore h≥1−q^k and E[G]≤2 E[t], because kq^k≤2 for q≤.816 (the maximum over integer k is at 4 or 5).

For a fresh triple with h₀=1−q³, the same coupling gives

    h−h₀ ≤ Σ_{x in triple} (Pr(x defective | history)−p).

For any label x the marginal excess equals q times the conditional probability that x is defective and switching x alone to good violates a previous requirement. This follows by conditioning on the other labels. On a fresh triple such a requirement can only be a previous long hit, and x is its unique defective. Along an actual product assignment no long hit can be used twice: a unique defective is unique in the fixed assignment and is newly tracked only once. Consequently

    E Σ_fresh triples (h−h₀) ≤ q E[number of long hits].         (4)

## 4. A split that supplies too little information incurs a cost

At each node use the following upper charge L on newly counted labels, transferring the allowance from (4).

* At k≤3 outside a fresh triple take L=2.
* At a fresh triple take L=3−24(h−h₀).
* At 4≤k≤6 take L=k.
* At k≥7 take L=k(1−h)+2h+24qh.

The preceding counting gives E[U]≤E Σ L. For every case,

    L − A h ≤ .755 + 500 KL₂(h || z).                          (5)

Here KL₂ is the binary divergence in bits from §1. Its second derivative is at least 4/ln 2, so KL₂≥2.8(h−z)² by integration. For the first two cases maximize the resulting concave quadratic over all real h, using h₀≤.4571 and A≥2.465. For the other cases h≥1−.816^k>z and the quadratic penalty is increasing. For k≥7 use L≤2+2+24(.816). The exact margins are checked separately. Combining (3) and (5),

    .8 E[C−t] ≤ −.045 E[t] + 500K + 10 E[e+P+B].                (6)

Add .0017 times (6) to (1). Since τ<1.1, .85<1/τ, .017<.03, and .0017·.045>.000064, we obtain E[C−t]≤0.

## 5. The exact total and the global bound

In the global construction use the ordinary epoch cutoff M=2L from AVERAGED_CONFIGURATIONS, with L growing linearly in n for each fixed putative saving. The probability that G>20M is bounded by 2^M(8/9)^(20M) as before. The random variable C−t is bounded below by −4n for M≤n since c≤n and t≤M. For sufficiently large n the excluded tail has mass below 1/(4n+1). Hence some safe transcript has C−t≤1. Otherwise its positive contribution alone would force positive expectation. The count reserves in HALF_PRICE ensure this transcript is feasible with the exact total, including when a branch missing in the original tree was used as a stopping point in the unrestricted analysis: a safe transcript cannot terminate at a missing branch.

The linear error in G can thus be removed everywhere in AVERAGED_CONFIGURATIONS. For each fixed ε>0 an εn saving requires a single path with linearly many histories each having linearly many disjoint bounded-size configurations on individually ambiguous labels. In particular this contradicts J=o(n²). For smaller b use BIASED_ANSWERS with no negative-label penalty as stated above. For u≤5/7 use the deterministic policies of HALF_PRICE.

This proof does not show that J=o(n²) for optimal trees and does not give an additive bound of one test. The finite checks in test_split_gap.py verify arithmetic and small cases, not the general argument.
