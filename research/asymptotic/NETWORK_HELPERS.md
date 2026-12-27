# Networks of helpers for the six sources

Unreviewed local extension of COMMON_HUB. The new point is that the number and incidence pattern of shared labels need not be fixed in advance. The argument still imposes isolation and time restrictions. It is not a solution of unrestricted HHW.

## Additional history rule

Keep earlier qualifications. On an induced K₂,₃ with support S use the six selected positive sources, each its final edge plus at most one extra X. Extras are distinct and have all been removed by negative answers at the evaluated history. No other positive test touches S through the last selected hit and removal of all extras, whichever is later. As before, delete labels already negative when reading each query.

Allow a set P of side positions disjoint from S and all extras. Require the following through the evaluated history.

* Every other positive query on an extra, and every positive query touching P, is a helper {X} ∪ U, with exactly one extra and a nonempty subset U of P.
* No position in P has tested negative. The U sets may intersect arbitrarily, even across different extras.
* The graph on P with an edge for each two-element U contains no K₂,₃ as a subgraph. Here even a copy with extra internal edges is excluded. Check the raw pairs before removing supersets.

For instance one may take any finite bipartite graph between extras and side positions R, using a separate private position L for each incidence and a helper {X,R,L}. Cycles and multiple shared positions per extra are allowed. Helpers {X,L} with fresh private L can also be used. The resulting side graph is a star forest. There is no assumed bound on its size.

Count only K₂,₃ copies failing every rule, together with the former large minimal pools and induced four-paths. For the resulting maximum path sum J on ambiguous labels the proposed conclusion remains T≥n−o(n) if J=o(n²) and 2d<n≤3d. The deterministic steps need no change.

## A spare factor on the side graph

Consider p>.164. Use s=.49046, R₀=(1−s)/s, and graph rate r as in UNIVERSAL_VERTICES (1.0322 in the short interval, R₀ otherwise). This is no larger than the rate used in LIVE_PADDING. In a connected graph avoiding induced four-paths and induced K₂,₃, with m≥1 edges, other than a bare fork, there is a DENSE_BLOCKS plan of price C such that

    Pr(all pairs positive) ≤ r^m s^(C+.025).

The plan still has C≤am. We use this only once per selected side component, never recursively counting the same factor twice.

For the small graphs use test_network_surplus.py. It checks the same rooted trees, cycle extensions and dense envelopes as DENSE_BLOCKS on 202 intervals of width .0001. The extra inequality is tested by raising the ratio of fifth powers to the eighth power and comparing with s. This gives 8,282 exact comparisons. The remaining six-vertex case of a universal vertex above the five-vertex dense component inherits the spare factor from its child, since the old root step suffices. The ratio induction for dense components without a universal vertex preserves the factor from size six onward.

For n≥7 a complete graph uses the earlier clique bound, now with the extra factor checked at seven. Otherwise fix a universal vertex, put d₁=n−1, and write A for the child forest mass. The ratio of the full mass to pA is 1+q p^(d₁−1)/A. If the forest has a bare fork component it admits an independent triple, so the ratio is at most 1.029. Pay the bare fork corrections as in UNIVERSAL_VERTICES. Otherwise choose an independent pair in this noncomplete forest. In addition to configurations with all positions outside the pair defective, allow exactly one of those outside positions good with both pair positions defective. This gives

    A ≥ p^(d₁−2) [1+(d₁−2)pq].

Thus the ratio is at most 1+.151/(1+4·.151). The script checks both root comparisons with the extra factor at d₁=6. The ratios decrease thereafter since r>(R₀/r)². Only the old unstrengthened estimates are needed for the children.

## Which networks need a search?

Work in the ordinary projection. Treat initial fork edges as sources. In addition to the selected sources, keep all helper sources relevant to the currently projected extras, and any initial side edges connected to them. At evaluation the helper sources reduce to sets U entirely on P. The surviving side requirements are isolated from the rest of the graph. Use the following alternatives in order.

1. If a side source is unused in the singleton and terminal pair count, reserve one such source. This includes any residual pool of size at least three, a duplicate, a pair containing a singleton and any edge lost to the exceptional cover. The full rate gives .05 per unused source and the second estimate consumes at most .012 of it, as in SHARED_HELPERS. This covers .025.
2. Otherwise the side pairs are distinct, with no singleton touching them. Their connected components have no induced four-path after exceptional deletion and no K₂,₃. If any nonempty component is not a bare fork, use its spare .025 above, in addition to the rate allowance for its edges. No such component participates in another charged K₂,₃ reduction.
3. The remaining possibilities are isolated singleton requirements and disjoint bare forks. Each singleton corresponds to an ordinary helper {X,L}. Each fork has two arms, corresponding to helpers {X,R,L} with a common center R and distinct leaves L. The two arms may use different extras. Dormant initial components are addressed below. If both arms use the same X, before the later hit both X and R occur in the earlier triple with a private leaf. Conditioning outside those three labels either forces the pair positive or leaves it with hit probability (1−q²)/(1−q³). This alone exceeds z+.123, with z=.50954, and pays the maximum cutoff.

Below we allow even more arms per R, keeping a distinct L for every arm and at most one arm per (X,R). This relaxation includes all remaining cases. It allows multiple hubs on one X and multiple direct helpers {X,L}. The charges for positive tests and for a miss clearing X are exactly those in HELPER_CHARGES.

## Exact search of the relaxed networks

The six bits index the six source edges. A state consists of two masks and an unordered list. Mask d records direct pairs. Mask s₁ records selected hits whose extra has not cleared. Any other source is still to be asked. A list entry for a hub R records a mask of active incident extras and an integer count of arms whose extra has cleared. Keep each direct helper {X,L} as its own entry while X is active. A cleared arm becomes {R,L} and continues to affect R. A cleared direct helper leaves a separate singleton and can be dropped from the conditional law.

Introduce six independent placeholder bits for the extras, even for coordinates that will eventually be direct. For a mask x of defective placeholders the required core edges are d together with the bits in s₁ outside x. Use the exact 32-assignment mass of test_live_padding.py. A hub with n arms, of which t meet a defective placeholder, contributes

    p + q p^(n−t).

Indeed either R is defective or all n−t required leaves are defective. Each direct helper contributes one for a defective placeholder and p otherwise. Multiply these factors conditional on x, then average over the placeholders. They are not independent after conditioning on the history.

The search tries each legal next selected hit, new direct helper, new hub, attachment to an existing hub, and clearing of a selected extra. A source may be direct initially only if its coordinate has no pending helper. No attachment is made after clearing. For each hit, use the ratio of full joint masses with the appropriate powers of 10000 for fresh bits. To compute the marginal for clearing X, force its placeholder defective. Omit its selected source, delete its active arms, integrate the freed leaves and remove its direct requirements. Multiply by p. The lower endpoint numerator divided by the upper endpoint denominator bounds the marginal from below. The real clearing transition instead forces X good and retains the shortened arms.

The interval enclosure, outward rounding, activation of incoming forks and row/column symmetries follow HELPER_CHARGES. Existing hub names can be permuted, hence the sorted list. Histories are deliberately relaxed, so a path that uses the wrong future network need not be excluded. The start masks are empty or either fork orientation. The target has six direct pairs.

The only additional pruning concerns direct helpers with fresh leaves. One such requirement gives a marginal for X of at least 1/(2−p), two give at least 1/(1+pq), by conditioning outside X and the private leaves. Until clearing, other requirements can only force X defective or leave these bounds intact. Reserve the corresponding lower clearing cost once per extra, using the cap .006 for two. The reserve is not added to the path cost when continuing. A third direct helper has hit probability at least 1/(1+pq), so already exceeds the entire cutoff. Mixed misses use the same sequential conditioning and width allocation as HELPER_CHARGES.

The search imposes no limit on the number of hubs. A safety limit on visited states returns failure rather than success if reached. The 21 interval queues exhausted successfully, visiting 36,954 below-cutoff states in total. The peak number of retained helper requirements in a popped state was nine. This is an observed statistic of the search, not an input bound. The five payment thresholds and the wide-miss adjustment are those of HELPER_CHARGES. The separate direct check expands 72 small states into actual OR clauses, including cycles, repeated hub types, direct helpers and cleared arms, and compares both endpoint masses before and after canonicalization.

## Projection, initialization and reuse

The ordinary version of the rule also allows initial side edges left by extras removed before the epoch. Only include such edges in a network if connected on P to an ordinary helper of that network. An initial side-only component not meeting these requirements can be ignored. Apply the unused-source and component tests to the included edges as well. The side graph exclusion is hereditary under edge deletion because it uses subgraphs rather than induced copies.

For a physical qualification, the no-other-hit condition on S transfers as in SIX_SOURCES. A pre-epoch selected source is already a direct pair by uniqueness. A pre-epoch helper on a still active extra can give an initial edge only of the form {X,L}, since no side label was negative. An initial edge on P has a literal pair source from a helper whose extra has already cleared. Omitted physical hits do not introduce any new incidence. No residual ordinary hit on P can link to the exterior. These facts give the projected form just described.

In case 3 an initial edge {X,L} gives a final singleton L. L cannot meet any other helper, since otherwise a side source would be unused. Thus its initial fork must be centered at X, with two private leaves. The selected hit using X has probability at least 1/(1+pq) and suffices by itself. An initial fork entirely on P would have to be a separate bare fork in case 3, so is ignored. An initial edge on P sharing its fork with {X,L} at L would already be redundant. This exhausts initialization outside the three search starts.

For simultaneous payments, a residual side pair cannot be a selected edge of another K₂,₃. Its whole connected copy would lie in P, contrary to the subgraph exclusion. No side label can be a different owner's extra, since side labels remain nonnegative. An extra X has only one positive source that could be a selected edge of any charged copy. Consequently no two reductions can claim the same X, or a helper containing X. A selected hit here cannot be an old SHARED_HELPERS helper either, because its connected copy would then have to use the same extra on all six edges. The old nested-copy convention can thus be kept separately.

Connected side components used for the new payments are disjoint between owners: a positive incidence touching a side label must be a helper of that owner, or an initial edge on the same side component. Following initial edges from a component shared by two owners would force an ordinary helper of one to meet the other's isolated side set. This is impossible by the preceding uniqueness. Ignore detached initial edges as stipulated. The side mass factor is taken only once for the whole component. A reserved unused source can be chosen locally, retaining the distinct singleton and edge witnesses of that component. Width sharing for negative tests is unchanged. The rest of the averaging and exact-total proof is unchanged.

## Scope

The network argument handles arbitrarily many shared labels under the stated conditions. It still excludes negative answers on the side set, a K₂,₃ subgraph in its pair requirements, helpers containing several extras at once, and other early contacts on S. Large minimal pools and four-paths are still separate obstructions. The tests establish local calculations only.
