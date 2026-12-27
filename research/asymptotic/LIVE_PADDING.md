# Interleaved outside tests on unresolved extra labels

Unreviewed extension of BACKGROUND_SOURCES. This keeps the earlier qualification rules and adds two alternatives. The proof uses finite interval certificates in test_live_padding.py. The main asymptotic conclusion is still conditional.

## The history test

At the history in question let S be an induced K₂,₃ on individually ambiguous labels. Take six positive sources as in SIX_SOURCES, one per residual edge. Through the last selected test, require that the only positive tests touching S are those six. Outside S there is **no restriction** on intervening tests, including tests touching extra positions of earlier sources.

Immediately before each selected test, call an earlier selected source live if, after deleting the negatives so far, it still contains something besides its final edge. Allow either of the following rules throughout the six tests.

1. At each such time at most one earlier source is live. It may have any number of extra labels.
2. At each such time all live earlier sources have the same single extra label. This label may change between tests. The current query itself may have arbitrary extra labels.

The conditions apply at the indicated instants only. No prediction is made about the order of the intervening answers. The seven-label counterexample in BACKGROUND_SOURCES meets rule 1. It still disproves the old product estimate. The new calculation uses the separate conditional probabilities instead.

In the statistic of BACKGROUND_SOURCES count an induced K₂,₃ only if none of the old or new rules qualifies it. As before include all large minimal pools and induced four-paths. For 2d<n≤3d the proposed bound T≥n−o(n) holds when the maximum path sum of these packing numbers is o(n²).

## Exact local probabilities

As in SIX_SOURCES the ordinary projection starts with either no selected edges or a whole incoming fork. All other sources through the last selected test avoid S. In the ordinary product law fix the bits outside S. Each live source is either already satisfied by its extras or acts as a direct edge. No other condition on S remains apart from the earlier direct edges. This reasoning conditions only on the past and the exterior bits, never on future outcomes.

For an edge mask D write M(D) for the independent p-bit mass on S satisfying all its edges. For the next edge e the direct hit probability given D is M(D+e)/M(D), using + for union. Write V for all earlier edges, B for the live ones, and D=V minus B.

For rule 1 enclose the direct probability between the minimum and maximum over D plus any subset of B. If the tested pool has extras, its upper bound is one and its lower bound improves from L to p+(1−p)L. Indeed the extras hit with probability at least p because the remaining past requirements are increasing, and conditional on missing the extras the same direct bounds apply. After the answer retain any subset of the live edges and the new padded edge, subject to the next cap. The calculation relaxes consistency between successive probability choices.

For rule 2 denote the shared extra by z₀. Given all exterior bits except z₀, any earlier outside positives either force z₀ defective or impose nothing on it. In the latter case the normalizing mass on S and z₀ is

    T₀=p M(D)+(1−p) M(V).

For the direct test use the interval spanned by

    M(D+e)/M(D),    [p M(D+e)+(1−p) M(V+e)]/T₀.

The first covers a forced z₀. The earlier group survives together or clears together. If the query includes z₀, a lower bound is

    [p M(D)+(1−p) M(V+e)]/T₀.

The upper bound is one. In this case retaining the new edge together with the live group or clearing everything suffices. Indeed if z₀ remains, all these edges must use just z₀ at the next inspection. If it clears but a different extra remains on the new edge, retain only the new edge. This last transition is included by the fresh-extra bound below, which is also valid for a test containing z₀ **when the new edge has another extra**. For that bound first consider the other extras alone. If they miss, ignoring z₀ in the query still gives the direct lower bound, by conditioning on the exterior except z₀ as before.

For extras other than z₀ use the improved lower bound p+(1−p)L with L the lower direct bound and upper bound one. If z₀ is absent from the query, only the old group, the new edge, or neither can persist, since simultaneous survival would have two different extra labels. When no group is live, an extra test simply uses the same improved bound. These cases justify every transition needed in shared().

## Divergence certificate

The finite recurrence minimizes the sum of squared distances from .50954 to the allowed probability intervals. The state is (V,B). Try every next edge, allowed query type and successor live mask, adding that squared distance to the minimum remaining cost. At six edges the remaining cost is zero. For an incoming fork start at its two edges with empty live mask. There are two fork types up to relabeling, depending on which side contains the center. This minimizes over more choices than a real history permits, so its result is a lower bound.

The code enumerates 32 assignments per mask to obtain M. For .164≤p≤.1842 use intervals of width .0001. Each nonempty edge event is increasing, so endpoint masses enclose its values. The code also bounds p and 1−p separately in mixtures, uses opposite denominator endpoints and rounds outwards to millionths. Squared distances are summed as integers in units of 10⁻¹². The smallest sums over starts and intervals are

| Rule | .164 to .184 | .184 to .1842 |
|---|---:|---:|
| One live source | 26183319865 | 36083090525 |
| One shared extra | 12072811705 | 16179603149 |

Multiply by 10⁻¹² and then 2.8 to lower bound the sum of divergences in bits. As in SIX_SOURCES the first column times 100/103 covers .018. The second times 100/103−.408 covers .025. Only this smaller short-interval cost needs a new argument. The relaxation allowing two independent live sources has minimum zero in the interval starting at .184. This is a limitation of the relaxation, not evidence for an actual perfectly balanced tree.

## Sharper cost for the short interval

Use the notation of UNIVERSAL_VERTICES §5 and SIX_SOURCES. In the recursive graph reduction let w count steps fixing a pair A joined to a graph B of size exactly three containing an independent triple. These are exposed five-vertex K₂,₃ blocks, possibly after earlier deletions of fixed vertices. They are vertex-disjoint. Let W count all charged reductions including those with larger B. Put m₀=m−6w, with m counting all non-bare edges as before.

For the six edges of each exposed block use the full rate R instead of r₁=R s^.0054. Its extra factor is at most (1+p−p³)/R⁴≤s^(−.016). For larger B the old bound at size four with the smaller rate 1.0322 is already at most s^(−.025), and decreases thereafter. A recursive plan multiplies these factors through the old induction. In particular the contribution to the first expected-cost inequality from the graph and its charges is now at most

    −.0054 E[m₀] + .016 E[w] + .025 E[W−w].

The other terms are unchanged. To recover the edge allowance in the second inequality of SIX_SOURCES, add 5w to its auxiliary label count U. This still satisfies the same upper bound by tracking labels. These positions are disjoint from negatives, singletons and bare forks, and each occurs on a selected pair edge, hence comes from an input edge or a positive query. A long positive source still supplies at most its two residual endpoints.

For the mean lower bound condition on all positions outside one exposed block at the leaf. When both positions of A are defective, the other three labels obey only further increasing requirements and have expected defective count at least 3p. Otherwise all three must be defective. Thus the block has mean at least 2+3p since p≤.185. This does not assume positive association of the block law. The mean correction (2) of SPLIT_GAP therefore gains (2/p−2) E[w] over the independent baseline of five labels per block. The earlier correction for bare forks still uses only unused sources, since selected block edges are disjoint from them.

The plan price C₀ is at most a m₀+2aw by the same recursive accounting, charging the two fixed vertices at each exposed block. In the derivation of (3) of SPLIT_GAP the penalty per exposed block is consequently at most

    6·2.471 + .8·2·2.429 − 5 − (1−.8·.286)(2/.1842−2) < 7.

Here six hits enter the source count, the two fixed labels enter the cost, five labels enter U and the final term is the new mean gain. Thus the second inequality now has penalty 10 E[e]+4.5 E[m₀]+7 E[w] with all other constants as in SIX_SOURCES. After multiplication by .0012, the m₀ term cancels and .016+.0012·7<.025. The divergence certificate therefore pays every charge. For p below the short interval use the previous .018 bound when p>.164 and no charge otherwise.

## Projection and scope

The no-other-positive condition on S excludes two qualifying independent pairs joined to the same triple by the same ordering argument as in the earlier notes. A later copy qualifying by an older rule is handled by that rule's protection test. The recursive accounting uses only the six edge sources, never the intervening exterior tests, so no divergence is used twice.

As in SIX_SOURCES an incoming edge touching S must be one of the selected sources and its other fork edge must also be selected. A pre-epoch selected source is already reduced to its pair at epoch start by uniqueness. Earlier ordinary source pools have the same remaining positions at each inspection because all physical negatives on these positions are retained. Hence both live conditions transfer to the ordinary history. All other averaging, reserve and extraction arguments are unchanged.

The checks in test_live_padding.py certify the local interval recurrence and scalar comparisons. They do not certify the general proof. Several independent unresolved extra labels and interactions on S itself remain possible obstructions, along with the large-pool and induced-path cases.
