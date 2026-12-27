# Exact layers near the conditional mean

Local unreviewed lemma. This gives a sharper exterior estimate for GLOBAL §6. NO_OPENING does not require this sharpening.

Let m independent bits of fixed parameter 0<p<1 be conditioned to satisfy positive OR clauses of sizes two through four, each bit in at most two clauses. Let X be their sum and let t be an integer within a fixed distance B of its conditional mean. For all sufficiently large m,

    Pr(X=t | all clauses hit) ≥ c(p,B)/√m.

The exponent is sharp even for unconstrained bits. The hypotheses exclude singleton clauses. With all bits forced, a nearby layer can be empty.

## Proof

Work in the conditional law. For each potential pivot choose one other bit as witness in each incident clause. Let the support consist of the pivot and its at most two witnesses. Each label lies in at most seven supports, its own and those of up to six clause neighbors. Greedily choose disjoint supports. Each choice removes at most 21 candidates, so at least m/21 pivots are selected.

To ensure **no two selected pivots share a clause**, thin this list once more. Each pivot has at most six clause neighbors, so an independent sublist has size at least m/147. Keep this sublist. All its chosen witnesses are nonpivots.

Expose all nonpivots. The pivot bits are now independently either forced one or free Bernoulli(p), since no clause contains two pivots. Let F be the number free. Each pivot is free if all its witnesses are one. In the conditioned law the probability of any next bit being one given arbitrary previously exposed values is at least p. Indeed the remaining satisfaction event is increasing, so fixing this bit one makes it at least as likely as fixing it zero. Exposing the distinct witnesses first, with independent uniform random draws for the conditional bits, therefore dominates independent Bernoulli(p) witnesses coordinatewise. The supports are disjoint. It follows that F dominates a binomial with the number of selected pivots as trials and success probability p². In particular F≥p²m/294 with probability tending to one, by the binomial variance bound.

Write M for the conditional mean of X given the nonpivots. By CHAINS §3 and total variance, Var(M)≤Var(X)≤m. Thus with probability at least one half for large m we have both F≥p²m/294 and |M−E X|≤2√m. On any such exposure X is a fixed integer plus Binomial(F,p). Its target differs from its mean by at most 2√m+B, hence at most a constant times √F. For fixed p this is inside the support for large m and has probability at least c₁/√F by Stirling's inequalities. Explicitly, the binomial mass at j with j/F bounded away from zero and one is bounded below by a constant times exp(−F D(j/F || p))/√F, where D is binary relative entropy in natural units. Its exponent is bounded since the relative entropy vanishes to second order at p and |j/F−p|=O(1/√F). Average over these exposures and use F≤m. This proves the claim.

If E denotes the exterior event before conditioning, all satisfying assignments of weight t have identical product mass p^t(1−p)^(m−t). Therefore their log₂ count is at least

    −t log₂ p − (m−t) log₂(1−p) + log₂ Pr(E) − (1/2)log₂ m − O(1).

The minimum m allowed can depend on p and B. Small exterior populations in the original application use an attainable layer at or above the mean by upward closure, with bounded loss.
