# Helpers for different extra positions can share a common label

Unreviewed local extension of SHARED_HELPERS and HELPER_CHARGES. The earlier rules are retained. This one permits dependencies between helpers for distinct extras.

## Additional qualification

Use an induced K₂,₃ with support S and six selected positive tests as in HELPER_CHARGES. Each selected test is its eventual edge with at most one extra position X. Extras are distinct across selected tests and negative by the evaluated history. No other positive test touches S through the time when the six hits and all removals of extras are complete. As before, omit labels already negative when reading a query.

Allow one common label R outside S and the extras. Every other hit on an extra X has the form

    {X,R} ∪ P

where P is a nonempty set of private labels. The private sets are disjoint from S, the extras, R and one another. Every positive test on R or a private label through the evaluated history must be one of these helpers. Neither R nor any private label is tested negative until strictly after the six hits and the removals are complete. There is no restriction on the order of selected hits and helpers beyond feasibility.

For instance {X,R,a} and {Y,R,b} are allowed for two different extras. On a miss removing X the first requirement becomes {R,a}. It continues to influence the second helper. Discarding it as in the private calculation would give incorrect conditional probabilities.

Add this alternative to the previous history qualifications. Count induced K₂,₃ only when none applies, along with large minimal pools and induced four-paths as before. The proposed conclusion is T≥n−o(n) for 2d<n≤3d under the new J=o(n²). The deterministic proof is unchanged.

## Reduction to one helper per extra

Use the projected product law in the upper regime. Here R denotes an item, not the numerical rate. Only p>.164 requires a charge. A helper with at least four private labels has width at least six, so it pays the full cutoff of HELPER_CHARGES. If the same X has two ordinary helpers, apply the first-intersection calculation of SHARED_HELPERS to the first two, with shared positions X and R. Before the second hit, condition on everything except X, R and the private labels of the first helper. Other constraints that involve X or R can only force the pair positive or impose no restriction on those two bits. In the latter case the first helper is their only restriction. For three private labels on the first helper its width five already pays the applicable interval cutoff. For one or two private labels, its side size including R is two or three. The second helper contains at least one additional label. The earlier bounds give a hit probability above .50954+.123, sufficient in every interval.

Thus the finite calculation only needs at most one helper per extra, with one, two or three private labels. Incoming requirements at the shared label are treated below.

## Finite calculation

test_hub.py uses the interval endpoints, squared charges, and five cutoffs of test_helper_charges.py. Each of six coordinates has one of the following codes.

| Code | Current requirements |
|---|---|
| −1 | No hit yet |
| −2 | Direct positive edge |
| 0 | Padded hit only |
| k, 1≤k≤3 | Helper only, with k private positions |
| 10+k | Both hits, extra still present |
| 20+k | Both hits, extra removed by a miss |

From an absent coordinate try the direct hit, the padded hit, or the helper first. From helper only try the padded hit. From a padded hit permit either a helper or removal. From both hits remove the extra. Removed coordinates are final. No later helper with this extra is possible under the history rule. The three initial masks are unchanged.

For a fixed bit r of R set

    u = 1 if r is defective, and 1−q^k otherwise.

Write A for the mass on all other coordinates with the current pair absent, and B with that pair direct. For helper only the mass is (p+qu)A. Both hits with extra present give pA+quB. A padded hit alone gives pA+qB. After the miss removing the extra from both hits the mass is uB. In particular the probability q of that past miss is not included in the current mass. Sum over R with weights p,q **after** combining the contributions of all six coordinates. Recursion ends with the same enumeration of 32 core assignments as in LIVE_PADDING.

For hits, bound the conditional probability by ratios of full positive-event masses at opposite interval endpoints. The mass after substituting all previous negatives is increasing in p. The code keeps one factor of 10000 per unspecialized position and compensates for newly introduced bits in the denominator. To charge a clearing miss, the numerator for the extra being defective is p times the mass with that coordinate absent, since this bit alone satisfies both local hits. All k private labels integrate freely in this numerator. Use the lower marginal endpoint and the same capped squared charge as HELPER_CHARGES. Sequential conditioning within a mixed miss updates the shared label by retaining code 20+k. Labels elsewhere in the miss have no effect on the local calculation before the end of the rule.

The state search minimizes rounded-down squared charges. Permuting rows and columns preserves each transition. All remaining costs depend only on the current codes, and a path whose rounded lower bound has reached the required cutoff needs no continuation. A target has every code −2 or at least 20. The 21 interval searches found no target below its cutoff, with 14,828 distinct canonical states summed over the intervals. A separate direct enumeration of 81 two-coordinate examples compares the joint mass to raw bit enumeration at both endpoints .164 and .1842. This checks the different orders of the two hits and the effect of retaining a shortened helper.

## Projection and charging

At a safe prefix any pre-epoch selected hit must already be a direct incoming pair by the uniqueness argument of SIX_SOURCES. In particular its extra, if any, was removed before the epoch. Discarding pre-epoch constraints does not add helpers. A surviving incoming fork on R can only be centered at R, with two private leaves. Indeed a helper whose X is still present has at least three remaining labels, while a helper whose X was removed can give an initial edge only with one private position. Private positions have no other positive source. No selected edge can contain R.

With this initial fork, until the first ordinary helper its center has defective probability at least 1/(1+pq), as its leaves are untouched and its other incident constraints can only favor a hit. Thus the first ordinary helper pays the cutoff by itself. If there is no ordinary helper the fork is independent of the selected history and can be ignored. With no such initial fork the projected helpers are a subfamily satisfying the rule above. Helpers already covered by fixed or hidden witnesses may disappear. Retained ordinary hits preserve their physical positions, and no private label can acquire a new incident positive. A helper for a pre-epoch extra that has already cleared cannot first be made in the epoch, because the rule uses only positions still present at each test.

The usual protection against two qualifying pairs on one independent triple still follows from the absence of other positive tests on S. Each charged hit has at most one use, with the earlier convention for nested copies in SHARED_HELPERS. In detail, every helper ends in a nonempty subset of R and its private labels. Any surviving pair there contains a label of positive incidence one. It cannot be a selected edge of any charged K₂,₃. Neither R nor a private position can be another reduction's extra, because that requires an incident selected hit. The only potential extra of another reduction within this helper is therefore X itself. Its selected hit is unique, since all its other positive tests are helpers. So no other reduction can use this helper or charge removal of X. Conversely a selected hit of this new rule cannot be a helper of a SHARED_HELPERS owner. That would put its entire connected support in one old side set and require the same extra on all six selected hits. These observations preserve the earlier accounting for shared misses and for nested copies. The payment thresholds and all subsequent estimates of HELPER_CHARGES apply unchanged.

## Remaining limitations

This covers a single shared position with disjoint private sets. It does not allow arbitrary networks of shared positions, removal of private positions during the calculation, or arbitrary positive tests on S. The original large-pool and induced-path cases remain open. The finite search and direct enumeration check only local statements.
