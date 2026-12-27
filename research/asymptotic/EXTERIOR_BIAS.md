# Several unresolved pairs and the limit of charging the six sources alone

Unreviewed extension of LIVE_PADDING. The first part permits up to five earlier live sources under a condition on the outside positive pools. The second part shows why some restriction or an additional contribution is necessary for the particular divergence argument.

## Additional history rule

Keep all earlier qualification rules. As in LIVE_PADDING, require that the six selected hits are the only positive tests meeting the five positions S through the last selected test. Inspect the history immediately before each selected test. Delete already negative labels. Every earlier selected pool consists of its eventual pair and a possibly empty set of extra labels. Call each nonempty such set a group.

At each inspection require the groups to be disjoint. Each has size one or two. Call an earlier positive pool other than a selected source a background pool. It is disjoint from S.

* No background pool touches a two-label group.
* For each singleton group consider all background pools touching it. For each such pool let m count its positions outside **all** current groups. Require m≥3 and require the sum of .836^(m−3) over those pools to be at most one.

One pool with three outside positions suffices, as do two with four extra positions beyond the first three apiece. The background pools may overlap and can change between inspections. There is no assumption that the groups are statistically independent.

Add this alternative to LIVE_PADDING, counting an induced K₂,₃ only if all the alternatives fail. The conditional conclusion remains T≥n−o(n) for 2d<n≤3d if the maximum path sum of the corresponding ambiguous packing numbers is o(n²). Nothing here bounds that sum for an unrestricted tree.

## Conditional probabilities outside S

Only p in [.164,.1842] needs a positive charge. Write q=1−p. At one inspection first condition the product law only on the background pools. In any order, reveal whether each group contains a defective. Its conditional probability of doing so lies in [p,.335] for every feasible preceding sequence of reveals.

To prove this it suffices to fix the exact bits of the other groups, then average. Two-label groups give 1−q²≤.335. For a singleton, condition first on the remaining pools avoiding it. Each pool containing it is either already satisfied or has m outside positions. Their probability of all being good is at most q^m, by the sequential lower bound p for each next bit being defective under increasing requirements. The union bound over the pools is at most q³ since q≤.836. A defective singleton meets all these requirements. A good one meets them with probability at least 1−q³. Bayes' rule gives an upper bound

    p / (p+q(1−q³)) = 1/(1+q+q²+q³) < .335.

The lower bound p follows from monotonicity. This argument takes place before imposing any selected edges.

## Integer recurrence with dependence

Use M(D) from LIVE_PADDING. Let V be the earlier edge mask and B its live submask. Under the background law delete from V the live edges whose groups contain a defective, obtaining D. Given the exterior bits, the probability that all earlier selected tests hit is M(D). Thus the direct hit probability on the next pair e, under the actual law at the node, is

    E[M(D+e)] / E[M(D)],

where both expectations use the background law. Averaging the ratios instead would generally be wrong.

To test a proposed lower bound t, start with the signed leaf values M(D+e)−t M(D). Process the groups as a binary tree. At a branch with child lower bounds K for retaining the edge and L for dropping it, take the minimum of (1−v)K+vL for v equal to either endpoint of the allowed interval. This is valid even if v is a different function of the preceding reveals at every node. A nonnegative result proves the bound.

On a p interval [a,b]/10000 use [a/10000,.335] for v. Use the left endpoint for the numerator mass and the right endpoint for the denominator mass by monotonicity. test_exterior_bias.py evaluates this sign test with integers, bisecting t in units of 10⁻⁵. If the current query has extras, its hit probability is at least t+(1−t)p. Indeed conditional on the direct pair missing, the past increasing requirements still give every extra position defective probability at least p. This does not require the current query's extras to be fresh.

Minimize the sum of (max(0,h_lower−.50954))² over all edge orders, direct or padded queries, and all choices of live edges that persist to the next inspection. This relaxes consistency and ignores any cost below the target probability. The three starting masks are empty or either type of incoming fork. The following are the certified minima in units of 10⁻¹⁰ over subintervals of width .001 in the first two rows and .0002 in the last.

| Range | Empty | Fork centered on size-two side | Fork centered on size-three side |
|---|---:|---:|---:|
| .164 to .174 | 37691874 | 504200474 | 525621941 |
| .174 to .184 | 80476253 | 603647989 | 637579589 |
| .184 to .1842 | 158905938 | 754469950 | 799633975 |

Multiply by 2.8 for divergence in bits after restoring the scale. Below .174 the exposed block charge is at most .008 since (1+p−p³)/R⁴≤s^(−.008). Above .174 outside the short interval use .018 as before. The larger joined graphs need no charge outside the short interval. The first two rows cover these respective costs with multiplier 100/103. If p≥.184 outside the short interval the last row more than suffices with that multiplier.

In the short interval reduce 340 to 310 in the second estimate of SIX_SOURCES. The quadratic penalty becomes 868 and the four node bounds are still below .746, as checked in the script. The multiplier left on divergence is at least 100/103−.0012·310. The last row then covers .025, the cost from LIVE_PADDING. All earlier certificates retain at least as much divergence. The mean, slot, averaging and graph arguments are otherwise unchanged.

Only the selected edge tests are charged. The absence of other positive tests on S gives exactly the overlap protection and incoming fork convention of LIVE_PADDING. At each inspection the projected live groups are the same as in the physical history. Incoming background edges have distinct physical sources already reduced to those pairs at epoch start. The projected background pools therefore form a subfamily of the physical residual sources, with no increase in the sum or decrease in m for a retained pool. This proves transfer in the required direction.

## Why unrestricted outside tests can remove the six-test saving

Here is a limitation of the method. With at most two live earlier sources, distinct singleton extras, and no other positive test on S, the six actual hit probabilities can approach .50954 simultaneously. This concerns conditional probabilities on a feasible path under the proof's product law. It makes no claim of a saving for an entire identification tree.

Write the sides as {0,1} and {2,3,4}. Process the three pairs incident to 0, in order of the other endpoint, then the three incident to 1. Within each row use fresh singleton extras X,Y on its first and second pairs and no extra on the third. Take hits on all three and then miss {X,Y}. The six pairs are now present. A helper of size k for X means a positive pool consisting of X and k completely fresh positions. Use disjoint helper positions everywhere. Under the background law each helper multiplies the odds for X being defective by 1/(1−q^k). Helpers for Y act independently. In particular the background probability for either extra can be raised arbitrarily close to any prescribed higher value below one by finitely many helpers. Choose k large so the log-odds step is small and repeat that step.

For a concrete finite example use these helper sizes in order, with each entry listing only the new helpers before that test.

| Row | Before first | Before second | Before third |
|---|---|---|---|
| 0 | X with 5 | X with 1 and 2, Y with 6 | None |
| 1 | X with 6 | X with 1 and 1, Y with 7 | Y with 6 |

All six probabilities lie strictly between .50 and .52 on [.184,.1842]. The script brackets the conditional ratios by endpoint masses of increasing events after substituting the previous row's miss. This is a feasible path, for instance by making 0 and 1 defective and choosing a defective in every helper's fresh set, leaving the extras good. Free untouched labels can be added to realize a prescribed density such as n=3d. After the misses the helper constraints are disjoint from S. If desired, further negative tests can remove all but one fresh witness per helper, leaving only singleton requirements outside S.

For arbitrary approximation take p=.1841, which lies in the short regime by the fork normalization checked in the script. Put z=.50954. In each row let h₁ be the direct probability for the first edge before its extra is used. The first padded hit probability varies from below .49 at background X probability p to above .6 at X probability z. Choose X to give z, then raise its background probability to .75 before the second test. Under just the first selected hit of this row and any earlier complete row, let h₂ be the direct probability for the second edge. With background Y probability p the second padded hit is below .501. Choose Y probability (z−h₂)/(1−h₂) to get z.

At these settings the third direct probability is above .53. Raising Y toward one reduces its limiting value to h₂<.39, by symmetry of the last two columns when the second hit becomes automatic. Continuity gives a setting for z. The helper odds construction approximates the increasing sequence of settings to arbitrary precision. The numerical brackets at p=.1841 are exact rational comparisons in the test. Thus the sum of the six binary divergences from z can approach zero. The previous zero in a relaxed recurrence alone did not establish this.

Any continuation requiring a fixed positive contribution on every such path must count something beyond these six divergences or change the terminal estimate. The helper hits, the two misses and the relative path probabilities remain available. No impossibility is asserted for an argument using them.
