# Which prefixes can witness a proportional saving?

Unreviewed research draft. The maximum path sum J can be quadratic even on a longest path in a tree of depth n−2 at n = 3d. We can restrict the search for an obstruction to prefixes passing two tests below. The reduction depends on the earlier epoch inequalities. The example separating the statistics uses only the finite base row and elementary strategies.

## An observable restriction

For a feasible history h after t actual queries let G count distinct labels in negative tests. Delete those labels from every positive. Let f count distinct singleton residuals, and let m be the minimum number of labels meeting all residual positives, ignoring the exact total. Take m = 0 for an empty family. Put

    B(h) = max{G+f−t, 2m+f−(3d−n)−t}.

Fix any constant δ > 0. Keep histories only until the first prefix with B > δn, excluding that prefix and all its descendants. Let Jδ be the maximum over inputs of the sum of the usual packing sizes w(h) on the kept portion. Use the configurations on individually ambiguous labels of [Dense blocks](DENSE_BLOCKS.md), or the later qualified variants subject to their local proofs. Neither G nor f counts additional statuses inferred only from the total.

**Claim.** Under the epoch estimates of [Averaged configurations](AVERAGED_CONFIGURATIONS.md), [Half price](HALF_PRICE.md) and [Split gap](SPLIT_GAP.md) with the corresponding graph rules, for 2d < n ≤ 3d a saving of εn for fixed ε > 0 forces Jδ = Ω_{ε,δ}(n²) for every fixed δ > 0. Thus Jδ = o(n²) for even one fixed positive δ suffices for T ≥ n − o(n).

## Checkpoint bounds

On the selected epoch path write D for cumulative fixed and reserved defectives, x for permanent fixed defectives, c for incoming ordinary forks at the current checkpoint, and U for outstanding booked tests. Thus D = x+c+h₀ where h₀ counts hidden reservations, with U ≤ h₀. A hidden clique reserves and books its size minus one. For the two-slot blocks of [Cycle slots](CYCLE_SLOTS.md) the reservation is twice the booking. A redemption never increases D. The slot variables are l = n−D−G, k = d−D, v = l−3k.

At a checkpoint every earlier positive has a fixed witness, contains a still hidden edge, or contains a retained fork edge. In particular f ≤ x. Choosing fork centers and a legal minimum-size set in each hidden group gives m ≤ D. This does not require the chosen witnesses to be the exact defectives.

Let E be the cumulative epoch error including the charges 3r for exceptional covers. The telescoped inequality at **each** completed checkpoint is

    t+U ≥ D+G+V−V_initial−E,

where V is the Half price potential with θ = 1/2. Redemptions cancel booked credits and any additional skipped queries only increase the left side. Initially V_initial ≤ 0. Evaluating the maximum at slopes zero and one gives

    V ≥ −c/2−.245H,     V ≥ n−3d+2D−G−.045H.

Consequently

    t ≥ G+x+(h₀−U)−.245H−E,
    t ≥ 2D+x+(h₀−U)−(3d−n)−.045H−E.

Indeed D−U−c/2 = x+(h₀−U)+c/2 and 3D−U = 2D+x+(h₀−U)+c. The extra h₀−U matters inside the next epoch.

## Between checkpoints

Start at such a checkpoint. At an intermediate prefix of the chosen epoch let j ≤ 2L count ordinary tests, g ≤ 40L count new negative labels and a count actual redemption tests. The selected safe transcript has these bounds at every prefix. With primes denoting new physical counts,

    t' ≥ t+a,   G' = G+g,   f' ≤ x+a+2g+j+(h₀−U),   m' ≤ D+g+j.

For m' keep the original witness choices except for reorienting hidden groups at redemption and replacing each negative fork center by its two leaves. There are at most g extra witnesses from forks. A feasible center that is good cannot have a negative leaf. Add one witness per new ordinary hit. Skipped forced hits and redemptions have a permanent witness or a remaining hidden edge.

For f', a redemption fixes one label for a clique or pair. A two-slot block can fix **two** at once, spending one of the initially unbooked reservations h₀−U for the extra label. The other new singletons from earlier requirements must be on a fork whose edge lost an endpoint, with at most two per new negative. New ordinary hits give at most j further labels. The h₀−U term cancels against the corresponding term in both checkpoint bounds. There are no new bookings inside an epoch.

It follows that throughout that epoch

    B ≤ E + .245H + max{3g+j, 4g+3j} ≤ E + .245H + 166L.

## Stopping before the first excluded history

Fix ε,δ and take L = ceil(λn), H = √λ n as in the earlier averaging proof. Put q = ηL with η positive and small. First take η small, then λ small and then n large. Stop the analysis after the first epoch containing an excluded prefix, or at the usual reserve stop, whichever comes first.

For completed epochs strictly before a crossing epoch, the entire expensive-epoch argument of Averaged configurations uses only kept histories. In particular with A as there,

    3 Σ r ≤ 3qn/L + 12 A Jδ/q.

The same holds through the reserve stop if there is no crossing. The constants A,η,λ are fixed independently of n. All other cumulative errors are O(n/L + nL/H) by the same one-step potential bound, also for partial sums. If Jδ = o(n²), the displayed estimate and the choices above make E+.245H+166L strictly less than δn. This precludes a crossing, since the bound inside the crossing epoch uses only errors from **preceding** epochs. At the reserve stop the original terminal estimate now gives total loss less than εn, a contradiction. Equivalently, take the same constants with positive slack and the argument works for Jδ below a sufficiently small constant times n². No claim is needed about histories after the terminal comparison.

## A strict separation on actual trees

Take n = 3d, d ≥ 10, r = floor(d/2), b = r−1. Test fresh pairs until the first hit or r consecutive misses.

* On a hit after i misses test the first member, remove one known defective and retain any known good as a simulated good slot. For i = 0,1 use the [base-row propagation](../../BOUNDARY_FAMILY.md) on d−1 defectives and 2d−2i goods. Including the i+2 tests spent gives at most i+2+2(d−1)+(d−i)−2 = n−2. For i ≥ 2 individual testing gives at most i+2+n−2i−2 = n−i.
* After r misses, test b disjoint fresh triples on the remaining n−2r items, then use individual testing, omitting forced queries. This costs at most r+b+n−2r−1 = n−2.

For a longest path take all triple answers positive. Test one representative per triple first, then ungrouped labels, then the other members of the triples. Let the first d−1 labels of this individual order and the very last label be defective. The first d−1 fit before the other triple members since n−2r−2b ≥ d−1. Each representative can be swapped for a good member of its own triple at its query. Once the representatives have tested positive, each later query before the last label has an opposite-status swap among later labels, using the final two labels. Thus no one of these n−2r−1 queries is forced. Each triple query also admits a miss, since the earlier representatives can be kept and there is room for d defectives outside the new triple. The initial pair misses admit hits as well. This path attains n−2 even with forced tests removed.

After j triple hits their 3j labels are individually ambiguous. Choose one representative per triple to include or avoid any specified label as desired, and fill to d among the remaining labels, avoiding that label if needed. There are n−2r ≥ 2d available. Thus J ≥ b(b+1)/2 = Ω(n²).

In contrast J₀.₁ = O(n). The all-miss prefix already has G−t = r > n/10 before any triple query. On branches hitting a pair, the propagation recurrence uses only fresh pair tests followed on hits by individual tests, until individual testing or a base instance with at most 27 labels. After each pair resolution its positive is either hit by a singleton or shrunk to one. Known goods can be simulated by deleting them from future tests. If a forced test is skipped purely by inference from the total, the resulting fixed labels need not be literal singletons, but a resolved pair has at least one individually determined endpoint and cannot enter a packing on ambiguous labels. Outside the bounded base no large positive pools or qualifying exceptional pair patterns are produced. This proves strict separation for depth n−2 trees. It does not assert that these trees are minimax or achieve a proportional saving.

## Checks and limits

Run `python -B -m unittest test_prefix_filter test_split_gap test_side_clearance test_nested_clearance`. The new checks cover budgets through d = 500, explicit swaps on selected longest paths, all 184756 assignments of ten defectives on twenty live labels for the triple ambiguity example, and the numerical checkpoint relaxations. The finite base trees and the earlier epoch proofs are inputs. The tests do not verify them.

The filtered bound is still a hypothesis. The example rules out a universal subquadratic bound on the old statistic for all trees of depth n−2. It leaves open whether comparable obstructions can persist on the selected prefixes of a tree with a fixed proportional saving.
