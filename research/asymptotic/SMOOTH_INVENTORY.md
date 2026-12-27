# Carrying small components to an entropy comparison

Unreviewed research draft. This is a different route from the exceptional packing estimates. It uses the first-touch argument in [Packets](PACKETS.md) and the pair bookkeeping in [Deferred](DEFERRED.md). There is no assumption on the number of live components or how long they survive. The difficulty is the number of **unpaid contacts** defined below. This draft does not bound that number for general trees.

## Result

Let 2d < n ≤ 3d. Given a correct adaptive OR tree of depth T ≤ n, the procedure below selects a feasible prefix with R unpaid contacts and

    T ≥ n − .836 R − O(√n).

In particular a linear saving requires linearly many of these contacts. Each is an actual hit fixing a different defective. The tested pool, after removing fixed goods, has width at least two and touches a position belonging to just one clause in a connected component of at least two clauses. No position belonging to two clauses is tested on that step. The components are adversarial restrictions, so this is a statement about the specified path construction. It is not a statistic computed on the minimal literal graph.

An important feature is what is paid. No loss is needed for arbitrarily many simultaneously isolated triple and four-set hits, for a query joining two such groups, for any singleton or for a contact at an item in two clauses. The list also permits several further interactions. An unanswered local case is given at the end.

## 1. Restricted state

Keep permanently fixed items, pending disjoint positive pairs, otherwise free items, and vertex-disjoint components of positive OR clauses. Pending pairs each reserve a defective, leave a virtual free slot and book one future test. Let l be the number of remaining slots including virtual ones and k the remaining defective count after reservations. The total k applies jointly to all slots. Each component uses real slots only. Initially l = n and k = d.

Use the table below. Pm denotes a path of m edges, each an OR on its two ends. Dm is a triple with a path of m edges starting at one of its items, with no other intersection. H and L are prices at the two ends of an interpolation.

| Component | H | L |
|---|---:|---:|
| T, one triple | 1.041 | 0 |
| Q, one four-set | 1 | 1 |
| Y, two triples meeting in one item | 2 | 1.40 |
| A, two disjoint triples joined by a single edge | 3 | 1 |
| Z, a triple with two separate leaf edges at distinct items | 3.33 | 1 |
| D1 | 2.047 | .85 |
| D2 | 3.067 | 1.19 |
| D3 | 4.067 | 2.19 |
| D4 | 5.067 | 3.19 |
| P2 | 2.182 | .59 |
| P3 | 3.389 | 1.44 |
| P4 | 4.307 | 2.44 |
| P5 | 5.389 | 3.44 |

The type T in the table is distinct from the total depth T. A single edge P1 is booked immediately. A singleton X is fixed defective immediately. Unconstrained labels cost zero. Keep previously tested labels if released, so a free slot need not be a never-tested item.

Ignore forced tests certified by fixed labels, an entire pending pair or a contained clause. Remove fixed goods from every query. On a query touching a pending pair choose one touched member, fix it defective, release the partner and answer positive. This spends the booked credit, leaving l,k and the component prices unchanged. Even simultaneous contacts need only one redemption. Earlier answers remain certified. On all other queries use the rules below.

## 2. A single varying weight

Let p = (3−√5)/4, q = 1−p, B = −log₂ q and U = 1−B. Thus .30575 < B < .30576 and −log₂ p = 3−2B by pq² = 1/8. With J = √n set

    V = max over 0 ≤ z ≤ 1 of
        z U(l−3k) + Σ [(1−z)L + zH] − J z²/2.

Use its maximizing z at each step. Put u = zU, a = 1+2u, b = 1−u, and C = Σ[(1−z)L+zH]. For a real query the required inequality at fixed z is

    a D + b G + ΔC − P ≤ 1,                                  (1)

where D counts new fixed or reserved defectives, G new goods and P newly booked pairs. Consequently an output X costs a, and an output P1 costs a−1. In particular these two charges are exactly 1+2u and 2u. Old components are subtracted at their current prices.

Write t for consumed real tests plus outstanding bookings. Since Δl = −D−G and Δk = −D, (1) gives Δ(t+l) at least the change of the displayed expression at the old z. The coefficient of z in the maximum changes by an absolute constant since the action modifies only boundedly many slots and components. Strong concavity, or completing the square, bounds the excess change from remaximizing by that constant squared divided by 2J. Skips and redemptions need no error. Initially V = 0. Summing at most n steps, with an allowance of .836 per unpaid contact, gives

    t+l ≥ n + V − .836 R − O(√n).                              (2)

No cost is incurred for an untouched component when the slope changes.

## 3. Exact local choices

At z = 0 choose a hit fixing one queried member. Delete its incident clauses, keeping every other clause. The table is closed under this move with immediate singleton and pair processing. It never increases the low price. At other z use the following choices, taking a paid option when available.

* Four or more free members suffice to require Q on four of them. On free-only queries of sizes one through three use either the miss or a hit on a nonempty subset. A singleton miss always works. For two items, a miss costs 2−2u and a pair costs 2u. For three, the miss costs 3−3u and T costs 1.041z. The allowed ranges overlap because 1.041 < 3U/2.
* At any position in two clauses the hit fixing that position is paid even with arbitrary other tested labels. All singleton queries are paid by either the hit or the miss.
* For two tested positions in one isolated T or Q require their pair. For a test meeting two isolated groups of these types take one tested item per group. Shrink each group if necessary to a triple retaining that item and join the two items with a positive edge. This gives A. Both moves suffice for the entire hit regardless of padding.
* If the query meets only one isolated T or Q in a single item and otherwise free slots, a single additional free slot permits the full miss or a hit on a subset. With at least two additional free slots use a paid hit on a subset of the tested item and two such slots, shortening Q to a triple containing the tested item if needed. For example Y is an option. In the latter case nothing is inferred from the ignored padding.
* For a query consisting of one component position and one free item the same miss or subset-hit rule pays in the following additional cases. In Y use a private position. In D1 use any position. In D2 through D4 use the far path endpoint. In P3 and P4 use either endpoint. For example a D1 private triple position can give Z on a hit or P2 on a miss. The D4 far endpoint can give D2 and a fixed defective on a miss.

For a subset hit add the chosen positive clause, drop supersets and process singleton and isolated pair components. For a miss delete the **whole** queried set and process the residual clauses in the same way. Use only nonempty feasible residual clauses and disjoint components in the table. Unchanged components need no processing. In the two-group and shortened Q operations the new restrictions themselves imply the old and new positives. All choices above change at most two old components with at most seven positions each and at most four further free labels.

On the remaining queries fix one queried position in a component other than T or Q defective, retaining the other clauses. Such a position exists by the preceding cases. Call this an unpaid contact and count it in R. One can first try additional paid options, provided they obey the same bounds on affected slots. The table gives excess at most .836 in (1). At z = 0 use the paid fixed-hit rule instead. The position fixed by an unpaid contact occurs in just one clause because the shared-position rule has priority. This also makes that position unavailable on every later unpaid query.

The finite verification in `test_smooth_inventory.py` uses integer masks for actual clauses, all permutations for recognizing output components, and rational endpoint tests. For each option excess in (1) is affine in z. Bound its value at one using both endpoints of the interval for B, and compute its value at zero exactly. A line paid at both ends suffices alone. Otherwise check that the paid intervals starting at zero and ending at one overlap. The free pair uses its exact cancellation instead of independent rounding. The fixed-hit bound checks all 63 positions, 25 of them shared. The test does not assume that dropping an arbitrary clause is legal.

## 4. Feasibility and stopping

For a component other than T take the mean number of defectives under independent p-bits conditional on its clauses. For each free slot use p. For each T use μ = 1.270715 from Packets. Let m be the sum. Stop when k−m ≤ 100. For large n the initial gap is linear since p < 1/3. At each move the gap changes by less than 50, by the affected slot bound and because each contribution is between zero and its size. In particular at the stop k ≥ m. Every component minimum is at most its assigned mean.

Goods do not run out. With g = l−k ≤ l/10, the derivative of the objective at zero is at most U(−2l+3g)+l < 0, since H−L is at most the component size. Thus z = 0, and no goods are removed. Before the stop l > 100 and any other move removes at most four goods. The initial g is positive. So every proposed restriction has enough defectives for its minima and at least one good. Adding further defectives preserves all positive clauses. The assignments lift to the physical pairs by using one defective per pair and assigning its other member the virtual bit. There are multiple completions before stopping since the slack above the minimum is greater than 100 and not all slots are defective. This rules out reaching an identification leaf or taking a missing branch before stopping. Finiteness forces a stop.

## 5. Terminal comparison

First contract every outstanding pair at cost one by the isolated-pair lemma in [Draft](DRAFT.md). This is valid for the full restricted family with one total, with outside constraints increasing and at least one good. As t already includes those bookings, the depth is at least t plus the remaining minimax depth on the l slots.

The latter depth is at least

    (1+2U)k + B(l−k) − Σ H − O(√n).                           (3)

For every component other than T the independent p-bit probability of all hits is at least 2^(−H), checked by enumerating assignments at p = .190983, a lower bound on p. The event is increasing. Thus the conditional entropy of a component of size j and mean m₀ is at least

    (1+2U)m₀ + B(j−m₀) − H.

This also holds for a free bit with H = 0. To impose a fixed count, independently for each of the finitely many types take a uniform permutation of a multiset of local assignments with frequencies rounded from the conditional distribution. Choose a fixed numbering within each component. The entropy by the multinomial formula loses only O(log(n+1)) per type. The total weight differs from the sum of the means by O(1).

For h copies of T use the deferred-label distribution in Packets §§2–5. Its lower bound at μh+O(1) is at least 2μh−O(√h+log(h+1)). The other data just constructed are independent and can be drawn before the first packet. Their initial entropy adds to the bound by the same proof as Packets §6. In particular real queries may mix the two collections and the first-touch argument continues on the full single-total family. The packet coefficient suffices since

    2μ > (1+2U)μ+B(3−μ)−1.041.

For clarity on rounding, at least one type has linearly many slots if l grows. Adjust this type by O(1) in weight to reach k exactly. Every nonpacket conditional law has positive mass on the all-defective configuration and on configurations with just one good, so there are enough adjacent weights in both directions. For the packet type the same change uses single and double packets. Bounded packet counts may instead be fixed to feasible assignments with bounded loss. Bounded l costs only a constant. All changes to the leading terms are bounded. This proves (3) subject to the packet estimate.

The expression in (3) is l−U(l−3k)−Σ H up to the error. Evaluating V at one in (2) cancels the last two terms, with an additional J/2 loss. This proves the claimed bound.

## 6. Where it fails to close

On P2 query one leaf and a fresh item at z = 3/4. None of the full miss or nonempty subset hits followed by literal simplification pays (1) with this table. The script checks this counterexample even at both endpoints for B. It concerns this price table and move list only. A different restriction, a different price or a longer analysis could work.

A sufficient route to the asymptotic result would be to extend the component list and price verification until every query has a paid move, with bounded affected size and the terminal estimates preserved. Another would be to bound the unpaid count by o(n) on a selected path. Neither is established here.

Run `python -B -m unittest test_smooth_inventory test_packets`. The tests verify local arithmetic and examples. This is not a machine verification of the global argument or the packet proof.
