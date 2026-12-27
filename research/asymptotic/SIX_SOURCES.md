# Six positive sources with shared extra labels

Unreviewed extension of CLOSING_PAIRS. The new step pays for a collection of tests together. In particular one negative answer can reveal all six pair constraints at once. The unrestricted asymptotic and exact questions remain open.

## History condition and proposed bound

Use the packing statistic and conventions of CLOSING_PAIRS. Keep its previous qualification rule. Add the following alternative for an induced K₂,₃ on a set S of five individually ambiguous positions.

Choose six positive source tests, one for each of its edges after deleting all negatives known at the history being evaluated. For each source take its queried set minus labels already negative just before that test. Write U for the union of these six sets, so U consists of S and extra labels that have since tested negative. Through the last of these six tests require that **no other positive test meets U**, counting its labels after deleting then-known negatives. No restriction on negative tests is needed. Positive tests after the sixth source do not enter this rule.

For example test all six pairs with a common extra label, obtain six hits, then test the extra label alone and obtain a miss. With no earlier interfering positives this qualifies, although no pair was available before the sixth hit. Distinct extra labels, mixed overlaps and partial removal between hits are allowed.

Count large minimal pools, induced four-paths and induced K₂,₃ satisfying neither rule, with ambiguity and disjointness as before. If the maximum path sum of these packing numbers is o(n²), the proposed conclusion is T≥n−o(n) for 2d<n≤3d. No assumption on statistical independence of the algorithm's real answers is made.

## Product of the hit probabilities

First work in the ordinary projected tree. Include incoming fork edges as initial positive sources. Under the new rule the initial sources touching U are either absent or precisely one whole fork inside S. Indeed each such source must be among the six, so both endpoints are in S, and the other edge of its fork also touches U. Two disjoint forks do not fit. Let j=0 or 2 be their count and N=6−j.

Use the product law in the upper regime of DENSE_BLOCKS. At each of the N real source tests denote the conditional hit probability immediately before the answer by h_i. Then pathwise

    ∏ h_i ≥ H / F,     H=p²+p³−p⁵,

where F=1 for j=0 and F=p+(1−p)p² for j=2.

To prove it, keep the independent p-bit mass of all source requirements seen so far on U, deleting newly negative positions. Initially this is F. A source hit multiplies the mass by h_i since the past positive requirements on the remaining U positions are exactly the earlier sources. All other positive requirements so far lie entirely outside U. A miss, even a mixed one, sets the affected U positions to zero. This can only decrease the mass of the increasing requirements under the independent law. Integrating over deleted coordinates or keeping them unused gives the same mass. Stop just after the last source. Satisfying all six pairs suffices for every source, so the final mass is at least H. This proves the inequality. In particular the proof never conditions a node probability on future misses.

## Divergence available on those tests

Use z=1−s and τ=−log₂ s. Each node contributes at least 2.8(h_i−z)² bits of divergence. If the geometric mean of the h_i is at least v>z, the total contribution is at least 2.8N(v−z)² by the arithmetic mean bound and convexity.

In the short interval of SPLIT_GAP we have p>.184. Take v=.5844 for six tests and v=.62 for four. In the remainder of the range with p>.164 take .561 and .60 respectively. These follow from H increasing and H/F≥p in the fork case. For p>.164 the weights are necessarily the original s=.49046, z=.50954 since the changed range of DENSE_BLOCKS has p<.1268. Below this threshold the graph estimate needs no correction. An old qualification can always use one test with v=.89 as in CLOSING_PAIRS.

## Graph reduction and distinct charges

Give each qualifying copy either its old qualifying test or its six sources under the new rule. In both cases every edge has a source by the last designated test. The earlier argument excluding two different independent pairs joined to the same independent triple still works. Order by last designated test. An edge from the earlier pair outside the later pair to a triple vertex other than the later tested endpoint has a strictly earlier source, even in a tie. It violates the older protection rule as in CLOSING_PAIRS or the new prohibition on another positive touching U.

Consequently the same complement decomposition applies. At a charged step fix the independent pair A joined to the remaining graph B of size l≥3. Every charged ordinary test has final residual edge between A and the triple inside B, so none can be charged inside B or in a disjoint component. Incoming edges make no divergence contribution. Even when selected retrospectively these charges are distinct on each path.

Use graph rate r₁=R s^.0054 in the short interval, and R elsewhere. This is at least the previous rate, so all earlier graph bounds not requiring a charge are preserved. At l≥4 the extra factor over the assigned mass bound is at most

    (1+p) R² r₁^(−2l) (R/r₁)^(2 floor(l/3)).

This is at most s^(−.05) in the short interval by checking l=4 with the smaller rate 1.0322 and using the decreasing ratio from CLOSING_PAIRS. Elsewhere it is at most one since R⁶>1.185. At l=3 the graph B is an independent triple. There is no bare fork correction and the mass is exactly H, so p≤R s^a bounds the extra factor by

    (1+p−p³) R² / r₁⁶.

In the short interval this is at most s^(−.05), since (1+p−p³)/R⁴≤s^(−.0176) and six edges cost .0324. Outside that interval at p>.164 it is at most s^(−.018). At p≤.164 no correction is needed since R⁴≥1.164. The inequalities use p<.1842. A qualifying copy's cost is charged once per selected graph reduction, not once per source.

## Combining the estimates

Let W count the charged reductions on a path, K the expected sum of node divergences and C the signed cost of CLOSING_PAIRS. In the short interval the mass estimate is now

    E[C−t] ≤ .000032 E[G] − K/τ − .03 E[e] − .0054 E[m] + .05 E[W].

In the second inequality of CLOSING_PAIRS replace 500 by 340. Indeed the quadratic penalty coefficient in the node calculation becomes 340·2.8=952. The same maxima with denominator 4·952 and the same width bounds are below .746, checked in test_six_sources.py. Hence

    .8 E[C−t] ≤ −.054 E[t] + 340 K + 10 E[e] + 4.5 E[m].

Add .0012 times this inequality. The m coefficient cancels, .0012·.054>.000064 absorbs the negative loss since E[G]≤2E[t], and the e coefficient stays negative. Since τ<1.03, the remaining divergence coefficient in absolute value exceeds 1/1.03−.408. Even with six tests,

    (1/1.03−.408) · 2.8 · 6 · (.5844−.50954)² > .05.

The four-test and old single-test checks also pass. Thus E[C−t]≤0. Outside the short interval with p>.164 the full 1/τ times the corresponding divergence exceeds .018 per charge. With smaller p no charge is needed. Use the same tail truncation and exact-total argument as before.

## Transfer to literal histories

For the packing comparison, a literal qualification on an ordinary copy must remain available in the projection. Use the earlier proof for the old rule. For the new rule, none of the six positive sources can be paid by a permanent defective or a still hidden group. Its final residual pair consists of accessible vertices, and a redeemed group leaves a permanent witness. A pre-epoch source must therefore be covered by an incoming fork edge. Since both endpoints survive, that edge is exactly its final pair. The incoming edge itself has a literal positive source already reduced to the pair at epoch start. Under the no-other-positive condition this has to be the very same source, as the six final pairs are distinct. In particular a pre-epoch source has no padding still to remove at epoch start.

Any incoming fork edge touching the projected union has a literal source touching the original union, so it too is among the six. The six cannot all be initial. Ordinary sources retain their positions after removal of known negatives, including positions named upon release before a source test. No extra positive touching this union is introduced by projection. Hence the new rule holds in the ordinary history with the indicated initial convention. As before, evaluate qualifications before exceptional deletions and before independent restrictions. The deterministic policies only need the absence of induced four-paths after exceptional deletion. Slot accounting, the averaging step and the ambiguity argument are unchanged.

## Scope of the tests

The rational checks verify the constants and the product comparison in 13,056 finite histories using two extra labels, several deletion times and both fork choices. The checks do not certify the entire argument. The new criterion still leaves histories with interfering positives, including other requirements on the extra labels. It also leaves the minimal-pool and four-path alternatives.
