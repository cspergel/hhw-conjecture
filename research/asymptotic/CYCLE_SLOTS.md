# Four-cycles and complete multipartite graphs with parts of size two

Unreviewed local draft extending UNIVERSAL_VERTICES. All notation and the conditional nature of the lower bound are as there. The changes below apply together. No priority claim.

## Statement

Use the same packing statistic on ambiguous labels, now counting only

* inclusion-minimal positive pools on at least three labels,
* induced four-vertex paths of minimal positive pairs,
* induced K₂,₃ with zero or one additional edge inside the three-vertex side.

Here the two-vertex side must be independent. Write J for the maximum path sum of packing sizes. Under J=o(n²) and 2d<n≤3d the proposed bound is T≥n−o(n). These five-vertex patterns both contain an induced four-cycle, so the new statistic never increases. No separation on optimal trees is asserted.

## Graph characterization

A graph avoiding the three forbidden induced pair graphs is built by disjoint union and adding universal vertices, with single vertices and complete multipartite graphs with h≥2 parts of size two as basic blocks. Write B_h for such a block. In particular B₂ is a four-cycle.

Here is a proof. A connected graph without induced four-paths, on at least two vertices, has disconnected complement. For a noncomplete graph choose a maximal proper subset inducing a disconnected graph, starting with any nonedge. Each exterior vertex has a neighbor in every component by maximality and connectedness. Partial adjacency within a component gives an adjacent neighbor and nonneighbor there. Together with the exterior vertex and a neighbor in another component they form an induced four-path. Hence every cross edge exists. Complete graphs satisfy the claim directly.

Now take the connected components of the complement. A singleton gives a universal vertex. Otherwise every component has a nonedge in the original graph. If any component has size at least three, its connected complement within that component contains a two-edge path, possibly with a chord. The three vertices have at most one original edge. Together with a nonedge in another component they induce a forbidden five-vertex graph. Otherwise the original graph is B_h. Recurse on smaller graphs. Conversely each forbidden graph is connected and has no universal vertex. None occurs inside B_h since every vertex there has only one nonneighbor.

## Payment for a block

In B_h all good labels belong to a single part. Reserve 2h−2 defectives and two free slots and book h−1 future tests. For a query meeting different parts the answer is forced positive. On any other nonforced touch select one touched block and fix its touched part entirely defective, answering positive. This redeems one credit and leaves B_(h−1), releasing two free slots when only one part remains. Every original cross edge remains hidden or has a fixed witness. If the query touches several kinds of pending groups one redemption suffices. No ordinary test uses a still hidden physical label.

At the terminal comparison of UNIVERSAL_VERTICES §1, first fix ordinary fork centers and count the other labels as free. Let g≥1 be the good count. If there are enough goods to assign at least one to each hidden group, do so, giving a block at most two and a clique at most one. Place any excess on free labels. With one good in a group the old singleton elimination argument works. With two in B_h the possible assignments are the h whole parts. A query touching two candidate parts is forced positive. Otherwise eliminate a touched candidate part by a hit whenever at least two remain. This requires h−1 eliminations. A query involving several groups only has to eliminate one candidate in one unresolved group to answer positive. Determined statuses can be substituted.

If there are fewer goods than groups, give g−1 groups one each and put one good in the union of all others, fixing the exterior defective. The union requires its size minus one eliminations, at least the sum of its credits. Thus all outstanding credits are justified even with one good overall.

## Epoch bounds

Use the new obstruction family in choosing exceptional witnesses. After auxiliary fixed vertices are removed the degree-two graph of UNIVERSAL_VERTICES §3 can now also have four-cycles. No longer cycle or longer path can survive since each contains an induced four-path. In a four-cycle the four unit clauses have no other incidences. At most one input mark lies in the cycle since marks use three disjoint vertices each. Its net price must pay 2a−1.

* In the isolated regime an unpaid cycle cannot occur.
* In the pair-only regime the available price is at least 4−b≥3 and 2a−1≤3.
* In the middle regime 4−b/2≥2a−1 since b≥.30.
* In the chain regime 4≥2a−1 since u≤5/7.

No spare incidence from this cycle is required elsewhere. The remaining deterministic charges are unchanged.

For the probability lemma use price C_h=(h−1)(2a−1) and edge count m_h=2h(h−1). Independent mass is

    A_h = p^(2h) + h(1−p²)p^(2h−2).

Indeed only one part may fail to be entirely defective. At h=2 the rational interval check gives A₂≤r₀⁴ s^(2a−1). For h≥2,

    A_(h+1)/A_h ≤ (1+1/h)p² ≤ 1.5 R² x² ≤ r₀^(4h) x²/s,

using x=s^a and p≤Rx. Thus the same estimate holds at every h. The remaining new connected shapes through six vertices are a four-cycle under one or two successive universal vertices, or a four-cycle and an isolated vertex under one universal vertex. Fix these universal vertices and use the block plan. The script checks the four shapes on all 702 parameter intervals with rational arithmetic. At seven or more vertices the universal-vertex induction of UNIVERSAL_VERTICES §4 applies unchanged when the graph is not itself a block. Its bare-fork child correction only uses independence number and child sizes. The price bound C_h≤am_h is immediate. Consequently the split estimate in §5 still applies with all block edges counted in m.

All new blocks use only modified positions since separate old forks persist. Their reservations and credits fit the same changed-label bound. Redeeming a part keeps both virtual slots, so neither the slot count nor the remaining defective count changes at redemption. For the ambiguity or extraction argument choose one surviving part in each block for its two slots and fix all other parts defective. The proof of §6 thus applies with the new statistic. For independent extraction, if a five-vertex support contains a minimal positive triple, use that triple instead, fixing the other positions defective. Otherwise no further internal minimal pool exists since an independent set has size at most three. Keep the five-vertex pattern intact. This gives the same linear free count buffer as before.

## Checks and limits

Two obvious ways to continue fail even with the full rate R. For K₂,₃ at b=2/7 fix the two-vertex side. Its price 2a would require p²+p³−p⁵≤R⁶s^(34/7), which fails already at p=.1841491, below the actual p. With the extra edge, at b=0 fix the two-vertex side and book the remaining edge. Its price 3a−1=8 also equals the whole-clique completion price. Yet p²(2p−p²)+p³−p⁵>R⁷s⁸ already at p=.1155328, below the actual p. Both masses follow by inclusion-exclusion on the two sides being entirely defective and are increasing as probabilities of increasing events. The script checks these failures exactly. They disprove only these particular estimates.

test_cycle_slots.py checks the characterization on all 32,768 labeled six-vertex graphs, 2,808 rational price comparisons, the ratio bound, 89 exact terminal problems through nine labels involving cycles and possibly cliques or free labels, and the two-good problem for B₃ through B₆. These are finite checks. The asymptotic argument depends on the earlier policies and remains unreviewed.

A proportional saving would now require many positive triples, induced four-paths or one of the two specified extensions of a four-cycle, in the restricted-family sense of INDEPENDENT_COMPONENTS. This leaves all those possibilities open. A plain four-cycle alone no longer explains a proportional saving.
