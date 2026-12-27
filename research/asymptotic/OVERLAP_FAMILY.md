# Arbitrary overlap order for helpers ending in singletons

Unreviewed local draft. This removes the four-item ordering restriction of SHARED_ZERO when **every helper has one survivor**. In particular, multiple positive contacts may precede the first removal. Neither the number of helpers in the history nor their overlap multiplicities are prescribed.

## Additional physical qualification

Use the six selected positive sources on S from SIDE_RESIDUALS, each its final edge plus at most one extra. The extras are distinct and all clear by evaluation. No other positive meets S through the later of the last selected hit and the clearing of all extras. Delete positions already negative when reading each query.

Through evaluation, every other positive meeting an extra and every positive meeting a side position must contain at least one extra and at least one side position and nothing else. Side positions are disjoint from S and the extras. Require that each such helper have exactly one position remaining at evaluation. In particular there is no residual pair on the side set. All earlier alternatives remain available separately.

For example, take the positive {X,R,A,L}, followed by {Y,R,B} and the selected triple {X,u,v}, before any removal. Let X,Y,R,A eventually clear and L,B survive. The other selected hits can be interleaved subject to the conditions above. There is no choice of one position whose removal precedes all other contacts on the other three members of the first pool. This is the previously excluded order. The new proof also allows helpers containing several extras and several shared clearing positions.

## Reduction in the ordinary projection

As in SIX_SOURCES, a retained pre-epoch selected hit is already a direct pair and incoming forks meeting S are entirely selected. One can start with no direct edges or one fork in either orientation. Outside S, an incoming edge meeting an extra or a side position has a literal helper witness, hence one survivor and one position that clears. Retained ordinary helper hits keep their positions after stripping negatives. Omitted positives introduce no new constraints. Every retained helper must still end in a singleton.

If two retained helper sources share a survivor, take the unused-source payment of SIDE_RESIDUALS. Otherwise each survivor occurs in exactly one retained positive. Call it the private leaf of that helper. All other members are called companions and eventually test negative. Every incoming fork off S therefore has a clearing center and two private leaves. If it has any ordinary positive contact, the first hit on the center has probability at least 1/(1+pq) by the two-leaf bound. This covers the full cost. An extra at the center must have its selected hit still to come. An incoming fork with no positive contact is independent of the search and can be ignored. No incoming hit is charged.

For p > .164 use z = .50954 and q = 1−p. A retained helper of width at least five pays by the width comparison in SIDE_RESIDUALS. We may therefore restrict to one, two or three companions per helper. Each survivor is chosen from the evaluated history, but its privacy holds throughout the retained history. This relabeling does not condition any node probability on a future answer.

## Finite certificate

Run `python -B -m unittest test_overlap_family test_two_overlaps test_shared_zero`. The main search is test_overlap_family.py with forks disabled and no bound on the number of unresolved helpers. A state consists of

* d, the selected edges already direct,
* s, the selected edges whose extra is still active,
* h, a multiset of nonempty companion masks, one per unresolved helper.

The six low bits name extras by their selected edges, including future edges. Higher bits name side companions. Each helper also has its own implicit private leaf. Once the last companion is removed, its leaf is a detached forced singleton. It can be integrated out of all later probabilities.

A new selected hit can be direct only if its coordinate has no pending helper. Otherwise the selected hit must use that extra. To add a helper choose one to three companions, at least one an extra of an uncleared or future edge. Enumerate every subset of existing side companions as space permits and fill remaining places with fresh side companions. All fresh positions are interchangeable. Any active extra can clear after its selected hit. Any side companion can clear. Remove a cleared bit from every mask at once. When the last incidence disappears the name may be recycled. Repeated masks represent distinct leaves.

The row and column permutations of the six edges preserve the problem. The code also renames side columns by their incidences after row sorting. Ties may retain several encodings of the same state. Every transformation is an actual relabeling of rows, edges and side positions. No merging of distinct columns occurs even when their incidences agree.

### Joint mass and prices

Write C(d,s) for the probability of the selected clauses under independent p-bits on the five core vertices and six extra placeholders. Condition on the defective subset of s and use the 32-assignment core table of LIVE_PADDING. For a subset I of the m helper occurrences write B for the union of their companion masks. Simultaneous failure of those helpers forces all of B and their |I| private leaves good. Inclusion-exclusion gives the full joint mass

    Σ_I (−1)^|I| q^(|B|+|I|) C(d ∪ (s ∩ B), s ∖ B).

Each shared position is counted once in the union. At either grid endpoint with denominator D = 10000 the integer scale is D^(11+4m), since |B|+|I| ≤ 4m. Terms may alternate. Only the complete mass of increasing requirements is bounded by monotonicity.

For a hit, divide the new mass by the old with the scale adjustment. For a zero on a companion, let j masks vanish, U be the parent probability and V the child probability after dropping those masks. Conditional on the companion good the dropped private leaves must all be defective. Thus its pre-removal defective marginal is

    x = 1 − q p^j V/U.

For a lower bound on x use q from the low endpoint, p^j and V from the high endpoint and U from the low endpoint. The integer rescaling in zero() multiplies by D^(4j) before the private-leaf adjustment. Hits use opposite endpoints and outward rounding to millionths. Use (h_hit−z)² for hits and min(.006,max(0,x−z)²) for removals. Simultaneous zeros are processed sequentially as in HELPER_CHARGES.

### Why pruning is safe

1. Every unresolved helper has a last companion. Assign its private leaf to that removal, breaking ties within a miss by the sequential order. A position with one assigned leaf costs at least w = (1/(2−p)−z)² and one with at least two costs .006 by SHARED_ZERO. Use the lower endpoint and round down before squaring. The reserve recursion either pays w for the first helper alone, or chooses a companion in it and covers all masks containing that companion for .006. If the actual last companion is assigned several leaves, covering additional masks for free can only relax the bound. If assigned just one, take the first option. Induction gives a lower bound even when the minimizing choices cannot arise from one order.
2. If an extra has a private pair before its selected hit, the pending triple alone pays the cutoff. Similarly any new width-three or larger helper touching the companion of a private pair has hit probability at least 1−q²(1−1/(2−p)). These comparisons are checked in test_shared_zero.py. A new width-two helper necessarily uses an extra.
3. If one mask shares no position with another and contains extras all still awaiting selection, its clause is an isolated positive OR of size k = 3 or 4. Until the next contact only side zeros can shorten it. A future positive contact is necessary, since those extras must be selected. A width-two contact is already disposed of by step 2. Otherwise its hit probability is at least 1−q²(1−p/(1−q^k)), as in MULTI_FOUR. Use this test for each isolated clause separately, never summing potentially coincident future hits. It is distinct from the reserved removals.
4. A four-item hit costs at least (1−q⁴−z)². This can be combined with the parent removal reserve. It cannot be one of the reserved negative outcomes.

The priority queue retains the least paid cost per state. Reserves are used for pruning only. The terminal state has all six direct edges and no unresolved helpers, including any surviving side-only clauses that still await removals. A popped state with more than ten masks, excess visited states, or a cheap terminal returns **failure**. There is no successful exit by truncating a large state. Every actual history under consideration is finite.

### Thresholds and results

Use the same eight price bands m/1000 as REVERSE_FOUR. Through .184 the script rechecks the graph factor at the upper endpoint and uses squared cutoff .00036 m. On [.184,.1842] the cutoff is .0142. The multipliers of SHARED_ZERO are 2.88(100/103−.003) and, in the short interval, 2.88(100/103−.003−295·.0012). The price comparisons use exact rational arithmetic. The 21 queues exhausted with 53,746 retained states summed across the intervals. The observed peak was five unresolved helpers.

Separate tests compare 50 configurations at both endpoints with direct enumeration before and after relabeling. Two partition identities check forced singleton factors at removals. The smaller test_two_overlaps.py uses a different representation: two helper masks on the extras, counts of private side positions and a count of shared side positions. It checks the high interval at cutoff .015 for exactly two ordinary helpers sharing at least one side companion, retaining 5,436 states. It shares the core table and edge permutations with the main search. It is a cross-check, not an independent proof.

## Accounting and scope

All helper residuals are singletons, so none is a selected edge of another charged copy. Every positive on a side position must be a helper here. No such position can therefore be another owner's selected extra. Each extra occurs in only its own selected source among possible selected edges. The ownership argument in SIDE_RESIDUALS now applies even to a helper containing multiple extras. Only distinct companion positions receive charges in a miss. Assign one position charge even when several masks disappear. The width sharing and divergence estimates of SHARED_ZERO apply unchanged.

The optional forks=True experiment allows certain surviving pairs. Exploratory runs reached the safety threshold in two low intervals and were stopped. No conclusion for that option is used. The new result requires singleton residuals for every helper. Earlier alternatives for other histories remain separate. Arbitrary surviving pairs, outside interactions, early contacts on S, large minimal pools and induced four-paths are still issues. The conclusion T ≥ n − o(n) for 2d < n ≤ 3d still assumes J = o(n²) with the expanded qualification. Neither that hypothesis nor the strict conjecture is established here.
