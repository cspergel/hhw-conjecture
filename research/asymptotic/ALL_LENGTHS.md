# Arbitrary paths of positive pairs at the critical probability

Local unreviewed research draft. The matrix calculation in §1 stands on its own. The adversary in §§2–7 assumes the initial reduction, packet and network estimates of the accompanying drafts. It replaces the path rules and prices of EVEN_PATHS and RETURN_CYCLES. No claim of priority or of a solution to the conjecture.

## 1. Exact path replacement

Write p=(3−√5)/4, q=1−p. For independent bits of parameter p, a positive edge forbids adjacent zeros. Each real edge gets one unit of score in addition to the base-two log probability of success. For a path of m≥1 edges with private interior, fix both endpoint bits i,j. The factor contributed by the path, including the m credits but excluding the probabilities of the endpoints, is

    K_m(i,j) = (A^m)ᵢⱼ / πⱼ,      A = [[0,2p],[2q,2p]],     π=(q,p).

Indeed a transition includes the probability of its arrival bit. The last such probability must be divided out. Since 2p+4pq=1,

    A² = 2p A + 4pq I,      K_(m+2) = 2p K_(m+1) + 4pq K_m.

Thus every K_m is a convex combination of K₁,K₂, with coefficients independent of i,j. For any surrounding constraints that avoid the interior, condition on the exterior and sum. The weighted success probability is the same convex combination. This remains true for multiple paths by successively expanding each one. No approximation or penalty depending on length is needed.

Consequently the network estimate of EVEN_PATHS §2 applies to paths of arbitrary length between **distinct** triples, including parallel paths, and to paths with just one attached end. Use .260 per outside endpoint, or .226 for a distinguished endpoint, and .003 per nonisolated triple. Use the common weaker price also on the length-two alternatives. In the expansion the endpoint slots, linked vertices and distinguished counts are unchanged. In particular the old .182 loss per three-edge path is unnecessary. The replacement applies only to the product-measure probability term, after using the actual graph for the conditional mean and fixed-total layer calculation.

A path with neither end attached will be called a free path. We retain only free paths of length at least three. Their factors, averaged over both endpoints, are convex combinations of the length-two and length-three factors. Their log scores are at least −.389, covered by the two endpoint prices. A separate simple cycle of m≥4 pair edges contributes

    log₂ tr(A^m) = log₂(1+(−4pq)^m) > −.137,

since the worst length is five. No other constraint may touch those cycle labels.

## 2. State and conventions

Use NO_OPENING §§1–3, including its initial reduction, pending pairs, free counters and stop. All changes below are in the final phase. Triples still overlap directly in a forest. Positive pair edges form disjoint paths and separate cycles. A path end is either a port in a triple or an outside endpoint. A path may never connect a triple to itself. Each path interior belongs to just its two adjacent edges. Actual pair edges, not paths, are counted in W. No query is skipped merely because it contains the ends of a path of length greater than one.

As in EVEN_PATHS, ignore fresh-origin dangling links only when computing h′ and the history potential C′=k−l/3−δh′. These links arise from P₃ and F₊. They retain their origin and any distinction only while attached at the original position, including extension to length two by a fresh item. On promotion to a genuine path or removal of the original attached triple they lose those flags. Use actual isolation h for the packet argument. Write σ for the number of retained separate cycles and use

    D′ = k−l/3−δ(t−e+σ)

for the crossing and all guards, where e counts direct overlaps. Since t−e≤t and 3t+4σ≤2l, D′≤5 still gives k≤(1+2δ)l/3+5. A hit opening a separate cycle removes one defective and decreases σ by one, so D′ decreases. Forming a separate cycle in place of a triple cannot increase D′, since removing one vertex lowers t−e by at most one.

Clean up free paths of length one by the pending-pair rule and of length two by voluntarily fixing the middle defective. Count each by c. Both operations consume two outside ends and have ΔW=−1/3 and Δ(k−l/3)=−2/3. An isolated label with no remaining clause is just free. When cutting paths, count by s each newly exposed outside end of a nonempty segment, even if immediately cleaned up. Count by z a previously outside end consumed without cleanup, including an end becoming internal or attached. In a shortening that simply replaces one outside end by another count neither. Keep previous flags only as specified above.

## 3. Joins with no length cutoff

Preserve the priority for forced tests, pending blocks and four free items. Use the free-only and four-set rules in GLOBAL and FRESH_PAIRS. The new guarded misses in §4 precede the corresponding older moves. Otherwise a hit on a queried label in two clauses fixes that label defective and removes those clauses, counted by K. For a pair-path interior this cuts both incident edges. If either resulting segment has length zero, its far endpoint loses the edge incidence instead of exposing a new end. If that endpoint was outside count it in z. A cycle cut exposes both ends of one free path. A port hit deletes only the incident edge and its triple. Never fix additional path labels merely because the path was long. Keep the same-group subpair rule.

On the remaining tests with an outside item use the following rules, with the eligible NO_OPENING cancellations first.

* At width at least three, if two private positions from distinct groups occur, link them. Otherwise select three items including an outside end as in EVEN_PATHS. If the selection includes both ends of the same free path, close that path instead by the queried edge on those two ends alone. Its length was at least three. Otherwise require the selected triple, promoting its outside ends to ports. At most one private position creates a direct overlap.
* On an outside singleton, miss it and fix its neighbor defective, counted by L. For a one-edge link delete the attached triple too. For a longer path remove the first two edges. A two-edge path then disappears, consuming its outside end. On an outside end paired with a fresh item, extend a one-edge path by the tested edge. For length at least two miss both and fix the neighbor defective, removing the first two edges. At length two count U if the old end was not fresh in origin. At greater lengths the replacement outside end is unflagged. In particular a free path that becomes short is cleaned up immediately.
* For a pair involving another outside end or a private member, require the new edge positive. Shorten a selected four-set first as usual. If the ends belong to the same free path, close it. If the join leads back to the same triple, use the return rule below. Otherwise simply concatenate, counting each consumed outside end in z. There is no limit on the resulting length.

For a return to one triple, take the two arms of RETURN_CYCLES §1, allowing arbitrary lengths and one private arm of length zero. Replace the old triple by the edge between the two positions and require the tested edge. This makes a separate cycle. Release the unused third position from the triple only. Count the one or two consumed ends in z. For a triangle use the deferred triangle of RETURN_CYCLES instead, counting this move by B. This earns three credits including the test, reserves two defectives and leaves one spare. All other cycles have length at least four and remain literal clauses. Count all creations of retained separate cycles, including free-path closures, by T₀. Write zⱼ for the number of z consumptions from joins, promotions and closures, including triangles. Thus T₀+B≤zⱼ.

All fallback R and R₂ moves disappear. An outside member paired with an occupied interior was already handled by the degree-two hit. When there is no outside member, retain the earlier rules on private members except as changed next.

## 4. Shortening a triple by a miss

Before the ordinary hit or miss on the following queries, use this optional rule, always taking it when eligible. Give the existing neutral NO_OPENING cancellations priority. Require D′≤−1. Work with existing triples only.

* A singleton shared directly by two triples shortens both by a miss.
* A singleton private member shortens its triple by a miss.
* A private member paired with a free item shortens its triple by missing both.

Replace each shortened triple by its two-member positive edge. Permit this when at most two of the remaining positions were private for the singleton cases, or at most one for the mixed case. Require that every old path incident to a removed triple on these positions leads outside or to a surviving triple, and that the resulting concatenations do not connect a triple to itself. Old direct overlaps with surviving triples become attached path ends. These conditions ensure the new edges produce paths, not cycles. Otherwise use the earlier rule, including the old L forcing move when appropriate. On such a forcing move the port again deletes just its own edge and the triple. Do not use the separate J or X construction from ODD_PATHS.

Let J₁ count these singleton shortenings and J₂ these mixed shortenings. Each remaining private position becomes an outside end in s. Old outside ends of concatenated paths are still outside, but any origin flag on them is removed. Write w for the number of distinguished ends losing distinction without being counted in z or cleanup, including any such loss when an attached triple is removed by other rules. A distinguished path always has length at most two. Thus mere detachment without concatenation produces immediate cleanup. A port hit on such a path consumes its end in z or cleanup. Only the new shortenings can incur w and w≤2J₁+J₂.

For either singleton ΔW=2/3 and for the mixed miss ΔW=1/3, since the number of clauses is unchanged. The change of k−l/3 is positive. No surviving neighbor becomes newly isolated in h′, because every old connection is replaced by a nonignored one. The direct component count decreases by at most one, so the change of D′ is at most 2/3+δ<1. The guard leaves D′ negative. The existing D′≤0 cancellations still leave D′≤δ, so the free-counter bound of NO_OPENING is unchanged.

## 5. Local charges and feasibility

Use K and L with the preceding modifications. A K or L removes at most two adjacent triples. For K the sum of s and the number newly isolated in h′ is at most four. For a port hit the deleted edge can expose a segment end or isolate its far triple, and the removed triple has two other positions. An interior hit has only two sides. For L this sum is at most three as in GLOBAL. On a private singleton the forced port can expose one segment, leaving only one other position. If it instead forces a direct overlap, only the other triple can have ports. On an outside singleton at most two other positions can expose ends. In particular s≤2 for L. A triangle or a retained return cycle affects at most one unused position, with s plus newly isolated count at most one. Closing a free path has no such position.

The earlier K,L changes of W and k−l/3 still apply. A retained return has ΔW=0 because two edges replace one triple for one test. A free-path closure also has ΔW=0. B earns ΔW=1/3 and Δ(k−l/3)=−4/3. For C′ use the isolation bounds above. The rate for L can be raised to .238+.022s, since

    1/3−.083/3−.0225(3−s) ≥ .2381+.022s.

The changes in the actual conditional mean are bounded independently of path length. Concatenation adds just one edge. Each shortening deletes at most two triples and adds at most two edges. No long path or retained cycle is contracted. A deletion removes at most two principal clauses and four free paths of length at most two on cleanup. A return changes one triple and two edges plus at most one short cleanup. These changes fit the 50-unit mean bound in ODD_PATHS §3. The same minimum hitting set and padding argument applies. Any pending triangle uses just the deferred construction of RETURN_CYCLES. This verifies why treating a long path by the transfer matrix is reserved for the terminal probability calculation.

## 6. Result

With the NO_OPENING hypotheses and notation for saving a, initial misses S and Δ=3d−n, the following expression is at least a+(Δ+S)/2−O(1) on the modified prefix. Write z₀ for nondistinguished z events. The subcounts z₀ and zⱼ can overlap.

    .260P₃ + .238s − .518K − .238L − .096c
      − .226z − .034z₀ + .001zⱼ
      + .161T₀ − .160B + .023U
      − .650J₁ − .325J₂ + .034w.                              (1)

To verify it, first use the old terminal prices .226 and .260 on all outside ends. There is no V debit. Charge .137 per retained cycle creation for its possible terminal cost. The return isolation debit is at most .023−.022s. Triangle gain exceeds .165+.022s. K earns at least .520+.022s. Cleanup costs less than .3895 and U less than .0225. Keep the .226 payment per F₊ from FRESH_PAIRS. The remaining two identities or inequalities are

    u+2c+z=P₃+F₊+s,
    F₊−u★ ≤ (z−z₀)+c+w.

Here u★ counts surviving distinguished ends. Each cleanup removes at most one distinguished end since a distinguished link has not been joined, and two formerly distinguished arms joined by a shortening lose their flags at that step. The price minus .226F₊ is therefore at most

    .260(P₃+s)−.486c−.226z−.034z₀+.034w.

After adding the cleanup debit .390c the coefficient is −.096c.

For uniformity of the error include h,v,b,K,L,c,T₀,B,J₁,J₂,zⱼ in Z, the sum of these counters. All have slack at least .0001 per unit in the stated estimates including .001 reserved per zⱼ. For the live labels, u≤3v+8Z. There are at most 3v outside ends on paths attached to triples. A free path can arise from a deletion, a shortening or a cycle cut, at most four births per such move. Joining two free paths decreases their number. A shortening of two dangling arms can create a free path even without a new s.

Let E be the sum over paths of max(0,length−2) plus the sum of separate cycle lengths. A fresh extension from length one does not increase E. Each join or closure increases E by at most six, and each shortening by at most ten. Cuts, ordinary link births, detachments, promotions and cleanup do not increase E. Thus E≤10Z. Path interiors and cycle labels together number at most E plus the number of paths, at most 10Z+3v+u. Consequently the stop gives

    k ≤ 100+μh+pl+3v+4b+u+10Z+3v+u.

The lower bound on k−l/3 is at least −2−2Z by the same free counters as NO_OPENING. Hence (1/3−p)l≤102+50Z. This absorbs the uniform o(l) terminal loss into the positive slack, as before.

## 7. What remains

Collect s separately by move. A J₁ supplies at most two new ends and loses at most two distinctions. A J₂ supplies at most one and loses at most one. Even allowing both maxima at once, their net contributions are negative. A K with at most two exposures or an L with at most one is nonpositive. A free-path closure has no exposure. Each retained return is paid by its z consumption except for a possible detachment at the third position. Each U consumes one nondistinguished z. Discarding nonpositive contributions gives the necessary bound

    .260P₃ + .196K₃ + .434K₄ + .238L₂ + .174T₁
        ≥ a+(Δ+S)/2−O(1),                                    (2)

where T₁ counts retained returns exposing a new end. The return coefficient uses .161+.238+.001−.226=.174. A triangle is paid even with a detachment. No test joining two arms of different groups is directly charged. The remaining cases include tests that create a dangling link on a triple, concentrated releases of several endpoints, and returns with a third-position detachment. A structural exclusion of these events is missing.
