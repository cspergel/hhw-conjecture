# Keeping a path that returns to its own triple

Local unreviewed addendum to ALL_LENGTHS.md. All its hypotheses and dependencies remain. On the policy here its necessary inequality (2) improves to

    .260P₃ + .196K₃ + .434K₄ + .238L₂ ≥ a + (Δ+S)/2 − O(1).      (1)

There is no term for a return exposing the third position. The claim concerns the new transcript only.

## 1. Intervention

When joining two arms of the same triple on a pair test, use their lengths i,j as in RETURN_CYCLES. The queried edge makes a path of length m=i+j+1 between two different positions of that triple.

* If m=2, use the deferred triangle of ALL_LENGTHS.
* If m≥3, keep the original triple and just add the queried edge. Call this path a self-link. Its two positions are ports. Count the outside consumptions in z and zⱼ as usual. No outside distinction survives on the new path.

A self-link is not an independent cycle. Its endpoint bits are distinct and its interior is private. A separate cycle now arises only by closing a free path, with no third-position exposure.

## 2. Terminal estimate

Apply ALL_LENGTHS §1 to reduce any self-link to a convex combination of lengths **three and four**, starting the recurrence there. All other paths use lengths one and two. For a self-link of length m write b_m for its probability of success and d_m for the probability of success jointly with both ends good, under the unconditioned product measure. Put r_m=d_m/b_m. For m=3,4 we have r_m≤.457. The path adds m+log₂ b_m before imposing the triple. The third position is the only remaining slot.

This triple is linked for the direct splitting argument of GLOBAL §5. It may have one attached leaf if its third position is not a path port. Condition on the self-link hit event along with the disjoint path and attached leaf events. The self-link has no other neighbor in the insertion order. With f=1−q², g=1−q³ and τ=p+p²q, the four options at the third position are

| third slot | failure probability y | other credits |
|---|---|---|
| unlinked, no leaf | r_m q | 0 |
| attached leaf | r_m q f/g | log₂(2g) |
| length-two port | r_m pq/τ | log₂(4τ)/2 |
| length-one port | r_m q/(1+q) | log₂(2f)/2 |

If the third slot has a dangling path, use its actual full path charge and outside price instead of half the path charge. On the length-one alternative this adds at least .226+log₂(2f)/2 and there is **no** neighbor correction. On the length-two alternative it adds at least .226+log₂(4τ)/2 and likewise needs no neighbor correction.

Use the degree-one insertion calculation for a genuine length-one port. In particular the failure bound is smaller than GLOBAL's degree-one bound because r_m<q². The reinsertion induction and the bound for a higher-degree neighbor remain valid. In every other case just add log₂(1−y). Including one unit for the triple and dividing by two when there is a leaf, all twelve local scores exceed .003. This proves the same network bound with the new self-links.

## 3. Later touches

Creation has ΔW=ΔD′=0 and cannot increase h′. It increases the path excess E in ALL_LENGTHS by at most five. The third position and all of its restrictions remain. For the optional shortenings of ALL_LENGTHS §4 exclude any removal of a triple carrying a self-link. Such a path already fails the outgoing-path hypothesis of that rule. The ordinary fallbacks apply.

An interior hit on the self-link cuts it into at most two ordinary segments. Empty sides remove the corresponding port incidence. If both sides are empty a single triple could be isolated, still within the two-side bound. Hitting one of its ports deletes its triple, that edge and that port label. The remainder is a free path of length m−1, with two exposed ends. The third position contributes at most one further exposure or isolation. Removing the triple without cutting the self-link exposes both ends of the whole path. In particular, a private singleton on the third position can force one of the ports and expose two ends, consistent with L₂. A shared-label hit removing two such triples can expose four ends, consistent with K₄. All small free paths use the same cleanup. All other port, degree and stopping bounds are unchanged.

The signed bound ALL_LENGTHS (1) thus holds. For every retained separate cycle, the closure consumes two ends, so .161+.002−2·.226<0 with no s. A deferred triangle consumes at least one end and contributes at most −.160+.238+.001−.226<0. Every self-link creation consumes at least one end and has no separate debit. Dropping nonpositive terms as before gives (1).

A limitation is that preserving the third position on a return does not prevent a later K₃, K₄ or L₂. Those events still need to be controlled.
