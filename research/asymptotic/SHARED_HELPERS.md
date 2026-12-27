# Arbitrary overlaps among helpers of one extra position

Unreviewed local extension of HELPER_CHARGES. The new step is a structural reduction. It uses the earlier private-helper certificate unchanged when no overlaps occur.

## Additional history rule

Use the six selected positive tests on an induced K₂,₃ with support S as in HELPER_CHARGES. Each selected test contains its eventual pair and optionally one extra X, distinct between tests. Here and throughout, omit positions already known negative when a test is made. All extras have been removed by negative tests by the evaluated history. Until the six hits and all those removals are complete, no other positive test may touch S.

For each X designate a set P_X of side positions outside S and all extras. These sets are disjoint for different X. Every positive test other than the selected one touching X, and every positive test touching P_X, must consist of X and a nonempty subset of P_X. Call it a helper of X. Apply this restriction through the evaluated history. Each side position used by a helper remains untested by misses until strictly after X is removed. Within P_X allow arbitrary reuse and overlap, including repetitions and containments. No bound on the number of helpers is imposed.

For example the two helpers {X,a,b} and {X,b,c} are permitted. Even a whole second K₂,₃ of helper pairs padded by X is allowed. Different extras sharing side positions are outside this rule.

Keep the previous qualifications and add this one. In the statistic of HELPER_CHARGES only count induced K₂,₃ copies failing every rule. The proposed conclusion remains T≥n−o(n) under J=o(n²) for 2d<n≤3d. All claims below concern the upper probability epochs. Lower deterministic epochs and the other obstruction types are unchanged.

## First overlap

Work first in the projected tree. Use p>.164 and z=.50954 as in HELPER_CHARGES. Until the first repeated side position, different ordinary helpers of a given X have disjoint side sets. If none repeat in any family, the earlier certificate applies. Otherwise consider a later helper meeting an earlier one at Y, at the first such repetition in its family. Let k be the number of side positions in the earlier helper. Deal separately below with incoming forks.

For k≥4 the earlier test alone hits with conditional probability at least 1−(1−p)⁵ by monotonicity. Its squared distance above z exceeds the applicable cutoff in every row of HELPER_CHARGES. This uses the left endpoints .164, .169, .174, .176, .184 and respective cutoffs .0004, .003, .0037, .0067, .015.

For k≤3 the k side positions have no other constraints before the repetition. Condition on all remaining positions except X and those k. The other positives either force X or impose nothing on it. Thus, writing q=1−p, the conditional probability of a hit on {X,Y} is at least

    (1−q²)/(1−q^(k+1)).

At k=1 this is one. At k=2 it is 1/(1+q²/(1+q)), above z+.123. At k=3 it is 1/(1+q²). If the later helper includes another side position, then conditional on X,Y good that position has defective probability at least p by monotonicity. The later hit therefore has probability at least 1−q(1−1/(1+q²)), also above z+.123. These bounds are taken under the past law, before the later test. Since .123²>.015 the later hit then suffices by itself.

It remains to consider k=3 and a later helper exactly {X,Y}. The earlier positive contains this pair. At evaluation X is good, so Y remains positive as a singleton. The earlier source cannot be needed for a minimal pair or for a different singleton, and the later test supplies Y. Reserve the earlier source as unused. This works even if the earlier residual has itself become a singleton.

The unused-source allowance is enough to pay a whole graph reduction. Indeed R≥s^(−.05) by exact comparison. In the mass bound keep the full .05 per unused source in place of .03. This follows from the factor R^(−e) in the ratio to the reference mass, with no change in the graph estimates. In the short interval the second inequality spends at most .0012·10=.012 per unused source, leaving .038>.025. Elsewhere the full .05 is available. For simultaneous uses, reserve just one such earlier source per reduction, keeping its later witness. The distinctness argument below ensures that these choices do not consume one another.

## Who can spend a helper hit?

The recursive graph reduction still chooses a qualifying copy at a join and removes its two-vertex side. The absence of other positives on S through the last selected hit gives the same protection against two different qualifying pairs joined to the same triple as in SIX_SOURCES. Every selected edge used for payment by a reduction has one endpoint on the removed side. Hence different reductions cannot claim the same selected edge. Use the new rule also for copies using the old private-helper rule, which is its disjoint special case.

For a reduction using this rule, any residual pair touching P_X must come from a helper of X and lie entirely in P_X. Consequently any connected copy of K₂,₃ meeting P_X lies entirely there. Every one of its six edge sources then contained X. No other reduction using this new rule can have its support there, since its six selected hits would have to use the **same** extra X. In particular:

* Two reductions using this rule cannot give the same extra X to different selected tests. The second test would be a helper of the first, placing its support inside P_X. Nor can they use the same selected test, by the edge argument.
* A helper cannot serve two different such reductions using different extras. If its second extra Y belongs to P_X, then the selected hit using Y must contain X as well. Both are eventually negative, contrary to the one-extra condition.
* A helper cannot be a selected test of another reduction using this rule. Helpers from different reductions are therefore distinct, including the two tests used in a containment payment. Clearing misses are shared by position exactly as in HELPER_CHARGES.

The remaining potential conflict is with older rules that can use a selected hit from a helper family. The next estimate pays for all such conflicts together.

## Nested copies

If any selected edge used by an older reduction comes from a helper of X, all six edges of that copy lie inside P_X. Their sources are six distinct ordinary helpers of X. In particular they cannot be initial pair edges, since every such edge touching P_X must contain X, which is eventually negative. Let N≥6 be the total number of ordinary helpers of this X, including the six.

For the j-th helper let A_j be the product mass of the first j side requirements alone, after removing X from each, on independent bits in P_X. Put A₀=1. The side bits in use have not been tested negative. Conditional on everything outside X and the side positions, before any of these helpers the other requirements either force X defective or leave X unrestricted. Thus its conditional hit probability h_j given the past obeys

    h_j ≥ [p+q A_j]/[p+q A_(j−1)].

Equivalently one can integrate the exterior first. The ratio for a prior defective probability t of X is increasing in t because A_j≤A_(j−1). An initial fork consisting of helpers would modify this comparison, and is handled separately below. Without such a fork, multiplication gives ∏h_j≥p. The arithmetic mean exceeds .739 since .739⁶<.164. By convexity the divergence over these N ordinary hits is at least 2.8 N(.739−z)².

Even at the smallest available coefficient 100/103−.375 after wide-miss sharing, this pays more than .05 N. Pay the owning reduction and every older reduction drawing on this family at most .025 each. There are at most N older reductions, since each must use a distinct selected edge from the family. Drop their other charges. Use a single conflicting family per owner if needed for its own cost, and use each conflicting family once for all its older claims. An older reduction uses only hits from its one connected selected copy, so it cannot also need a family in a disjoint owner. The bound allows overpayment even if several families pay the same owner. For owners without conflicts the first-overlap argument or the disjoint certificate applies unchanged.

## Initial sources and projection

An incoming fork touching a side position or an active X must have both its edges of the form {X,Y} with Y in P_X. Indeed all incident initial edges have literal pair sources at epoch start. Only the helper pairs are possible there, and an edge adjoining a side position cannot lead anywhere else. If such a fork is present and the selected test using X is still to come, the ordinary hit on X has probability at least 1/(1+pq) as in HELPER_CHARGES. It pays the owner. For any nested claim in this family the preceding telescoping argument uses instead A₀ equal to the mass of the two initial side requirements and includes them throughout A_j. The product is at least p/[p+q A₀]≥p, as required.

For clarity, a pre-epoch selected positive has already reduced to an incoming direct pair by uniqueness on S. An extra cleared before epoch start is then irrelevant to its owner's projected calculation. Its earlier helpers cannot be charged as ordinary hits, and all requirements on its side positions are disjoint from the remaining local calculation. Only families of extras still present at the selected ordinary test are used for payment. For these families the literal witnesses of incoming pair edges and all surviving ordinary helpers obey the same isolation and no-early-miss conditions. Skipped helper hits may remove some overlaps. Use the applicable case in the projection, including the old certificate when all surviving families have disjoint helpers. Thus the literal qualification implies availability of the projected payment. The proof only needs this direction.

The conditional tail selection, terminal graph prices, reserve and averaging estimates of HELPER_CHARGES are otherwise unchanged. test_shared_helpers.py checks the constants, first-intersection examples and telescoping ratios with exact rational arithmetic. The finite checks do not establish the general result independently. Shared side positions across different extras, and outside tests that change a side requirement before its extra clears, still need other arguments.
