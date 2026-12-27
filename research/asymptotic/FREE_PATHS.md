# Paying for both ends of a free path together

Unreviewed local addendum to SHARED_CUTS. This removes its exceptional E term. Under the same assumptions a necessary condition on a further modified prefix is

    .260P₃ + .196K₃ᵖ + .434K₄ᵖ + .238L₂ⁱ
        ≥ a + (Δ+S)/2 − O(1).                                  (1)

Thus every positive K term now requires a padded query, meaning at least two items remain after removing fixed goods. The L term requires a private singleton. Neither conclusion controls the number of such tests.

## 1. Even paths

For a path of m edges with both endpoints outside and no other constraints on its labels let f_m be 2^m times its product success probability. By ALL_LENGTHS §1,

    f₀=1,   f₁=2(1−q²),   f_(m+2)=2p f_(m+1)+4pq f_m.

Write θ=4pq=1−2p. The roots are 1 and −θ. Direct substitution gives

    f_m = q + p(−θ)^m.

In particular every even length has log₂ f_m ≥ log₂ q > −.306. Every odd length at least three has log₂ f_m ≥ log₂ f₃ > −.389. This estimate concerns the product term, with the actual conditional layer handled as before.

## 2. Marking and cost

Use the hit in case E of SHARED_CUTS §4. The two unqueried ports were joined by a self-link of even length at least four. Removing the triple makes that whole path free. Mark it with a reserve of .310 instead of paying .260 per endpoint. Keep its actual constraints in the graph. The queried arm has at least three edges. After cutting its first edge the remaining segment exposes one end, which is charged the ordinary .260 even if it proceeds immediately to cleanup. The old opposite end keeps its previous accounting. No surviving triple becomes isolated. The score gain is at least

    2/3−.083·2/3 > .610 > .310+.260.

This pays for the new reserve and the ordinary exposure with slack. The same improvement is valid if this local shape occurs on a padded port hit selected by the policy.

Here and below a reserve is a deduction from the available lower bound, released when the path leaves the marked class. The terminal price on each marked free path is paid for by its own reserve. Its two ends do not also enter the ordinary endpoint price. Use a reserve of .390 on marked odd descendants. Never mark length one. In contrast to the general cleanup rule, **keep a marked free path of length two**. Its ends are both outside, and it carries its original .310 reserve.

## 3. Subsequent tests

Apply the old query priorities to actual labels. A query settled elsewhere that leaves the marked path alone does not change its reserve. All other cases are as follows.

* On an interior hit, remove the two edges at the hit. Release the reserve. The two remaining segments are free and each costs at most .390. Empty segments cost nothing, length one is cleaned up immediately for less than .390, and length at least two is marked with its parity reserve. The hit itself pays more than .610. Hence even the smaller old reserve plus the gain pays for both segments, since .310+.610>.780. Do not count these segment ends again.
* On an endpoint singleton or endpoint plus fresh item, miss and fix the neighboring interior defective. Remove two edges. The change in W+λC′ is positive on a singleton and zero on the pair. Length at least two remaining keeps the same parity and reserve. Length one uses the released odd reserve for cleanup. A zero remainder frees its last label and releases the reserve. There is no attached triple to isolate.
* If both ends are selected to close the free path, release its reserve. At length at least three closure costs at most .161 including the retained cycle allowance. At length two require the triangle, using RETURN_CYCLES §2. The two old edges disappear, three credits are earned and two defectives are reserved, giving ΔW=1/3 and a positive combined gain. This also covers a wider test settled using both ends.
* If one end is actually used in a join or a promotion to a new triple, release the reserve. The other end enters ordinary accounting without any distinction at cost .260. If two separate marked paths join, each pays for its own surviving end. The result is an ordinary path. A join of this kind cannot return to the same triple, because a marked path has no attachment. No other triple is removed by this operation. A join with a previously attached arm can lose a distinction on that arm only, accounted for by its ordinary z. The charge .001 for each marked end used can be paid out of the difference between .310 and .260.

For the outside-end identity one can equivalently keep u,s,z,c restricted to ordinary endpoints and ordinary cleanups. Exclude both ends on marking, internal cuts, shortening and closure of marked paths. On demotion enter the surviving end as a separately paid birth instead of an s exposure. The actual full graph still determines the stop. There is no disappearance of the .260 from an ordinary end without a corresponding physical change. A previously attached even self-link has neither outside ends nor a distinguished flag.

## 4. Size and remaining issue

The stop and mean bounds are unchanged. Marking itself changes no actual clause. The earlier linear length estimate counts marked paths with the same excess max(0,m−2). The extra length-two paths are counted by births on hits, each producing at most two. In the error absorption count marked cuts, births, joins and closures as well, with their positive slack. Neutral fresh-item shortenings need no slack because they never increase the number of live paths or total excess. When a neutral shortening leaves a length-one cleanup, include that cleanup in the size estimate with its reserve slack of at least .0005. This proves (1) conditional on the preceding estimates.

## 4. A subset of padded queries

Before the padded K fallback, also use the following shortening. Require that the test consists of a directly shared position plus just one or two free labels. Require three or four ports among the other four positions, with each incident path leading outside or to a surviving triple. Allow only joins that do not return to the same survivor. This avoids new separate cycles and deferred triangles. Use the following two cases.

* With one free label require D′≤−1. Miss both queried labels and shorten both triples.
* With two free labels require four ports and D′≤−1.3. Miss all three queried labels and shorten both triples.

These moves are separate from the three counters. Their increases of D′ are at most 2/3+δ and 1+δ respectively, leaving D′ negative. As before there is no increase of h′. The combined gains before cleanup are at least 1/3+.082·2/3=.388 and .082. In the first case at most one new outside end and two lost distinctions cost at most .260+.068. In the second case at most two lost distinctions cost .068. There is slack of at least .014, so include the moves in the uniform error count. The resulting (1) excludes these cases from Kᵖ. More complicated padding and tests at higher D′ remain.

For example, start at n=3d directly in NO_OPENING's final phase. Repeat the component of OBSTRUCTION.md, using fresh four-sets instead of each free-only triple and shortening them on first use. Select the second triple by the same mixed query as before. Pad the central test by one or two new free labels. The fresh fourth labels can be reused. Immediately before the central test D′ has decreased by 5δ from the start of the component. Both guards hold since 5δ>1.3. The central miss increases D′ by at most 1+δ, leaving a net decrease. The four arms join in two paths between distinct outer triples. No earlier completed component is revisited.

Even though (1) alone is vacuous at Δ=0 for a bounded saving, this schedule earns a linear surplus. The initial gap is d−pn. Each full component removes 2 or 3 goods and leaves 16 constrained labels with at least eight defectives by the eight original disjoint links. The gap drops by at least 8−19p and at most 16. Thus linearly many completed components precede the stop, and fewer than .1d plus a constant suffice. Even reserving five extra labels per component uses fewer than 3d labels for large d. Each full component has combined gain at least .082, no exposure, no loss of distinction and no adverse endpoint charges. A bounded incomplete component cannot offset this surplus. Hence this repeated schedule on the specified answers is excluded for sufficiently large d. A tester can still change course.
