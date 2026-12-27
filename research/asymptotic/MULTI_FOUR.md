# Two or three extras in a four-item helper

Local research draft building on SIDE_RESIDUALS and REVERSE_FOUR. Retain the same six selected sources, isolation and projection conditions, and side graph exclusion. This extension concerns only the four-item ordering restriction.

## New cases

Permit a four-item positive helper with two or three distinct extras in any order relative to their selected hits. With two extras require the other two positions to be private. In the singleton residual case it suffices that the side position that clears be private. With three extras the remaining side position can be shared. Every extra clears by evaluation, and the helper must have at least one survivor.

To see the relaxation, recall that another retained occurrence of a singleton survivor leaves an unused source. Otherwise that survivor is private throughout the projected history. With two private survivors their isolated edge pays by the nonfork surplus. After those alternatives each new ordinary helper has just one survivor and all of its side positions are private in the projection. A pre-epoch positive can supply only its shortened incoming pair, which is handled by SIDE_RESIDUALS. If this is a pair on an extra and a survivor used elsewhere, the same unused-source alternative applies. Isolation and ownership of all side resources follow as in that draft.

In particular, among helpers with three extras there is no further order or side-privacy condition. This does not settle four-item helpers with one or two extras and arbitrary shared side contacts.

## State and transitions

Let E be the remaining set of extras of a helper and t the number of its remaining private positions. The hit factor conditional on the vector of all extras is 1 if a member of E is defective, and 1−q^t otherwise. Disjointness of the private sets gives multiplication of the factors, without assuming independence of the extras after conditioning. The new starting types are

| Extras | Private positions | Code |
|---|---|---|
| 2 | 2 | 8192 + mask |
| 3 | 1 | 2048 + mask |

The low six bits are the mask of E. One private zero on the first type gives an ordinary two-extra link. One extra zero on that type leaves one extra with two private positions. One extra zero on the second type leaves an ordinary link. Repeated residual links are retained with their multiplicities. Further shortenings follow REVERSE_FOUR. For a marginal numerator forcing one extra defective releases all t private positions of every incident helper. As before, handle simultaneous zeros in sequential order.

## Reserving the last removal

A helper ending in a singleton has a final removal. Either its last extra clears while at least two private positions remain, or it has become a private pair by the time its last extra clears. Reserve w from REVERSE_FOUR in the former case, charged on the later final private removal. In the latter case assign the pair to the last extra. Minimize over all assignments to members of E and, for t ≥ 2, the option of a detached private payment. For each extra combine all its assigned pairs before applying the one-pair bound or the two-pair cap. Even incompatible assignment orders are allowed for this minimum.

The old future selected-hit estimate applies only to helpers down to one extra with t ≥ 2. Do not use that estimate on each member of a multi-extra helper. If an unsourced extra has an ordinary private pair, its eventual selected hit alone exceeds the cutoff by CLEARING_HUBS.

## A separate first-contact estimate

In addition to pending single-extra selected hits, the program reserves at most one future hit as follows. Consider a remaining link on two or three extras with one private position, a helper with two extras and two private positions, or a hub with exactly one live arm and no shortened arms. Require all its extras still to await their selected hits, and none to occur in another helper. In the hub case the other two positions are the hub and its private leaf.

This positive clause is a separate factor in the current conditional law. Until its first new positive contact its size can only decrease by private or hub zeros. There must be a contact since the extras have yet to be used in their selected sources. For initial size k, each remaining position just before contact has marginal at least

    p/(1−q^k).

This follows by conditioning independent bits on just their nonempty OR. Outside zeros cannot alter this factor. For the first new positive test touching it, a width of two would create a private pair before a selected source, which already pays the entire cutoff. All other allowed contacts have width at least three. Condition on one touched position being good. The other positions are still subject to increasing constraints, so the hit probability is at least

    1−q²(1−p/(1−q^k)).

This is increasing in p. Reserve the squared positive excess over z at the lower endpoint, rounding down first. Take only the maximum over eligible clauses, since a later test could meet two of them. This hit cannot be a selected hit already reserved for a single-extra private helper. Such a selected test touches only S and that other extra, both outside this isolated clause. The reservation is used only to prune, never added to the continuing path cost.

## Early rejection of candidate hits

Every new four-item test has hit probability at least 1−q⁴, which exceeds z on the grid. Before evaluating its exact mass, the program can combine this lower cost with the existing last-removal and pending single-extra selected-hit reserves. The new test cannot be one of these payments. If its extra mask is disjoint from all pending private-helper masks, it also forces a separate final payment of at least w. The code uses the weaker minimum of w and .006−w here. It excludes the first-contact reserve in this check because the proposed hit might realize that reserve. A triple or larger test touching an existing private pair's extra already pays by CLEARING_HUBS.

The cost comparison and the 21 probability intervals are unchanged from REVERSE_FOUR. No new divergence allowance is assumed.

## Reproduction and limits

Run `python -B -m unittest test_hub_network`. The enhanced run exhausted the queues over 21 intervals, with 184,223 retained states summed across intervals and at most nine helper requirements in a popped state. The 450,000-state safety limit per interval fails the test if reached. The bounded caches can evict values for recomputation and do not remove queued states. Earlier runs stopped at smaller state limits and supplied no certificate.

The direct checks expand 161 small states at both endpoints. A separate partition identity conditions on a common extra in three new helpers, then checks a private zero in the two-extra helper. These checks verify local computations. They do not independently establish the charging argument or the inherited asymptotic result. The old numerical counts in earlier drafts refer to their respective earlier search modes.

The global conclusion is still conditional on the exceptional count J = o(n²) as in SIDE_RESIDUALS. This calculation gives no bound on arbitrary outside contacts, large minimal pools or induced four-paths, and no unconditional solution of the strict or asymptotic problem.
