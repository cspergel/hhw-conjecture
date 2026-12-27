# Removing triangles from the residual obstruction list

Unreviewed research draft. This strengthens SPLIT_GAP and INDEPENDENT_COMPONENTS. The small graph lemma uses exact finite enumeration in test_universal_graphs.py. The underlying weighted policies are those of HALF_PRICE and its dependencies.

## Proposed statement

At each feasible history form the minimal residual positive family as in GLOBAL_EXITS. The only configurations required here are a minimal pool of size at least three, an **induced** path on four vertices or an induced four-cycle in the pair graph. Count packings on individually ambiguous vertices as in AVERAGED_CONFIGURATIONS. If the maximum path sum of their packing sizes is o(n²), then for 2d<n≤3d,

    T ≥ n − o(n).

In particular, for a proportional saving one path must contain linearly many histories with linearly many disjoint copies of one of the following three templates after restriction: positive triples, induced four-vertex paths or induced four-cycles. As in INDEPENDENT_COMPONENTS each template comes with a linear free count buffer. There is no triangle alternative. This does not yet rule out the three remaining families.

## 1. A hidden clique

Require all pairs in a set of m≥2 labels positive. This means at most one good. Reserve m−1 defectives and one virtual slot, booking m−1 future tests. On a query containing at least two members follow the forced hit. Otherwise on the first nonforced query touching a member, fix that member defective and redeem one test. The remaining set is a smaller hidden clique, or a released slot at size one. When several cliques are touched choose just one. All older requirements covered by a clique edge remain covered by a fixed defective or a remaining edge. A stronger clique restriction than was originally queried is allowed.

At the terminal comparison let U be the outstanding credit and g the good count among virtual and free slots. If g≥1, at least U more tests are needed. To see this, if g is at least the number of cliques put one good in each, with any surplus outside. On each nonforced touch choose one queried candidate defective in a group with at least two candidates, answering positive. The possible good in each group cannot be determined while two candidates remain. If there are more cliques than goods, designate g−1 cliques with one good each. The other cliques together contain just one good among all their positions, and the exterior is defective. Use this union as one more group. There are at least U eliminations to make in total, since each group of size m needs m−1. An OR containing two candidates of a group is already positive, and an OR meeting several groups needs to eliminate just one candidate to be positive. Known goods can be deleted. This proves the comparison including g=1. No such statement is made at g=0. With no pending cliques the bound is trivial.

An independent minimax search in test_universal_graphs.py checks all 181 cases on two through eight labels with at least one nontrivial clique, allowing free labels as singleton parts and every feasible positive good count. It searches all OR pools subject to the binary leaf capacity bound. It also checks exact equality with n−1 for one good and with U when all slots are good.

## 2. Terminal graph and cost

Write M for the epoch cap. After removing negative labels, singleton positives and supersets, take a minimum set of r labels meeting all configurations in the proposed statement, with no ambiguity restriction for this ordinary calculation. Fix those labels defective. The remaining graph has no induced four-path or four-cycle. Every connected induced subgraph has a universal vertex. Indeed for adjacent vertices the closed neighborhoods are nested, since private neighbors on both sides would give a forbidden induced graph. A maximum-degree vertex thus sees every vertex at distance two and is universal in a connected component. Recursively deleting a universal vertex gives a rooted tree representation with edges precisely between ancestors and descendants.

After the r deletions, certify all edges by fixing labels defective, making vertex-disjoint hidden cliques and retaining disjoint forks (two incident edges). Forks kept as such must actually consist of required edges. Hidden cliques can strengthen the family. In the low range below .70 retain only identical input forks and permanently fix other centers where necessary, as specified in §3. Price each fixed defective at a, each clique of size m at (m−1)(a−1), and each retained fork at a−b/2, where b=1−u and a=1+2u. Unconstrained labels cost zero. If D denotes the net increase of fixed and reserved defectives, P the new credits and Δ the change of fork count, the terminal price including singletons and the r exceptional fixes, less the input price, equals aD−P−(b/2)Δ.

In all regimes leave an unchanged, separate input fork intact. This includes the small-slope case in which its incoming auxiliary price may be lower than the displayed price. Its incoming and outgoing contributions cancel.

## 3. Deterministic policies through u=5/7

Run the same unrestricted auxiliary policies as in HALF_PRICE. Do not append any fictitious tests for this proof. Pay for the f forced singletons and all other auxiliary fixed defectives used on the residual graph from their fixed-label terms. Then delete the vertices they cover. A remaining edge with neither endpoint fixed defective must be an actual auxiliary pair, by setting both endpoints to zero and the other unfixed bits to one. A fixed good endpoint would already force its neighbor defective. Thus the graph that remains has maximum degree two and is an induced subgraph of the graph in §2. Its nontrivial connected components are just single edges, forks and triangles.

On a single edge book a pair. An auxiliary pending pair already costs a−1 net. For an active edge at u≥.5, take its unit clause and the endpoint charges in ADAPTIVE_BLOCKS or CHAIN_PRICES. In CHAIN_PRICES a single active edge might lie inside a longer path whose free-end price R is below ρ. A missing endpoint contribution can be taken from another incident clause at a degree-two end. Since an active edge is never isolated, there is at least one such end. Use up to 2ρ at the sole degree-two end if necessary. Budget details follow below. For u≤.5 a unit clause suffices.

For a remaining fork use the terminal fork argument of LOWER_CARRY or CHAIN_PRICES. In the lower regimes a new fork without a surviving original discount can be paid at full price a by two unit clauses plus ρ per end where applicable, and its center fixed. For a triangle book a clique of size three. Its three unit clauses suffice since 2(a−1)≤20/7. Its vertices have no spare incidence.

Here are the details ensuring disjoint charges.

* For the middle policy of LOWER_CARRY, the active-edge demand per missing outside end is ρ, including on single edges. Clauses not selected in the graph pay at most 3ρ. With the mark discount bounded by b/2, a spare marked edge pays its discount too since 1−2ρ≥b/2. If both edges of an intact mark are used they belong to a single fork or triangle. In the latter case 3−b/2≥2(a−1) for u≤.70. In the former case the underlying input fork might have additional literal neighbors before the auxiliary fixed vertices were removed. It can be retained after their removal: the old fork edges are exactly its two surviving edges. This remains an identical input fork, with its discount. If an input fork was an isolated component before these removals, simply keep it, charging its reserved price as detailed below.
* For the pair-only active policy, the mark discount σ=2−a+δ of LOWER_CARRY is at most b. A spare edge covers it. If both edges are used in a triangle then 3−σ≥2(a−1). In the isolated policy through u=1/3, an untouched fork pays 4u, enough to book a single remaining edge at 2u or keep the entire fork at its initial price. It cannot be part of an unpaid triangle. A touched fork loses its discount as in LOWER_CARRY. For a separate original fork, if any of its labels were fixed defective by the auxiliary policy the fixed-label price a suffices to retain it, otherwise the two required edges have the prices just described. The same convention of keeping the two original edges after deletions is allowed when the component was not previously separate.
* In CHAIN_PRICES there is no mark. A free leaf of an unpaid fork contributes R and a degree-two leaf draws R from its other clause. A single edge with two degree-two ends draws ρ at each. With one free end it draws 2ρ−R from the other clause. No spare clause supplies more than 3(2ρ−R)=3(ρ+η)≤1. A selected clause cannot be such a spare for a different component, since selected components are vertex-disjoint. For a separate input fork already hit by a fixed defective, use that fixed price to keep the fork instead.

In these arguments first set aside separate original forks as just described. If both their edges are paid by auxiliary clauses, reserve the clauses normally. If a fixed price pays for one, its auxiliary marked edges, if any, are spare. In the isolated policy do not charge a lost-fork discount for a retained input fork. Whenever a retained edge subset consumes less than the untouched price, any residual price is surplus. Thus with t ordinary tests and G negatives the policy gives

    t+P ≥ aD+bG−(b/2)Δ−3r.                                  (1)

For u≤1/3 an untouched input fork with just a subset of its edges used deserves care. If the graph reduction leaves a single edge and not a retained fork, its price 4u would pay 2u for the pair but the lost-fork difference requires an additional adjustment. The incoming price 4u is at most a−b/2, which is favorable on the input side. The output pair costs only 2u. Hence the inequality follows by subtracting the larger input price as a weaker requirement, with identical cancellations for retained forks.

## 4. Graph probability lemma

Use s=.49046, R=(1−s)/s from BIASED_ANSWERS (unrelated to the path end price), x=s^a and p from that note. Set r₀=1.0322 in the short interval of SPLIT_GAP and R elsewhere. Then r₀≤R, and in the short interval r₀≤R s^.009.

For each connected terminal component with m edges other than a bare fork there is a certificate of price C such that its independent product probability is at most

    r₀^m s^C.

A bare fork is always retained, with equality for R² s^(a−b/2). An isolated vertex is free. We give the proof to delimit the finite calculation.

For sizes up through six use test_universal_graphs.py. All rooted trees up to six vertices are generated as multisets of smaller rooted trees. At each root try completing its component to a clique, or fixing the root and using the child plans. Bare forks use only the fork plan. For plans with f fixed labels, k booked credits and j retained forks the weight s^C is x^(f+k) s^(−k) (F₂/R²)^j, with x^5=s³(F₂/R²)^4 since 5a=3+4(a−b/2). On intervals of p of width .0001 from .114 to .1842 use the exact graph mass at the right endpoint and the plan at the left. Both increase in p. The mass is p times the product of child masses plus (1−p)p^(n−1) for n vertices, since a good root forces every other bit defective. The interval includes all needed p, with p>.184 in the short case. The stricter factor is used for every interval starting at or above .184. The script checks 24,570 inequalities with integer or rational arithmetic.

For n≥7 a complete graph has mass at most n p^(n−1). The clique plan works since p≤R x and n(Rs)^(n−1)≤r₀^(n choose 2), verified at seven and then by ratios. Otherwise fix a universal vertex. Write d₁=n−1 and let A be the product mass of the child forest. Its independence number is at least two. Fixing all labels outside a maximum independent set defective shows A≥p^(d₁−2), so the total probability divided by pA is at most 1+pq≤1.151. The d₁ incident edges cover this factor since r₀^6≥1.151R. If a child component is a bare fork, independence is at least three because another vertex lies outside that component. The factor becomes at most 1+qp²≤1.029. To pay for all bare fork children it suffices that r₀^d₁≥1.029R(R/r₀)^(2 floor(d₁/3)). This holds at six and continues by ratios. All numerical comparisons use the smaller r₀ in the test.

## 5. Probability blocks

In the terminal graph let m count all edges outside bare fork components and j count the bare fork components. Write C₀ for the total plan price of the other components, including any forks created inside those plans. Use Δ₀=j−c only for this calculation. The true change Δ used in the potential still includes every retained fork.

In SPLIT_GAP replace the variables by

    e=i−f−2Δ₀−m,    U=G+f+3Δ₀,
    C=af+(a−b/2)Δ₀+C₀+bG.

Every distinct edge has a source so e≥0. The graph lemma replaces the previous mass factors and yields

    E[C−t] ≤ .000032 E[G] − K/τ − .03 E[e] − .009 E[m].

The mean correction uses only the j bare forks. All sources for the other m edges are disjoint from them, so only the e unused sources can force a center at the expense of its leaves. The label counting upper bound remains valid since U counts fewer required positions. In the lower bound for E[U], use C₀≤am, as each plan charges at most a per edge. This follows by induction for root fixing or clique completion. The penalty in (3) of SPLIT_GAP is now at most 10e+4.5m since 2.471+.8·2.429<4.5. Thus .0017 times the second inequality (6) still absorbs the m cost, since .0017·4.5<.009. The same tail argument gives (1) with an additional one-unit loss. Outside the short interval the direct mass estimate with rate R suffices.

## 6. Bounded changes and conclusion

Use M=2L and start epochs with k,g≥1000M. The input consists of c disjoint forks and hidden cliques, plus ordinary free labels. For G≤20M an ordinary prefix has an exact completion by taking at most c+G+M witnesses before exceptional deletions. Removing one endpoint per new positive suffices to leave no obstruction. Old components affected by negatives, singletons, r or endpoints of new pairs number at most 3G+4M. Every unchanged old fork remains intact. All modified vertices are among their at most 3(3G+4M) positions, at most 2M new pair endpoints, at most 2M remaining new singleton or exceptional labels and the new negatives. Thus D, |Δ| and G are each at most 300M and all reductions are feasible. D≥0 since the original disjoint forks must still be hit. No artificial clique creates an accessible edge. An earlier positive covered by a hidden edge keeps either a fixed witness or a hidden edge until its redemption. Consequently the ordinary graph is induced on accessible labels and its induced obstructions are literal.

The potential and averaging proof in HALF_PRICE and AVERAGED_CONFIGURATIONS now has the same o(n) error for L=o(n), or errors bounded by an arbitrarily small fraction for sufficiently small fixed L/n and H=√(L/n)n. The original slot stop needs one modification. We always have g≥1 at the stop by the reserve and bounded change, or by the initial assumption. Use §1 to pay all pending credits. If g<1000M the last step started with y≥−.70H, since slope zero removes no goods. As in LOWER_CARRY, v_end≥−.70H−.5 c_start−20M and c_start≤(l_end+600M)/2, giving l_end=O(H+M). Otherwise k<1000M and l_end≤3000M+V_end+H/2. This proves the stated conditional asymptotic estimate. For the independent component extraction use the same argument as INDEPENDENT_COMPONENTS. Induced four-paths and four-cycles have no triangle or additional minimal pool internally. This last conclusion concerns restrictions of the feasible family, not a proof that such residual families are expensive enough.
