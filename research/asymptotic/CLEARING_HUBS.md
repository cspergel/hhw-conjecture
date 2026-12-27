# Negative answers on shared labels and links between extras

Local research draft, unreviewed. This adds a sufficient condition to NETWORK_HELPERS. It addresses the payment for a particular induced K₂,₃. The global bound still assumes a small exceptional count.

## History rule

Keep the six selected sources on S, the distinct optional extras Xᵢ, their removal by misses, and the timing restriction on S from NETWORK_HELPERS. Read each query after stripping positions already known negative. Through the evaluated history, require every other positive touching an extra and every positive touching a side position to be one of

* {Xᵢ,L}
* {Xᵢ,R,L}
* {Xᵢ,Xⱼ,L} for distinct i,j.

The side positions are the hubs R and the leaves L. These two sets, S and the extras are mutually disjoint. Each L occurs in exactly one positive and never tests negative through evaluation. Hubs may occur in arbitrarily many triples and may test negative at any time. For example, two triples may share R and then lose R together before either extra clears. A link in the third line can instead become a private pair by losing the earlier of the two extras.

Use this rule alongside earlier alternatives when defining the exceptional count J in NETWORK_HELPERS. The conditional conclusion is still T ≥ n − o(n) for 2d < n ≤ 3d if J = o(n²). No estimate of J for arbitrary trees is supplied here.

## Local accounting

Use the hit costs and capped clearing costs of HELPER_CHARGES, including z = .50954. Process the local extras and incident hubs in a miss sequentially, conditioning each time on the preceding zeros. Ignore a hub with no arms. A detached hub with only shortened arms can also simply be carried along. Leaves forced defective after their last companion clears are independent of the remaining calculation.

A repeated active pair of companions Xᵢ,R or Xᵢ,Xⱼ in a triple pays the whole cutoff on the later hit. Given the earlier triple, those two positions are positive with probability at least (1−q²)/(1−q³) > z + .123. Condition on all other bits except the private earlier leaf and the two companions. The other positive constraints either exclude the all-good pair or impose no restriction on it. This reasoning also applies when another event forces one companion.

With one pending private pair {X,L}, the marginal of X is at least 1/(2−p). With two it is at least 1/(1+pq). Condition outside X and its private leaves to see both bounds. Thus any new triple containing X has hit probability at least

    1 − (1 − 1/(2−p)) q² > z + .123.

Indeed after fixing X good, the remaining positive requirements can only reduce the probability that the two other positions are both good, by monotonicity under the product measure. Consequently a private pair before the selected source on X already guarantees payment on that future triple. X cannot clear before that source, and the pending leaf persists. This justifies skipping such an early pair addition and abandoning a coordinate in that situation. A direct source with no X could never have that helper. A third private pair added by a hit also pays immediately. Several pairs created simultaneously by clearing hubs are retained without a count restriction.

## Search and lower bound on future cost

Use the states and scaling of NETWORK_HELPERS. For a link, integrate out L to get factor 1 when either endpoint is defective and p otherwise. On forcing one endpoint defective for the marginal numerator, the link leaf becomes free. On clearing it, retain a private pair on the other endpoint. For a hub with k arms, forcing it defective removes the hub and frees k leaves. Its joint numerator in integer scaling is the mass without this hub times pD times D^k, where D = 10000 and pD is an integer at a grid endpoint. In the actual negative branch, each active arm becomes a private pair and each shortened arm becomes a detached singleton. These transitions also handle a miss on a hub and an incident extra in either order.

For each unresolved link assign its leaf to the endpoint clearing last. Even within one miss, use the chosen sequential order. Just before that endpoint clears, the link has become a private pair. Combine these assigned leaves with the current private pairs on each endpoint. Reserve zero for no leaves, the rounded-down squared positive excess of 1/(2−p) over z for one, and the cap .006 for two or more. Sum over endpoints and minimize over all independent orientations of the links. Even cyclic orientations are allowed in this minimum, which can only weaken the bound. The actual order is among the choices. This reserve only prunes paths and is never added to the accumulated cost of a continuing path.

The remaining moves, endpoint bounds and symmetries are as in NETWORK_HELPERS. In particular the search permits links and hub arms before the selected hits. The enhanced test in test_hub_network.py exhausted all 21 queues with both options on, retaining 49,337 states summed across intervals and at most eight helper requirements in any popped state. These counts supersede the earlier run for this mode. A state limit or a cheap terminal state fails the test. Direct expansion checks 96 configurations at both endpoints, and a separate mass partition checks both ways of conditioning on a hub and an extra in a mixed example.

## Projection and allocation

Use the ordinary projection as in HELPER_CHARGES. A selected incoming edge is already direct by the uniqueness condition on S. Dropping omitted hits preserves the permitted forms. A helper shortened before the epoch can supply an incoming pair only with a private leaf and one surviving companion. An incoming fork away from S therefore has center X or R and two private leaves. If centered at X, its selected ordinary hit pays by the two-leaf bound. If centered at R, the first ordinary helper hit still containing R pays by the same bound. If there is no such hit, this initial fork can be ignored, including any miss clearing its center. No pre-epoch hit is charged. In projecting a link with one earlier cleared endpoint, the surviving pair is treated just like any other incoming private pair. Incoming edges on S use the old three start masks.

At evaluation every helper leaves either L alone or the pair R,L. The latter has a degree-one endpoint even in the raw residual pair graph. Neither can be a selected edge of a charged K₂,₃. Hence a hub cannot be an extra of another charged copy, and each X has just its own selected source eligible to be a selected edge. The disjoint selection of charged sources in CLOSING_PAIRS gives distinct extras. A shared ordinary helper between owners would need an extra from each. In a hub triple the hub is ineligible, and in a link both extras already belong to this owner. The private leaf cannot be an extra. Conversely an old helper containing a new selected source as its entire query would need its own clearing extra in that source, impossible by uniqueness. The same argument excludes a claim on an incident hub by a second new owner since every positive on that hub must be a helper of both. Charge hub misses only for hubs with retained ordinary arms. Initial isolated forks consume no width. The older nested-copy convention can be left unchanged.

Thus at a width-w miss at most w distinct positions draw charges. For each one put its earlier local zeros first in the width comparison of HELPER_CHARGES. This preserves the pointwise estimate through width 32 and the expectation estimate above it. The new rule uses no additional terminal graph surplus. The remaining global argument is inherited and has not been independently audited here.

## Open cases

A leaf which itself tests negative, arbitrary outside contacts, and helpers with more than two clearing companions need additional arguments. Large minimal pools and induced four-paths remain separate obstructions. The finite search verifies local inequalities only.
