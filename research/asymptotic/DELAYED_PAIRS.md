# Delayed mixed queries on isolated triples

Local unreviewed refinement of FOUR_ENDS. Independent of ADAPTIVE_BLOCKS. The balance-counter idea arose in the parallel audit. This version explicitly counts still-isolated triples so that the cost of a delay can disappear at a later touch.

## 1. Why the timing matters

At n=3d the earlier final phase starts at D′=0. Take one free singleton miss, then repeatedly test three fresh items. After each triple hit, query each of its positions with a distinct fresh item. In the original policy the free-triple counter never drops below −δ. Thus D′≥1/3−δ>0. The isolated cancellation and guarded shortenings are unavailable. The three mixed hits form a triple whose three positions each carry a dangling positive pair. Each of these six-label components has exact product score

    4 + log₂((1−q²)³−(pq)³) < −.735.

The subtracted term is the only pattern satisfying all three pairs while missing the triple. Even allowing the λ contribution of free-triple misses, the old counting method loses a linear amount on repetition. The number of misses is δ times the number of hits up to a bounded term. The stop is reached after linearly many components with labels to spare. Each complete component lowers the stop gap by at least 3−6p while each triple miss raises it by 3p. Hence the net drop per hit exceeds 1.69 up to bounded rounding error. The starting gap is below .428d+O(1) and the labels consumed per hit are 6+3δ up to bounded rounding error. This is a feasible prefix, not an asserted saving strategy.

## 2. Rule with a capacity

Use any integer capacity H≥1, possibly depending on d. This H is unrelated to the older opening argument. After the free-counter crossing, mark up to H isolated triples created by a free-only three-item hit. Before crossing there are no marks. Write f for the current number marked and use

    D̂=D′+δf,        Ĉ=C′+δf.

Use D̂ for the later guards. Continue to use the actual D′ for the population comparison and h for the packet and stop calculations. In particular D′≤D̂.

On a free-only three-item test with f<H take a hit and mark the new triple. Neither modified variable changes, and the old free-triple counter does not move. When full, use the old free-triple counter, initially zero. At nonnegative counter take a hit, subtract δ from the counter, expire one old mark and mark the new triple. Otherwise take a miss and add one to the counter. The counter stays in [−δ,1]. Expiration by itself does not alter a physical constraint. Replace the oldest mark when a choice is needed.

On a private member of a marked triple paired with a fresh item, always miss, independently of the guard. Remove the mark. The two surviving members become a pending pair. The actual ΔW=0, Δk=−1, Δl=−3 and ΔD′=ΔC′=δ. Hence ΔD̂=ΔĈ=0. No P₃ creation is counted. This includes immediate tests and tests delayed by unrelated queries. A slightly stronger rule may spend an available mark to cancel any unmarked isolated triple on the same query. Just expire a mark elsewhere. The two modified changes are again zero. For the batch guarantee below use only cancellations of the marked target itself.

Retire marks on triples actually removed or made nonisolated by any other step. A forced skip or a touch settled using another restriction that leaves the triple unchanged does not retire it. Each such retirement reduces the change of D̂ relative to D′. For Ĉ it cancels the isolation credit that would have come from losing that triple in h′. Check this last point against the actual policy.

* A private singleton on an isolated triple or a same-group subpair removes it. The earlier lower estimates only bounded new isolations and did not spend the negative change in h′.
* A link to another group, direct overlap or promotion to a genuine path leaves a nonignored incidence at the affected triple. The same is true if the other member came from a marked free path. The funded demotion makes a nonignored path. No earlier estimate claimed a gain for the loss of isolation.
* A fresh-origin one-sided link would leave the triple in h′. The only rule making such a link directly at a marked isolated triple was P₃, now intercepted. F₊ operates on a four-set. A replacement at a shared label or a port cannot select an isolated triple for its removed side. When used as the other group, a previously isolated triple acquires a nonignored connection.

Thus the increments of the modified variables meet the earlier bounds. The range proof and counter prices are unchanged. Each mark is attached to an actual isolated triple, so f≤h. No physical clause or stopping mean is changed by a mark.

## 3. Result

Write B for the left side of the final inequality in FOUR_ENDS with the residual counts on the new prefix. At termination the old score with C′ is the tracked score minus λδf. Hence

    B + λδ f_stop ≥ a + (Δ+S)/2 − (1/2)log₂(1+R) − O(1).

In particular λδ<.0225. The loss is charged once per mark remaining at the stop, not once per cancellation. The earlier slack on h can still absorb the packet error. Choosing H=o(d) makes this additional loss sublinear. No assumption that a test frees space before hitting capacity is needed.

With capacity H, any batch of at most H free triple hits begun with no marks and followed by mixed queries on those triples, in any order, before further free triple hits, has all of its still-isolated marked targets cancelled. For the repeated example in §1 even H=1 suffices. The first mixed query changes answer, so one cannot infer the tester's subsequent queries from the previous hit transcript. There is no recurring six-label loss from that forced sequence.

There is a genuine tradeoff. With finite H an adaptive tester could build a larger backlog and select previously expired targets. With H≥d the cap is never binding on the simultaneous isolated triples at n≤3d, but the new term can then be linear at the stop. Other sources of mixed tests include already connected triples and triples created by shortening four-sets. The estimate does not establish a global bound on these cases.
