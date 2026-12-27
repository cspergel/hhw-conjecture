# Removing the five-vertex pattern with an extra edge

Unreviewed local extension of CYCLE_SLOTS and UNIVERSAL_VERTICES. This is a conditional asymptotic argument. All earlier policy and projection assumptions remain in force.

## Proposed result

In the packing statistic of CYCLE_SLOTS retain just minimal positive pools of size at least three, induced four-vertex paths and induced K₂,₃ in the minimal positive pair graph. Count only individually ambiguous labels. If the maximum path sum of the packing numbers is o(n²), then T≥n−o(n) for 2d<n≤3d. In particular the five-vertex graph obtained by adding one edge within the larger side of K₂,₃ is no longer required. There is no claim that the statistic is small on all trees.

## Structure after exceptional deletions

As in CYCLE_SLOTS, a connected graph without induced four-paths on at least two vertices has disconnected complement. Strip universal vertices recursively and separate connected components. In a remaining connected component with no universal vertex the complement has at least two components, each of size at least two. No three original vertices can be independent. Such vertices would lie in one complement component, and a nonedge in another would complete an induced K₂,₃.

In fact each complement component is complete bipartite. It is connected, triangle-free and has no induced four-path since the complement of a four-path is a four-path. Its own complement is therefore disconnected. There must be exactly two sides with no internal edge in the complement component, by triangle-freeness. Conversely a disjoint union of complete bipartite graphs has no induced four-path or triangle, so its complement avoids both forbidden graphs. Adding universal vertices and taking disjoint unions preserves avoidance because each forbidden graph is connected and lacks a universal vertex.

For such a remaining component on n vertices let L count missing edges. Then

    L ≤ L_n = floor((n−2)²/4)+1.

Indeed a part of size j in the complement decomposition contributes at most floor(j²/4). Merging parts until two remain cannot lower this upper bound. Moving a vertex from the smaller part to the larger, leaving at least two in each, cannot lower it either, by nondecreasing first differences.

The deterministic argument of CYCLE_SLOTS is unchanged. After auxiliary fixed vertices are removed, maximum degree two and absence of induced four-paths still give only isolated vertices, edges, forks, triangles and four-cycles.

## Changing the probability weights

Use the notation of UNIVERSAL_VERTICES §4. In the probability regime 0≤b≤1/20 set s=.485 instead of .49046. Continue to set R=(1−s)/s, x=s^a, a=3−2b, and choose p by

    F₂(p)=p+(1−p)p²=R² s^(a−b/2).

Use r₀=R here. The answer weights and the product law are both changed together. With this choice .1166<p<.1268 by the endpoint checks. Hence 1−p≤.884≤s^(1/20)≤s^b. The interval checks give p≤Rx. The initial fork normalization remains exact and the negative tail still uses p>1/9. Thus the direct reference-weight proof in BIASED_ANSWERS applies without a negative penalty. No new inventory is carried between slopes.

For 1/20<b≤2/7 retain all previous parameters, including r₀=1.0322 in the short interval of SPLIT_GAP. Here p>.1254. All intervals use r₀≥1.0322.

## Graph mass bound

As before the goal for a connected component other than a bare fork is product mass at most r₀^m s^C, with m its edges and C the plan price. A bare fork keeps its previous exact normalization.

For a connected component without a universal vertex on n≥5 labels, strengthen to a hidden clique on all n positions. This costs C=(n−1)(a−1). Its original product mass is exactly

    p^(n−2) [p²+n p(1−p)+L(1−p)²],

by counting zero, one or two good positions. The largest mass and smallest rate allowance both occur at L=L_n. At n=5,6 the test checks

    p^(n−2) [p²+n p(1−p)+L_n(1−p)²] ≤ r₀^(binom(n,2)−L_n) (x/s)^(n−1).

For n≥6 the bracket grows by a factor at most 1.6. Indeed L_(n+1)−L_n≤(n−1)/2≤.6L_n, using L₆=5 and, for n≥7, L_n≥(n−2)²/4. The edge exponent increases. The ratio of successive left sides divided by successive right sides is at most 1.6ps/x≤1.6Rs≤1.6·.515<1. At n=4 the only case is the four-cycle and its earlier plan applies.

The small connected cases with a universal vertex through size six are covered by the previous rooted trees and cycle extensions, with one extra possibility, a universal vertex over the new five-vertex component. Fix that vertex. Its child mass A is at least 3p³(1−p)² from the three missing edges. The combined mass divided by pA is at most 1+p/(3(1−p)). The five new edges suffice since r₀⁵≥R(1+p/(3(1−p))) using p<.185 and the tested constants for the original range, or R⁵≥1.151R in the changed range.

For n≥7 with a universal vertex the induction of UNIVERSAL_VERTICES applies. In the changed range r₀=R, so R⁵>1.151 suffices for every noncomplete case with at least six new edges, including bare fork children. For a complete graph the earlier estimate n(Rs)^(n−1)≤R^binom(n,2) follows already from 7·.515⁶<1 and decreasing successive terms. Every plan still costs at most am. The split-gap estimates count all non-bare edges as before.

## Why the same repair fails on plain K₂,₃

At b=2/7 even allowing arbitrary s,p in (0,1) and dropping fork normalization cannot make the following three estimates simultaneous. Put R=(1−s)/s, a=17/7 and c=.2856. The estimates are

    1−p ≤ s^c,    p ≤ R s^a,    H(p)=p²+p³−p⁵ ≤ R⁶ s^(2a).

The first is weaker than the negative bound with the .000032 allowance in SPLIT_GAP. The second is the singleton bound. The last fixes the two-vertex side and uses all six edges at the full rate.

Let P=1−s^c. The first two imply P/(1−s)≤s^(10/7). The left side decreases by concavity of the power function and the right side increases. At s=.49 we have P>.1843>(1−s)s^(10/7), so s>.49 is necessary.

On that interval H(P)s^(8/7)/(1−s)⁶ is strictly increasing. Indeed 0≤PH′(P)/H(P)≤3 by differentiation, and −sP′/P=c s^c/P≤1/(1−s) since P≥c(1−s). Thus its logarithmic derivative multiplied by s(1−s) is at least −3+(8/7)(1−s)+6s>0. At .49 the ratio already exceeds one even with .1843 substituted for P. Since p≥P and H is increasing, the third estimate fails. All three endpoint comparisons are checked by integer powers in test_no_retuning.

This excludes retuning those three simultaneous estimates. It leaves open a different terminal plan, a larger compensated loss on negatives, or a proof using aggregate slack across tests.

## Checks and scope

test_dense_blocks.py checks 5,358 price inequalities and the characterization on all 32,768 labeled six-vertex graphs. The price tests run on p intervals of width .0001. They compare right-end mass to left-end plan weight by raising to the fifth power and using x⁵=s³(F₂/R²)⁴. The extremal missing-edge counts are realizable by two complete bipartite complement components, so these mass functions are increasing. In the changed range the tests also rerun the earlier small connected plans and the singleton bound. In the original range the earlier tests still supply those checks.

The slot accounting and independent extraction of CYCLE_SLOTS are unchanged. If a packed induced K₂,₃ contains an additional minimal triple, extract that triple instead. Otherwise the restricted templates are a positive triple, an induced four-path or K₂,₃. All three remain possible. In particular the earlier failure of the two-fixed-vertex estimate for plain K₂,₃ occurs near b=2/7 where the present change does nothing.
