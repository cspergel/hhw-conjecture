# Earlier positive constraints in the six-source calculation

Unreviewed local extension of SIX_SOURCES. This permits prior positives even on the extra labels, and some interleaved tests. An unrestricted product inequality fails on seven items.

## Additional qualification rule

Keep both rules of SIX_SOURCES. At the history being evaluated let S consist of the two-vertex side A and three-vertex side B of an induced K₂,₃ in the minimal pair graph. Use the same six selected positive sources as in SIX_SOURCES, one per edge after removing all negatives at this history. Stop the following inspection just after the last selected hit. Other positive sources are called background sources. A residual pool at an intermediate time uses only negatives up to that time.

* Among positive sources through the last selected hit, evaluated with the negatives of the final history, require no other copy of any of the six pairs. Also require that no vertex outside S has residual pairs to all three vertices of B from these sources. These are raw pair checks before minimizing.
* Immediately before each test through the last selected hit, connect labels occurring together in any earlier residual positive pool. Mark the connected components meeting an earlier residual selected pool, including any isolated vertex of such a pool.
* An unselected hit must avoid marked components. A miss must avoid every label belonging to a residual background pool in a marked component. Selected hits have no such restriction.

Here and below the tested positions exclude labels already negative. In particular arbitrary earlier positives are allowed before the first selected hit subject to the first bullet. After that, tests can still change unrelated components. A miss may remove a label shared by several selected queries if it lies in no protected background pool. All restrictions on later tests end at the sixth selected hit.

Count only K₂,₃ copies failing all three rules, together with the same large minimal pools and induced four-paths. With J the corresponding maximum path sum of packing numbers on individually ambiguous labels, the proposed conclusion remains T≥n−o(n) under J=o(n²) for 2d<n≤3d.

## Conditional mass calculation

In the ordinary projected tree treat incoming fork edges as simultaneous initial sources. Among these, an edge representing one of the six selected sources is selected initially. Use the rules above on subsequent tests, counting incoming edges in the first bullet. The proof of transfer below justifies this convention.

Let i count incoming forks with both edges selected, and j count incoming forks with one selected edge. The remaining leg of a partially selected fork goes outside S. Otherwise it would be an additional copy of a cross edge or violate inducedness, since all vertices in S survive. The forks are disjoint, so the possible (i,j) are (0,0), (0,1), (0,2), (1,0), (1,1). Write N=6−2i−j and F=p+(1−p)p².

On the remaining independent p-bits keep the ratio

    L = Pr(all current selected and background pools hit) / Pr(all current background pools hit).

Initially L=F^(i+j)/(2p−p²)^j by disjointness. Along a realized ordinary path the following comparisons use only conditional probabilities before each answer.

1. A selected hit multiplies L by its actual conditional hit probability h, since the denominator stays fixed.
2. An unselected hit has the same conditional probability with or without the selected constraints. The current product law factors over connected components, and no tested component contains selected constraints. Thus L stays fixed.
3. For a miss the components without selected constraints cancel, including any change in their background probabilities. Within each marked component no affected label occurs in any background pool. Substituting zeros into the numerator's increasing event can only decrease its independent probability, and the local denominator is unchanged. Thus L cannot increase. This also handles a single miss meeting several components.

Consequently the product of h over the N selected ordinary hits is at least the final L divided by its initial value, stopping right after the last selected source. It is essential to compare both numerator and denominator. There is no assumption of positive association after conditioning on the clauses.

## A lower bound with incoming forks

In the denominator each of the j remaining legs stays a separate positive pair disjoint from every other background requirement. At initialization this holds by disjointness. Its component is marked from the start. No new background hit can touch that component and neither endpoint of the leg can be made negative before the stop. Selected hits can enlarge the component but do not enter the denominator.

Thus under the final background law these j pairs are independent of one another and of the remaining labels. Each has one endpoint in S, with defective marginal 1/(2−p). On the other labels the law is product conditioned on an increasing event. The event of all six pairs being hit is increasing and implies all selected positives. To lower bound its probability, keep the j tilted endpoints and use independent p-bits elsewhere. This comparison follows by revealing the other labels sequentially, since every feasible prefix leaves the next conditional defective probability at least p.

Write d₂=2p−p². The event all six pairs hold is the union of all A defective and all B defective. Tilting a vertex multiplies its defective probability by 1/d₂. The probability of this union is smallest with all j tilts on B. Indeed the intersection probability is constant, and moving one tilt from A to B decreases the sum of the two side probabilities for j≤2, since d₂≥p. The resulting lower bound on L is p²+(1−p²)p³/d₂^j. Hence

    ∏ h ≥ [p² d₂^j + (1−p²)p³] / F^(i+j).

For p₀≤p≤.185, this is at least

    [p₀^(2−i) · 1.815^j + (1−.185²) p₀^(3−i−j)] / 1.151^(i+j),

using 1+p−p²≤1.151. All powers of p₀ here are nonnegative.

In the order of cases above, lower bounds for the geometric mean are

| p₀ | (0,0) | (0,1) | (0,2) | (1,0) | (1,1) |
|---|---|---|---|---|---|
| .184 | .5844 | .606 | .683 | .658 | .728 |
| .164 | .560 | .578 | .657 | .637 | .700 |

For each entry v the divergence is at least 2.8 N(v−.50954)² by the argument of SIX_SOURCES. The first row times the available factor 100/103−.408 covers .05. The second row times 100/103 covers .018. These are exactly the two costs needed in that draft. At p≤.164 no cost is necessary.

## Overlap and projection

Two different independent pairs joined to the same independent triple still cannot both qualify. Order them by their last designated test. If the later copy uses the new rule, a vertex of the earlier pair outside the later pair has all three residual pairs to the triple by that cutoff, evaluated using the final negatives. This violates the first bullet. If the later copy uses an older rule the same earlier sources contradict its protection condition as before. This works also for tied last tests. Thus the recursive graph reduction, distinct charges, split estimates and terminal accounting of SIX_SOURCES apply without changing the prices.

For the comparison with physical histories consider a literal qualification on a copy in the safe ordinary projection. Any selected pre-epoch positive must be certified by an incoming fork edge, since its final two accessible endpoints cannot contain a permanent witness or hidden group. That edge has its own physical positive source already reduced to the pair at epoch start. The no-duplicate condition forces this to be the selected source itself. All pre-epoch selected sources therefore enter as initial selected edges. At most three are initial. Subsequent selected positives project to ordinary hits as in SIX_SOURCES.

Every incoming background edge has a distinct physical background source already reduced to that pair at epoch start. Ordinary sources retain their residual positions. Hence no extra duplicate or third common neighbor is created by projection. At each ordinary test every connection in the projected residual positive family is present in the physical family, and every selected pool marking a projected component is present as well. In particular a projected background pool in a marked component lies in a physically marked component. Projecting away other positives may split a component, which only weakens the two avoidance conditions. The literal rule therefore implies the ordinary rule in the direction required for the packing comparison. Evaluate the rule before exceptional deletions or extracting independent restrictions.

## Failure without the time restriction

Let p=.184, A={0,1}, B={2,3,4}. First hit {0,2,5}. Next hit the background pair {5,6}. Then hit the other five cross pairs without padding. Finally miss {5}. The residual requirements are exactly the six pairs and singleton {6}. The history is feasible, for example with defectives {0,1,6}. Its second test touches a marked component.

For the six selected tests alone the product of their conditional hit probabilities is between .02747 and .02748. The clean lower bound p²+p³−p⁵ is between .03987 and .03988. One can compute the first number by multiplying the mass of all seven hits by the probability of the first hit and dividing by the joint probability of the first two hits. This disproves the direct unrestricted product estimate. It says nothing against a bound charging divergence from a larger set of tests, or against the group testing conjecture itself.

test_background_sources.py verifies the constant comparisons and this example by exact arithmetic. It also checks 4,096 seven-label histories with one prior background hit and optional shared padding and 105 incoming fork configurations. These tests are finite examples of the local comparisons, not a verification of the full proof.
