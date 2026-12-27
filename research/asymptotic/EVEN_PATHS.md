# Two-edge paths and tests that reuse an outside endpoint

Local unreviewed extension of NO_OPENING.md with its hypotheses and dependencies. The new policy is a different path through the given tree. The signed bound in §5 replaces the earlier one. No conclusion about the full conjecture is claimed.

## 1. A repeatable loss in the old policy

In the reduced problem n=3d, start with two positive triples sharing one position. The first is a free triple and the second a mixed addition. Pick a private position x of the first. Repeatedly test x with a fresh item y, then y with another fresh item z. Under NO_OPENING the direct overlap prevents both cancellations. Each round adds a dangling link, fixes y defective on the padded test and returns x to private status. The two real tests remove one defective and one label. W+λC drops by (1+2λ)/3 per round. The actual restrictions on the two triples are unchanged.

The stop gap falls by 1−p per complete round from (1−3p)d+O(1). Consequently this schedule reaches the stop after a linear number of rounds if continued, with labels and depth to spare. Even reserving two fresh labels per round uses less than 1.1d labels for large d. This is a feasible partial schedule, without any promised depth for the continuation.

The new rule requires yz positive, retaining both xy and yz. On the next test of z with another fresh item, miss both and fix y defective. Now three tests remove one defective and two goods, with no loss. The issue is how to pay if another test intervenes.

## 2. Network estimate

Permit a virtual link of length two x–b–y. Its interior b is used nowhere else. Endpoints occupy matching slots as before. At least one endpoint is attached to a triple. If both are attached they belong to different triples. Keep length-one and length-three links as in ODD_PATHS. First compress length-three links by that lemma, costing .182V. Count a length-two link as two actual pair clauses in W.

Retain the bound of FRESH_PAIRS §2 with .003 per nonisolated triple. It suffices to price each dangling two-edge path at **.091**, with no extra price for one joining distinct triples. For ordinary and compressed links use the old .260 and .226 prices. A compressed length-three link carries no distinction.

Here is the proof. Use GLOBAL's direct splitting and stars with all ports included in determining which triples are linked. Write τ=p+p²q. The two edge conditions have joint probability τ. Given success, either endpoint is good with probability pq/τ. The two endpoint bits have nonnegative covariance. Indeed given b=1 they are independent with parameter p and given b=0 both equal one. Thus after conditioning on link successes we may replace these two endpoints by independent copies with the same marginals for a lower bound on the remaining success probability. With all else fixed, disjoint endpoint triples require neither, one or both of these two bits. Only the last case changes, in the favorable direction for a lower bound. Process links one by one. This argument requires the distinct-triple condition.

At a linked vertex let i denote ordinary or compressed ports, e two-edge ports and j attached leaves. The new independent ports need no neighbor correction. The base failure probability becomes

    y = (q/(1+q))^i (pq/τ)^e q^(3−i−e) (f/g)^j,

where f=1−q² and g=1−q³. Since p/τ<1 the old upper bounds on failure used for reinserting neighbors still hold. Use the insertion order by i alone. For e>0 we have i≤2. With a of the i ports dangling, the score before inserting the vertex is at least

    1 + (i+a)log₂(2f)/2 + e log₂(4τ)/2 + j log₂(2g)
      + .260a − .034 [a>0].

Indeed .091+log₂(4τ)/2>0 pays the second half for each dangling two-edge path. Allow one distinguished ordinary link when a>0. For i=0 the log success term is log₂(1−y). Otherwise use GLOBAL's degree-one or degree-two term with this y. The least of the fifteen new bounds after dividing by 1+j exceeds .0092. For e=0 use the previous .003 bound. The conditional-mean and fixed-layer estimates are still applied to the actual graph.

## 3. Policy changes

Use the initial reduction, stop, crossing and other rules of NO_OPENING. Keep actual forced tests, pending pairs, four-free priority, interior touches, port/shared hits and same-group subpairs ahead of the following rules. A port hit here means the original rule on a queried port, not a hit just because a virtual endpoint is outside. Preserve NO_OPENING's eligible two-item cancellations on ordinary links. Use actual links of length one only for the four inputs to J.

Call an outside endpoint fresh in origin if its link arose from P₃ or F₊ and has stayed attached at that original triple position without becoming genuine. Its status and any F₊ distinction persist through the extensions and reversions below. The designation is bookkeeping only. It does not make the label an unconstrained free item.

When a remaining test involves an outside endpoint, use these rules.

* At width at least three, if two private positions of different groups occur, join them by an ordinary positive link as in GLOBAL. Otherwise take a positive triple of queried labels including an outside endpoint. There is at most one private position, so the others are free or outside. Every selected outside endpoint becomes a port of this new triple, counted as one consumption in z. If a private position is selected it supplies a direct overlap. As usual shorten selected four-sets first. No direct cycle or same-triple link is created.
* On a pair with one outside endpoint and a free item, extend an ordinary link to length two by requiring the tested pair positive. On a two-edge path x–b–y with y outside, miss y and the fresh item and fix b defective. Count one z. Count this move in U if the outside endpoint was **not** fresh in origin. On a length-three path x–b–c–y miss y and the fresh item and fix c defective, retaining xb as an ordinary dangling link with no inherited flag. Count this last operation in G. Both misses remove two goods, one defective and two actual clauses. Neither needs a D guard.
* On an ordinary outside endpoint and a private position of a different group, extend to a genuine two-edge path, shortening a four-set if necessary. Count one z. On two ordinary outside endpoints attached to different triples add the queried pair to join the links into a length-three path. Count two z and one M.
* On any remaining pair with an ordinary or length-three outside endpoint choose such an endpoint for the old R rule. If only two-edge outside endpoints are available, fix one such outside endpoint defective. The remaining edge becomes an ordinary dangling link retaining the origin and distinction. Count this as R₂ in place of R. There is no z or detachment in this reversion.
* On a singleton two-edge outside endpoint, miss it, fix the middle defective and delete both edges. Count L and z. Other outside singletons use the old L rule.

In particular R and R₂ now occur only on pairs with no free member. Possibilities include a return to the same triple and pairs involving longer paths. All tests are counted after deleting known goods.

For other moves the following conventions finish the definition.

* On a queried two-edge interior, fix it defective and delete both edges. Count K, without a port bonus. If dangling count z. The number of newly isolated triples is at most two.
* If the attached port of a two-edge path is fixed defective by K or L, delete the incident edge. Its middle becomes an outside endpoint of the remaining ordinary edge. Count this by one additional s. If the other end was already outside, send the remaining pair to cleanup immediately. In that case the old outside endpoint is consumed by cleanup, not z.
* On mere detachment keep the path. If both endpoints are outside, clean up a two-edge path by voluntarily fixing its middle defective, freeing both endpoints, with no pending credit. Count one c as usual. This has exactly the old cleanup increments of W and k−l/3. Newly detached endpoints and the new middle exposed on a port hit start without origin or distinction.

All paths still have length at most three. The incidence bound of two is preserved. The new three-item operation adds at most one direct edge to a new vertex. Changes in D are nonpositive for the new operations except those already covered by the old guards. In particular the two fresh-item misses have zero change in D. For the stop estimates the earlier bounds on affected clauses suffice. A three-item operation with an outside member adds just one clause beyond any four-set shortening. A modified deletion affects at most the same four paths as before, and no path is longer than three.

## 4. Isolation accounting

In the potential only, use h′ equal to the number of triples that would be isolated if fresh-origin dangling links were ignored. Thus h′≥h. Use C′=k−l/3−δh′ instead of C. **Do not** change D, the stop, the network estimate or the isolated triples supplied to PACKETS. At the stop the actual λC is at least λC′, and initially the two agree.

Adding, extending or reverting a fresh-origin dangling link has no effect on h′. Clearing it with a fresh miss therefore costs nothing. A U move can increase h′ by one, costing at most λδ<.0225. A G move replaces a nonignored connection by another. A promotion to a genuine link cannot increase h′. The original isolated triple cancellation removes a counted triple. The original one-link cancellation also cannot increase h′.

For other operations, an increase of h′ still needs removal of the last nonignored incidence. Detaching an endpoint that leaves the other side attached preserves a nonignored link at that other side. Thus the previous bounds on isolation plus s still hold. In particular on a port hit of a two-edge path the extra s replaces the possible isolation of the opposite neighbor. The deleted triple has at most two other incidences. On a private singleton forcing such a port there is at most one other incidence. The extra middle exposure therefore fits the same bounds. An R₂ move leaves h′ unchanged. The free counters and F moves retain their old estimates.

## 5. Necessary condition

Let u₂ᵈ count dangling two-edge paths and U₀ be their price .091 each plus the old prices on all other dangling paths. The notation U for moves in §3 is separate. Define

    B₂ = U₀ + .412R + .390R₂ + .390c + .023U
         − .510K − .015Kₚ − .230L − .022s
         + .390X + .182V − .650J − .540Q − .226F₊ + .001M.

Under the hypotheses of NO_OPENING,

    B₂ ≥ a + (Δ+S)/2 − O(1).

For the history proof use the same rates with §4. An R₂ costs 1/3+2λ/3<.3895. The additional .001M leaves slack for the terminal error. The revised identities are

    u + R + 2c + z = P₃ + F₊ + s,
    V + X + Q + G = 2J + M.

For the first identity an extension to a dangling two-edge path or a reversion replaces one outside endpoint by one. A genuine extension uses one z, and a join of two ordinary dangling links uses two. Cleanup consumes two even if the middle is fixed voluntarily. The second identity lists all births and ends of length-three paths.

For the uniform error in NO_OPENING add R₂ and M to Z. In the lower bound on k−l/3 include R₂ with coefficient −2/3 and use X≤2J+M. In the upper bound on k the exterior uses at most 3v+4b+u+2V+3v additional bits beyond the product mean estimate, since two-edge interiors number at most 3v. Thus (1/3−p)l≤102+9Z, giving l≤800+70Z. Each term in Z still earns at least .00039. This proves the claim by the same absorption argument.

For a more diagnostic form use z₀ of NO_OPENING, counting all nondistinguished consumptions in z. The loss of a distinguished link is still charged to R, cleanup or a distinguished z. A surviving two-edge path saves at least .135 against the old prices. Substitution gives the following upper bound on B₂, hence also a necessary lower bound of a+(Δ+S)/2−O(1) on this expression.

    .260P₃ + .251R + .390R₂ + .238s − .510K + .050Kₚ − .230L
      + .065L* − .031c − .226z − .034z₀ − .143V − .865Q
      − .325G + .326M + .023U − .135u₂ᵈ.

Here X≤Kₚ+L*+R+c as before. Each M consumes two z, more than paying its .326 coefficient. Each U consumes a nondistinguished z. Each G receives a negative coefficient from the long-path identity. These credits cannot be spent twice.

In particular, the sequence in §1 cannot return to its initial triple configuration at a linear loss just by repeating the fresh-item tests. A complete three-test round contributes .260P₃−.260z₀=0, with no U. A partial round leaves at most a constant charge at that position. This does not rule out many disjoint unfinished paths, or the repeated use of private or occupied items instead of fresh ones. The statement is a restriction on a candidate tree, not a proof that individual testing is optimal.
