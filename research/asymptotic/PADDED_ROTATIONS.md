# Using two fresh items to replace a triple

Unreviewed local refinement of PRIVATE_SINGLETONS. This changes the adversary. The conclusion below has a logarithmic error in the number of special operations. The earlier constant-error estimate remains available for its own transcript.

## 1. Choose the useful part of a query

Preserve forced tests, deferred touches, the four-free priority and existing guarded rules that already pay for themselves. When the remaining padded test would give a K with at least three exposures, apply the following choices first.

1. If another queried label of degree two permits a K with at most two exposures, choose it instead. Use the existing interior rules for marked paths.
2. If two queried items each belong to just one clause, use their pair. Two private positions of the same group use the existing subpair rule. Two in different groups give a genuine link. For one or two outside endpoints use the positive join, promotion, self-link or cycle rule of the earlier drafts. Do not use a miss on this subset. A hit suffices for the actual padded test. This also works with the marked ends of FREE_PATHS. No R fallback is needed.
3. If a queried item belongs to one clause and there are at least two queried ordinary free items, require a triple on that item and two free items. A private member gives a direct overlap, shortening an isolated four-set first if necessary. An outside endpoint becomes a port. This move is covered by the earlier accounts.
4. If at least two queried free items remain, apply §§2–3. Otherwise retain the old hit.

All references to degree in this list are to actual clauses. A virtual spare is never an eligible fresh item. The reduction to a subset works because the chosen positive clause implies the actual answer, with the rest of the real query ignored. No additional observation is made.

## 2. Rotation

A K with three or four exposures either fixes a position x shared by two triples or fixes a port x of a triple. In the first case some incident triple A has both remaining positions y,z occupied by paths. In the second case both remaining positions must be ports, and the path at x has length at least two. Let u,v be two queried free items.

In place of the hit fixing x, require the new triple xuv and the pair yz. This implies the hit and the old clause xyz. Delete xyz. Both new clauses concern actual items, and all other clauses persist. The two ports y,z are joined. If they belonged to different paths, every resulting path has length at least three. An endpoint previously attached at x remains attached to the new triple. If x was directly shared, it stays shared with the other triple. No cycle in the direct overlap graph is introduced. If y,z were the ends of a single self-link, the added edge closes a separate cycle of length at least four. This last option is used only if that cycle has even length, as explained below.

There is one test, one net extra clause and no fixed label. Thus ΔW=0. The direct component count is unchanged. D′ is unchanged or decreases on cycle formation. The joined paths give no new outside ends. A previously distinguished arm at y or z can lose its flag, costing .034. At most one such flag is lost. If x carries a fresh-origin dangling arm, it keeps its flags. The new triple can then contribute to h′ even if the old one did not. Charge .023 for an increase of h′. No other triple can newly enter h′ because the concatenated paths are nonignored. A directly shared x cannot cause this increase.

An even cycle has nonnegative terminal log score. On a later interior cut use the earlier K rule. Charge no creation debit for this cycle. When choosing among possible rotations use one with the smallest total of these two charges. Real queries with further padding may use the same two free items and x, ignoring the remaining labels.

## 3. When the path between y and z has even length

If its length is even, closing it would make an odd cycle. Prefer another rotatable side if available. If every eligible side has this problem, use the original hit with the following reserve. Write

    γ = −log₂ q = (1−λ)/3.

The equality follows from pq²=1/8 and the definition of λ. On detachment of a whole even self-link use the marked free-path rule with reserve γ instead of .310. Indeed f_m≥q for even m, and .305<γ<.306. This still pays the later costs. A cut pays at most twice .390 with available γ+2γ. A promotion needs .260+.001, a closure needs at most .161 and a shortening preserves parity. Retain exactly this reserve while shortening. New descendants can use the older parity reserves.

A port hit has at most one other exposure beyond the marked path and creates no isolation on its queried arm if it has three exposures. A directly shared hit with three exposures has only one other exposure and at most one newly isolated neighbor. Thus in either case γ+.260+.0225<2γ, paid by the gain 2γ before any isolation. A directly shared hit with four exposures and no rotatable side detaches two even self-links, with no further exposure or isolation. The price is **exactly** 2γ, the score gain. No strict slack is claimed. Exclude these hits from the old K debits and handle any ordinary newly exposed end as a funded birth. Use the existing cleanup rules on other affected paths.

## 4. Bound and error

Let R be the number of operations in §§2–3, F the number of distinguished flags lost on rotations and I the number of increases of h′ on those rotations. Let K₃ʳ,K₄ʳ count the remaining paid K hits. Then the modified bound is

    .260P₃ + .196K₃ʳ + .434K₄ʳ + .034F + .023I
       ≥ a + (Δ+S)/2 − (1/2)log₂(1+R) − O(1).

Every remaining K₃ʳ or K₄ʳ has at most one queried free item, at most one queried item of degree one and no available cheap degree-two hit under §1. These counts may still be linear. The operation itself costs at most .057 in the port case and at most .034 in the directly shared case. This comparison is between local charges, not between full transcripts.

To verify the error, use the previous positive-slack count Z excluding the new R operations. At most a constant number of clauses and labels are changed on each new operation. The existing mean and feasibility checks continue to apply. The same path-excess and live-end estimates give l=O(1+Z+R). The exterior layer bound of LAYER gives a loss of at most (1/2)log₂(l+1)+O(1). The packet loss O(1+√h+log(h+2)) is absorbed by positive slack on h up to a constant. Since 1+Z+R≤(1+Z)(1+R), the logarithm in Z is likewise absorbed. This leaves the displayed loss in R. It would be unjustified to absorb every rotation into a strict per-move surplus.
 
For fixed ε>0 and n≤(3−ε)d the logarithmic loss is sublinear because each R consumes one real query. This does not prove the required sublinear control of the positive terms.
