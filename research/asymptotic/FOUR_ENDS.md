# Replacing a padded four-end hit by a positive pair

Unreviewed addendum to PADDED_ROTATIONS, using the same conditional setup. The coefficients below refer to a modified transcript. There is no .434 term in this version. Instead the most expensive individual test on the new list costs at most .260. The argument does not exclude a linear number of such tests.

## 1. Which queries reach the rule?

Use the earlier cheap subset choices, guarded rules and the two-fresh-item operations first. If more than one degree-two hit remains possible, prefer a hit with at most three exposures over one with four. Keep those cheaper hits under the earlier accounting. Otherwise suppose x is about to be fixed on a padded test exposing four ends.

Only a directly shared x can do this. Its two triples A and B have four ports besides x. In particular A,B form an entire component of the direct forest. If another queried item y is also a degree-two label, it too must be such a shared label with its own disjoint pair of triples. It cannot be in A or B. Prefer such a y. Otherwise prefer a queried degree-one item. Only if neither exists use a queried ordinary free item. In this last case the test is exactly x and one free item, by the previous subset choices.

Call a side of x blocked if its two ports are joined to each other by an even-length self-link. If both sides are blocked, use the hit at x. This releases two marked even paths paid exactly by the hit, as in PADDED_ROTATIONS §3. If y is another shared item with both sides blocked, use that hit instead.

## 2. Preparing a shared item

On an unblocked side A of x replace its triple by the pair of its other two positions. The new edge concatenates the two arms. If they were the same self-link, a separate even cycle results. Otherwise the concatenation joining two ports has length at least three, including when it leads back to one surviving triple. Any earlier dangling end that survives this operation on a different path loses origin and distinction. If distinguished, charge .034 when the flag is lost. At most one such flag can be lost per side. This leaves x a private position in B. There is no requirement that the pair replacing A be queried. Its positive constraint is a strengthening of A.

Use the following joint restrictions, imposing a positive tested pair xy in every case. The restriction is a subset of the real hit and implies all the old triples. When several clauses change, impose the restrictions simultaneously and simplify only the final graph.

* **Another shared item.** Prepare both x and y, one unblocked side of each. Join x and y by the new tested edge. Their two surviving triples are distinct. The two prepared sides can interact via old paths. If these paths give a joint cycle, it uses both new preparation edges and two old paths, so has length at least four. A cycle using only one preparation edge must be even. Any joint cycle of odd length costs at most .137, and then there is no distinguished loss because all four ports of the prepared sides were used in the cycle. Otherwise at most two distinctions can be lost. No short free path is created. A new path returning to a surviving triple has length at least three.
* **Private item.** Prepare x. Use xy as a genuine link to the other group, shortening that four-set if needed. The private item cannot be in either triple of x. At most one distinction is lost.
* **Outside endpoint.** If y leads to one of the two sides of x, prepare that side. It is unblocked because one arm goes outside. In this case the new edge joins x to that arm and then through the preparation edge to the second arm. A path returning to B has length at least four. Otherwise prepare any unblocked side. The new connection leads from B to another group or to an outside end. Consume y in z with its original status. A consumed distinguished end is not charged twice. Use the funded demotion rule of FREE_PATHS for a marked path. In either case the price of a lost flag, if any, is at most .034.
* **Free item.** Prepare x on an unblocked side without a distinguished arm if possible. Attach the fresh item to x on B, paying .260 for one new ordinary outside end. Designate this end nonignored, even though it was introduced with a fresh item. It never acquired a distinction. Its later removal uses the ordinary endpoint rules, including U if applicable. Count this separately from P₃. When neither side qualifies, take the hit at x as detailed below.

For the last fallback every side is either blocked or has a distinguished arm. A blocked side detaches a whole even self-link costing γ<.306 as in PADDED_ROTATIONS. On a distinguished side the short distinguished path is immediately cleaned up. The incremental debit is at most .390−.226=.164 because its old endpoint was already funded. The second endpoint exposed on that side costs at most .260. Even if the two nondistinguished positions on different sides belong to one path, charging both ends covers any ensuing cleanup or free-path price. Hence each side costs at most .424. The hit gives 2γ>.610, with no isolation. The net debit is below .238. This uses the direct score change, without also counting the old K or its exposure terms. The two-blocked case is fully funded as in §1.

## 3. Verification and bound

Before any four-set shortening, each preparation removes one triple and adds one edge. The positive tested pair adds one more clause, paid by the actual test. Thus ΔW=0. Each prepared side removes one direct leaf and one direct edge so t−e is unchanged. Separate cycle births can only lower D′. Four-set shortening has its usual nonpositive D′ change and zero W change. No isolation in h′ is created. In particular the replacement connection at x and, if prepared, y is nonignored in every case. A surviving attachment to either prepared side retains a nonignored link. Old direct overlaps outside these two components are untouched.

Count the operations in R of PADDED_ROTATIONS, including the possible double blocked hit. The modified ordinary outside births on free-item tests have their own .260 payment. They are not ordinary P₃ births in the count below. The changes add only boundedly many clauses, live path ends and excess path length per test. Include in R the creation cost of the uncharged even cycles for purposes of the length estimate, counting the real operation just once. The earlier O(1+Z+R) estimate, layer bound and stopping proof apply. In particular the proof of the conditional mean bound deletes the old clauses first and then inserts the new clauses so no intermediate label degree exceeds two.

Let B₂ be double preparations, B₁ preparations with a private or outside item, and B₀ fresh-item cases including their distinguished-side hit fallback. Exclude the fully funded two-blocked hits from all three. Retain F and I only for the original operations of PADDED_ROTATIONS. An upper bound on the sum needed to pay for the prefix is

    .260P₃ + .196K₃ʳ + .034F + .023I + .137B₂ + .034B₁ + .260B₀.

It must be at least a+(Δ+S)/2−(1/2)log₂(1+R)−O(1). The three B coefficients are worst cases. For example, a double preparation without a lost distinction or odd cycle has zero direct cost.

Let N count distinct tests appearing with positive coefficients, counting an overlap of F and I once. These two together cost at most .057 and every other category is disjoint. Consequently

    N ≥ (Δ+S+2a−log₂(1+R))/.520 − O(1).

In particular, since R≤n, a fixed fractional deficit Δ≥εd requires at least εd/.520−O(log d) such tests along this policy. No upper bound on N of the necessary strength is established. The unquantified constants and logarithmic error make this insufficient for the immediate strict boundary.
