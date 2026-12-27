# Choosing the private leaves after the history

Unreviewed local draft extending CLEARING_HUBS and NETWORK_HELPERS. The names of the private leaves need not be fixed in advance. In particular a negative answer on the position formerly called a leaf can be allowed, including when its surviving companion is shared. The argument combines the earlier payments without increasing their total budget.

## Sufficient history condition

Use the six selected hits on S with distinct optional extras X as in CLEARING_HUBS. Keep the same timing restriction on S and require all extras to have tested negative by evaluation. Read pools with previously negative positions stripped. Take a set P disjoint from S and the extras. Through evaluation require the following.

* Every other positive touching an extra, and every positive touching P, consists of one or more extras together with one or more positions of P. Call these positives helpers. Allow arbitrary negative tests on P.
* Draw an edge for every helper whose residual at evaluation is a pair. Require this graph on the surviving side positions to contain no K₂,₃ even as a noninduced subgraph. Use all raw residual pairs, before discarding supersets.
* A helper of width four at the time of its test must either have at least three survivors at evaluation, or contain an extra X whose selected hit occurred earlier with no intervening test touching S, the extras or P. The restriction on intervening tests includes misses. There is no analogous ordering condition at other widths.

For example, take helpers {X,A,B} and {Y,B,C} and clear A, X and Y. The residual singleton B makes the residual pair B,C unnecessary. With just the first helper, B instead becomes the private leaf and A plays the role of a hub that clears. Neither conclusion requires A to survive until X clears.

As before, this is one additional alternative for excluding a copy from the exceptional packing. The proposed conclusion remains T ≥ n − o(n) for 2d < n ≤ 3d under the condition J = o(n²) in NETWORK_HELPERS. We have no unconditional estimate of J here.

## Pass to the ordinary history first

Use the projection of SIX_SOURCES and the initial-source convention of NETWORK_HELPERS. Every retained selected source is direct at epoch start or an ordinary hit. Ordinary hits keep their tested positions after removal of then-known negatives. A skipped positive adds no clause. An initial side edge has a literal source reduced to a pair at epoch start. Count the pair itself, irrespective of the original width. Include initial edges incident to the active extras or P, closing under the other edge of an incoming fork. Detached initial components may be ignored. The physical isolation condition ensures that each such edge off S uses only extras and P. At least one endpoint survives since the edge is positive. Its eventual residual pair, if any, is an edge of the physical raw graph. The subgraph exclusion thus survives projection.

For a retained ordinary four-item helper with at most two survivors the stipulated selected hit must also be ordinary. Its X is still present, whereas an incoming selected source has already lost its extra. The intervening restriction passes to the projection. In particular an initial edge originating from a wide test never needs to be charged as a wide hit.

## Wide hits

Use the five intervals, costs and thresholds from HELPER_CHARGES for p > .164. Put q = 1−p and z = .50954. After any history, conditional on the negatives, the positive requirements are increasing in the remaining independent bits. Revealing zeros successively shows that a width-k hit has conditional probability at least 1−q^k. For k ≥ 5 this exceeds z by enough to pay the entire squared cutoff on every interval.

For a protected four-item helper let a be the selected hit probability just before the earlier test containing X. Before that test the marginal of X is at least p. A defective X implies the hit, so immediately after it the marginal is at least p/a. All local positive constraints are separated from the outside up to the helper. This follows from the timing restriction on S since X has not cleared, and from isolation on the extras and P. Intervening tests are on the outside only. Thus the same lower bound holds just before the helper. Given X good, use the increasing constraints on the remaining three positions. The sum of the two hit costs is at least

    (a−z)² + max(0, 1−q³(1−p/a)−z)².

For a ≤ z use the second term at z alone. For a ≥ z partition into intervals of width .001 starting at z. Bound the first term at the left endpoint and the second at the right. In the second term use the lower p endpoint of the probability range, which decreases the bound since these right endpoints exceed p. The final interval can extend past one. The exact rational check gives the following lower bounds rounded down, in millionths.

| Lower p | Two hits | Required |
|---|---:|---:|
| .164 | 7858 | 400 |
| .169 | 10117 | 3000 |
| .174 | 12598 | 3700 |
| .176 | 13650 | 6700 |
| .184 | 18162 | 15000 |

Use just one sufficient payment per reduction. This comparison does not apply to an arbitrary intervening positive on S, since that positive could reduce the marginal of X.

## Residual classification

If a retained side source is unused, reserve one such source using NETWORK_HELPERS. This includes a residual of size at least three, a repeated singleton or pair, a pair meeting a singleton, or an edge removed by the exceptional cover. The unused allowance after the earlier deduction is at least .038, enough for .025. If no such source is available, the wide comparisons dispose of any remaining ordinary helper of width at least four.

We now have only distinct singleton and pair requirements with no pair touching a singleton. Their pair components are isolated. After exceptional deletion they have no induced four-path and by hypothesis no K₂,₃. A nonempty edge component other than a bare fork supplies the .025 surplus of NETWORK_HELPERS. This leaves just disjoint bare forks and isolated singletons. Every remaining ordinary helper had width at most three. Choose its private leaf as follows.

* For a singleton choose its sole survivor. No other retained source can contain it, since it would survive there too. An ordinary helper was {X,L}, {X,Y,L} with two extras, or {X,R,L} with R a side position that clears.
* For a pair choose the degree-one endpoint of its fork. It likewise occurs nowhere else. The other endpoint is the fork center. An ordinary helper was necessarily {X,R,L}, with both R and L surviving.

This choice relabels the whole retained history. It does not condition the probabilities on which positions will later clear. The surviving leaf is private even at the moment its query was asked, because it never tested negative and any earlier retained occurrence would remain visible at evaluation. The same side position cannot be both a clearing hub and a surviving leaf.

Each retained incoming edge off S now consists of a private leaf and one companion. A fork center therefore has two private leaves. If the center is an extra, its selected ordinary hit pays. For a side center use the first ordinary hit on it if present, otherwise ignore the detached fork. These are exactly the initialization cases of CLEARING_HUBS. The other histories are covered by its search, including simultaneous misses. The classification works for an unbounded number of contacts.

## Distinct payments

Use physical incidences to check disjointness across reductions. At evaluation every raw residual pair touching a surviving side position is wholly on that side set. A connected selected K₂,₃ meeting it would lie there, contrary to the subgraph exclusion. A negative side position cannot be another owner's selected extra either, since its selected source would be a helper here and would supply just such a pair. For the same reason an extra has only its own selected source eligible to supply a charged edge. The selected edges used by different reductions are disjoint as in CLOSING_PAIRS.

Hence a helper cannot serve two such owners. It would have to contain an extra of the second owner among the first owner's extras or side positions, both excluded. Every used side position has a physical positive incidence, so side resources cannot be shared either. In particular relabeling a position as a clearing hub cannot allocate a second charge on that position. The same exclusions apply against earlier isolated-helper rules, whose helper payments require an extra in the shared query. A selected source here contains at most its own one negative extra, so cannot double as an older owner's helper. The previous nested-copy accounting among older owners is unchanged. Width sharing uses HELPER_CHARGES unchanged.

## Checks and limits

test_side_residuals.py checks the wide-hit inequalities and enumerates three-source multisets with two extras and four side labels under all side survival masks, allowing side-only initial pairs. Of 31,658 cases, 29,552 have an unused source, 810 have a nonfork edge component, and 1,296 reach the private-leaf check. This tests the classification on small examples. The unrestricted argument above and the inherited global steps remain subject to review.

The remaining four-item case includes an early helper {X,A,B,C} asked before its selected source and later reduced to a singleton. Nor does this remove the side subgraph exclusion, interactions outside the isolated family, general early contacts on S, large minimal pools or induced four-paths.
