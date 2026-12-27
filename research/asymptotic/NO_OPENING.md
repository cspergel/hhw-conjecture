# A bound paid for by the distance below 3d

Local, unreviewed research draft. Dependencies are the isolated-pair proof in DRAFT §1, CHAINS §3, PACKETS §§1–5 and the final-phase proofs in GLOBAL, ODD_PATHS and FRESH_PAIRS. The argument here does not use the threshold law, the conjecture, a first exception or the matching argument for the opening.

## 1. Statement

Take any tree on d defectives among 2d<n≤3d items with worst-case depth n−1−a, where a≥1. Write Δ=3d−n. There is a literal prefix, with counters defined by the policy below, satisfying

    B★ ≥ a + (Δ+S)/2 − O(1).                                      (1)

Here S counts singleton misses during the initial reduction. There are no opening triples. B★ is the signed expression from FRESH_PAIRS §3 evaluated only in the final phase. In particular its abbreviations in §§4–6 give

    .260P₃ + .251R + .016Kₚ₂ + .204K₃ + .442K₄
       + .008L₁ + .246L₂ + .065L* ≥ a + (Δ+S)/2 − O(1).           (2)

The constant is uniform, potentially very large and not evaluated. The estimate applies to any saving tree, including a nonoptimal one. For Δ tending to infinity it requires a growing number of the listed events. For bounded Δ and a it can be vacuous. This does not replace the linear-in-d estimate on the different prefix in FRESH_PAIRS for the near-boundary jump problem.

For example, if all listed counts are bounded, then Δ and a are bounded. More generally if they are all o(d) along a sequence, then n/d tends to three and the fractional saving vanishes. The missing step is any such unconditional control of the counts.

## 2. Initial reduction

We need only the elementary dense case M(k,l)=l−1 for k<l≤2k. Induct on l. With one good the only informative tests are singletons and the adversary can require l−1 tests. Otherwise a singleton miss leaves the induction hypothesis. A larger informative first test can be required to contain a positive pair, yielding total cost at least 2+M(k−1,l−1) by isolated-pair contraction. For l≤2k−1 use induction. For l=2k use M(k−1,2k−1)≥M(k−1,2k−2)=2k−3 by fixing the extra item good. The separate one-good case covers k=1.

Start at k=d,l=n,T=0 with no constraints. Use GLOBAL's pending-pair convention throughout, with **no initial offset**. A pending pair reserves one defective, one virtual free spare and one unit of unredeemed depth credit. Its creation costs two including the real test. On a later nonforced touch choose a queried member defective, redeem the credit and release the partner, without changing T,k,l. Skip forced tests. All other initial tests use only ordinary free items after fixed goods are deleted.

While 3k>l take singleton misses and require a fresh positive pending pair in every larger test. Write Y for these pair creations. Then

    T=2Y+S,   k=d−Y,   l=n−Y−S,   3D=3k−l=Δ+S−2Y.

The reduction cannot reach l=2k. At first equality S=n−2d+Y, so contracting outstanding pairs and using the dense case gives T+2k−1=n+Y−1. This violates the budget. A pair creation increases l−2k by one and a singleton miss decreases it by one. Before a move 2k<l<3k, so k≥2 and either proposed restriction has feasible lifts with goods remaining. The pending conventions therefore apply to the comparison, even at a proposed first equality. Finiteness and multiple feasible assignments force exit.

If Δ=0 the reduction is empty. Otherwise −1≤3D≤0 on exit. The budget implies

    4Y = T+Δ−3D ≤ 3d+1,   k≥(d−1)/4.

At exit the score variables have the exact values

    C=k−l/3=D,     W=T+2k+l/3−n=(Δ+S)/2+D/2.

Thus W+λC starts at (Δ+S)/2 up to a bounded error. All remaining virtual labels are free, including spares. The stop gap is k−pl≥(1−3p)k−p, large for large d.

## 3. Final policy without an opening cap

Start the final phase of GLOBAL immediately at this exit. If D<0, follow its pre-crossing rules until D≥0. Use the path modification of ODD_PATHS and both fresh-item rules in FRESH_PAIRS §§1 and 6. All counters in these modifications start at zero. There are no triples dating from an opening, so the cap on their cancellations disappears. No removed triples have to be counted by their origin.

Make two further changes. Use D≤0 for cancellation, retaining D≤−1 for the central miss J. Also cancel before R on a test of exactly an outside endpoint y and a fresh item when D≤0 and the sole incidence of the attached triple is this ordinary dangling link xy. Miss both items, fix x defective and release the other two triple members. This consumes one z and counts no R. It removes two clauses, decreases k by one and l by three, and costs one test. Just as for the private-member version, W and C are unchanged, D rises by δ, and there is no detachment. All discarded restrictions are satisfied. The condition excludes long paths.

After the last cancellation D≤δ. The free counters can add at most four on any interval following the crossing, and the four-set counter adds less than 2/3. Since δ+4+2/3<5, the range proof after crossing is unchanged. If the last cancellation was before the crossing, start this comparison at the crossing itself, where D≤1 and the free counters start at zero. Their cumulative increase from zero is at most three. A later J instead leaves D negative, so the same upper bound holds.

Use W+λC from exit even if D never crosses zero. Before crossing, free-only misses of width at most three have nonnegative change of this quantity. The free counters after crossing have bounded loss as in GLOBAL. The corrections in ODD_PATHS and FRESH_PAIRS keep D≤5, the mean change bounded and the stopping gap between 50 and 100 at termination. The one-third payment per F₋ still applies, because we always use the combined quantity. The two kinds of cancellation have changes λδ and zero respectively. Neither reduces the score.

## 4. Uniform error at the stop

The key is to measure the terminal error against the remaining population l, which can be much smaller than n. Use the counting and packet estimates of GLOBAL §6. Their error is o(l) uniformly as l grows. In fact the exterior estimate concerns at most l bits with an absolute bounded-difference constant. Its padding loss is O(1+l^(2/3) log(l+2)). The packet error with bounded total adjustment is O(1+√h+log(h+2)). The independent exterior contributes its initial entropy and does not change the first-touch calculations. Bounded populations have bounded losses. An alternative sharper exterior proof is in LAYER.md.

Put Z=h+v+b+K+L+Q+J+R+c, counting all moves since exit. We claim

    l ≤ 800 + 50Z.                                                (3)

Indeed k−l/3 starts at least −1/3. The free counters lower it cumulatively by at most one more, as the triples only increase it or leave it fixed, and free singleton and pair counters start with misses. Other negative changes are at worst −2/3 per K,L,Q,R,cleanup and X. A cancellation contributes zero, J contributes 1/3, F₋ contributes 2/3 and X≤2J. Hence

    k−l/3 ≥ −2 − (2/3)(K+L+Q+R+c+2J).

At the stop use the upper estimate k≤100+μh+pl+3v+4b+u+2V. Since u≤3v and V≤2J,

    (1/3−p)l ≤ 102 + 6Z.

This implies (3). The argument only uses the number of live labels in constraints and the mean p elsewhere, including virtual spares.

There is slack in the original rates for R and cleanup. Each R costs at most 1/3+2λ/3+λδ<.4115 and each cleanup costs at most 1/3+2λ/3<.3895. Keep the old debits of .412 and .390 in B★ and save .0005 per event. The terminal inequality from FRESH_PAIRS §3 now gives

    T + residual height − n
       ≥ (Δ+S)/2 − B★ + .00039 Z − o(l) − O(1).

Every other term of Z already has at least this much credit. There is no loss of .023H since the combined quantity was used from the start of this phase. By (3), .00039Z−o(l) is bounded below by an absolute constant with a minus sign. Comparing with the assumed depth proves (1). The outside-endpoint and path accounting in FRESH_PAIRS §4 then gives (2) without any further asymptotic error. Bounded d can be absorbed into the constant.

One can sharpen (2). Let z₀ count outside removals in z whose link was not distinguished. Only z−z₀ can contribute to the loss of a distinguished link. Thus F₊−u★≤R+c+z−z₀, improving the signed estimate by .034z₀. In (2) one may retain the full negative terms −.260z₀−.226(z−z₀) on the left. A P₃ link later consumed by either dangling cancellation contributes exactly zero net to this version, since its own .260 is offset by −.260. This does not eliminate a link left in place at the stop.

## 5. Consequence for the asymptotic problem

The largest coefficient per single test in (2), even allowing the L* overlap, is .442. If N is the number of distinct tests counted there, then

    N ≥ (Δ+S+2a)/.884 − O(1).

Thus at n≤(3−ε)d, any saving strategy would have to encounter at least εd/.884−O(1) of those tests along this policy. This is a necessary condition. It gives neither a strategy nor a contradiction at that density. A structural way to bound or amortize these tests remains necessary.
