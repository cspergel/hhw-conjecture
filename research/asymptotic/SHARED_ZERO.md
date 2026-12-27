# A shared side position that later clears

Local research draft, unreviewed. This extends MULTI_FOUR in one direction. It allows some four-item helpers to share positions that later test negative. The new argument uses an ordinary hit after a removal and the last removals for two singleton requirements. It does not require a larger state search.

## History rule

Keep the six selected sources on S, their distinct optional extras, the timing restriction on S, the isolation of the helper family, and the raw side graph exclusion from SIDE_RESIDUALS. Keep all its alternatives and those of REVERSE_FOUR and MULTI_FOUR. Add this alternative separately for each four-item helper H.

* H reduces to a singleton at evaluation.
* Write H = {D} ∪ T with |T| = 3. The position D tests negative after H and by evaluation. It can be an extra or a side position.
* Through the miss removing D, the only positive query meeting T is H. As usual, strip previously negative positions at each query.

There is no restriction here on other permitted positive contacts of D. Other positions may clear before D or in the same miss. The identity of D can depend on the history. Examples with a shared negative R include

1. {X,R,A,L} hits, X clears, then {Y,R,B} hits, with A,R,Y eventually clearing. Use D = X. The selected hit of X may come before or after H provided it precedes removal of X.
2. {Y,R,B} hits, then {X,R,A,L} hits, R clears, then the selected test using X hits. Use D = R and clear A,X,Y by evaluation.
3. {X,Y,R,L} hits, X clears, and only later do Y and R occur in other positive tests. Use D = X. In particular the other helper on R need not use X or Y.

The examples describe local subsequences subject to the other conditions. The rule allows several such helpers and does not require a uniform choice between the old and new alternatives. As before, the proposed global conclusion T ≥ n − o(n) for 2d < n ≤ 3d is conditional on J = o(n²) with the expanded qualification. Here T in the history rule denotes a local three-element set, not the test count.

## The local payment

Work in the ordinary projection, with incoming fork edges counted as initial requirements. Use z = .50954, q = 1−p, and p > .164. First take the earlier unused-source or side-component payment if available. In particular two singleton sources cannot have the same survivor, nor can another retained source contain that survivor. Otherwise there is an unused source. The survivor of each retained singleton requirement is therefore private in the projected history. Also take the earlier immediate payments for any retained hit of width at least five or a four-item helper following its protected selected hit as in SIDE_RESIDUALS.

Suppose a retained ordinary H needs the new rule because some clearing side position R of H also occurs in another retained source F. The justification for reducing to this case is below. Its hit probability is at least

    a = 1−q⁴.

After D clears, the nonempty remainder of T forms an isolated positive requirement of size at most three until its next positive contact. Indeed every prior constraint other than H avoids those positions. Conditioning all known zeros, including D, leaves a product mass on this remainder restricted by its OR, times a factor on the other labels. Contacts on D can change that other factor but cannot link it to the remainder after D is set to zero.

There must be a subsequent ordinary positive contact. If D is a side position, at least one extra is in T. Its selected hit could not occur through the miss on D and must occur before that extra clears. If D is an extra and another extra lies in T, the same reasoning applies. In the remaining case R lies in T and F must be later than the miss on D. In particular F cannot then be an initial edge.

Take the first such contact. It is either a helper or a selected hit. If it has width at least three, a touched position of the remainder has marginal at least p/(1−q³) = 1/(1+q+q²). Conditional on it being good when feasible, the remaining positive constraints are increasing. The chance the other tested positions are all good is at most q². Thus the contact hit probability is at least

    b = 1−q²(1−1/(1+q+q²)).

For a width-two contact, the only possibility is a helper {Y,L'} with Y an extra and L' a surviving side label. If L' belongs to H there is an unused source. Otherwise Y belongs to T. Its selected hit is still pending, and L' is private by the singleton argument. Its selected triple alone has hit probability at least 1−q²(1−1/(2−p)) > z+.123 as in CLEARING_HUBS. This suffices by itself.

## Two final removals

The other source F containing R also ends in a singleton in the remaining case. An incoming edge containing R leaves its other endpoint. An ordinary helper contains an extra as well as R, both clearing, so width at most three leaves at most one survivor. At width four the new alternative requires a singleton. The older private alternatives cannot give a two-survivor pair here since the clearing side position R is shared. In MULTI_FOUR the two-extra case sharing R already loses three positions. The remaining older four-item cases either leave at least three survivors or have the protected-hit payment taken above. Feasibility rules out an empty residual.

Within each miss, order the relevant zeros sequentially as in HELPER_CHARGES. For each of H,F, just before its last removal it is a pair on the removed position and its private survivor. The removed position has marginal at least 1/(2−p). To see this, condition on everything outside the pair. Other requirements either force the position defective or leave only the positive pair. Set

    w = (1/(2−p)−z)².

If the last positions are distinct, reserve w on each, including if they occur in one miss. If they coincide, the position has two private leaves. Its marginal is at least 1/(1+pq), so its one capped payment .006 exceeds 2w. This avoids assigning two charges to one position. Other removals need no charge here. Thus the total squared charge from the two hits and removals is at least

    L(p) = (a−z)² + (b−z)² + 2w.

Both hit bounds exceed z throughout the range, and each term is increasing in p. These are bounds on the probabilities given the past at the respective nodes. The allocation can use later history, but the node probabilities are never conditioned on future answers.

## Divergence constants

The earlier rounded comparison with 2.8 and 310 would give less than .025 at p = .184 using L alone. Use the same binary divergence in bits as SPLIT_GAP. Its second derivative is at least 4/ln 2, so it dominates 2.88 times the squared deviation by integration. The test bounds ln 2 above by twice the first two terms of atanh(1/3) plus a geometric bound on the tail.

In the short interval replace 310 by 295 in the second estimate of EXTERIOR_BIAS. This requires rechecking the node maxima, since the new quadratic coefficient B = 295·2.88 = 849.6 is smaller than 868. With A = 2.465 the two unconstrained bounds are

    2−Az+A²/(4B),
    3−Az−24(z−.4571)+(A+24)²/(4B).

For k = 4,5,6,7 use h = 1−.816^k and check u−Ah−B(h−z)², with u = k below seven and u = 4+24·.816 at seven. The last comparison covers all larger widths by monotonicity. Each bound is strictly below .746. These are exactly the old node estimates with the new coefficient. No other term in the second estimate changes.

The width-sharing proof in HELPER_CHARGES now bounds expected allocated squared charge by 1.003 K/2.88. For a coefficient c ≤ 1 before sharing, (c−.003)·1.003 ≤ c. Thus the effective multipliers on L give

    2.88(100/103−.003)L(.164) > .019503 > .018,
    2.88(100/103−.003−.0012·295)L(.184) > .025156 > .025.

Use the second bound in the short interval, and the first outside it. The graph prices are unchanged. Older payments have at least their former divergence allowance. There is no new payment at p ≤ .164.

## Projection and reuse

An incoming positive shortened to a pair is handled as an initial edge by SIDE_RESIDUALS. Only retained ordinary four-item helpers require the new calculation. Their positions survive projection at the time of testing. The literal no-contact condition passes to the projection because every incoming edge has a literal pair witness and dropped positives cannot create an incidence. A miss clearing a position of a retained ordinary helper is represented on the ordinary accessible positions. In particular a remaining extra in T cannot already have its selected hit among the incoming edges.

If none of the retained new four-item helpers shares a clearing side position with another retained source, their side positions are private after the unused-source test, and MULTI_FOUR applies. Otherwise choose just one such H and one F. The first subsequent hit might be F itself. Count that hit once. The last-removal charges are on negative outcomes and do not repeat any hit. The side isolation and raw subgraph exclusion still preclude a selected edge from lying in this side family. Thus the distinctness argument of SIDE_RESIDUALS applies to all selected hits, helper hits and clearing positions used here. For mixed misses the earlier width comparison can put the local preceding zeros first. No reserve on another helper is taken for this same reduction.

## Checks and limits

Run `python -B -m unittest test_shared_zero test_exterior_bias test_six_sources test_helper_charges`. The new tests check the rational inequalities, enumerate 1,681 ordered pairs of last-removal sets (447 coincident), and check 96 small conditional laws after D clears, including outside constraints that had contained D. The general proof and inherited global argument remain unreviewed.

The rule does not cover arbitrary interleaving. For example, if {X,R,A,L} is followed by a hit on R and another on X before any of its four positions clears, no choice of D isolates the other three through the first removal. This argument also leaves the raw side graph restriction, early outside contacts, large minimal pools and induced four-paths unresolved.
