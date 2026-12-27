# Paying the upper exit without a terminal refund

Unreviewed local research draft. Uses the ordinary-query projection of BEYOND_PAIRS, the star-forest certificates of FIXED_FORK_PRICE and the packing statistic W of GLOBAL_EXITS. The new estimate covers the whole weight interval [.70,1], allows reversals and removes the per-defective loss there. It gives a conditional exit bound, not a solution of strict HHW.

## Result

Assume T≤n, take an ordinary epoch length L≥1 and smoothing parameter H>0. At a checkpoint let l be the population after contraction of pending pairs and reservation of one defective per retained star. Let k be the remaining defective count after those reservations, g=l−k and v=l−3k. Put c,h for the actual numbers of retained two- and three-leaf stars. Let U count pending pairs. Start with z=h. The auxiliary counter z will always be at least h. Full star labels are available to test, including the reserved center. A reservation does not assert that a specific label is defective.

There is a path, with a potential Φ below, such that between the start and any subsequent checkpoint reached by the policy,

    Σ(t+P) ≥ l_start−l_end + Φ_end−Φ_start − E,
    E = (3Q+1)n/L + 2000000 nL/H,                               (1)

where t counts ordinary tests and P newly booked pairs. Require k,g≥44L to start each epoch. Here Q=AW+δn+L exp(−δA) for any integer A≥4 and 0<δ≤1. Alternatively replace (3Q+1)n/L by the actual Σ(3r+1) defined below. The actual prefix costs at least Σ(t+P)+U_start−U_end.

If the policy reaches k<44L, then there is a completion costing, including this prefix,

    at least l_start + U_start − Φ_start − E − .045H − 176L.    (2)

In particular a fresh start at n=3d has Φ_start=0. When W=o(n), the choices in GLOBAL_EXITS and H=√(nL) give o(n) total error. Thus if such trees save a fixed positive fraction they must avoid this upper exit on the constructed path for sufficiently large n. One may stop and use (1) on a return to the lower weight boundary. There is no near-n assertion for such a return or for stopping with few goods alone.

## Prices on the whole interval

Write b=1−u, a=1+2u, x=2^(−a), θ=log₂(8/7)/.30 and K=2+θ. Define Fⱼ(p)=p+(1−p)p^j. For .70≤u≤1 choose p by

    F₂(p)=2^(Kb−3)=x 2^(θb).

Use the two prices

    α(u)=θb,        β(u)=max(0, log₂(F₃(p)/x)).

Both are convex, nonnegative, vanish at u=1 and are 2-Lipschitz. Also 1/9<p<.188, p≤x, 1−p≤2^(−b), and Fⱼ≤x for j≥4.

Here are details of the analytic checks. F₂ increases and the endpoint comparisons follow by direct substitution as in test_upper_exit.py. The condition p≤x is equivalent to θb≤log₂(1+x−x²). The right side has derivative in b at most 2x<.38<θ, and at b=.30 the inequality holds. For the negative-bit condition compare F₂(1−2^(−b)) with the target. With y=2^(−b) the quantity 8y²F₂(1−y) decreases as y increases, but so does 2^(θb). Compare instead 8y^K F₂(1−y). Both terms y^K(1−y) and y^(K+1)(1−y)² decrease for y≥.81 since K<2.65. The endpoint b=.30 suffices.

For j=3,4 the derivative in b of log₂(Fⱼ/x) is

    K Rⱼ−2,    Rⱼ = Fⱼ′ F₂ / (Fⱼ F₂′).

On the stated p interval, Rⱼ is at least (1+8/81)/(1.036·1.376) and at most 1.106·1.188 by cancelling p. Thus the derivative is in (0,2). At b=.30, F₄(.188)<2^(−2.4), proving the larger-star assertion. For p≤.14 the three-leaf logarithm is negative, as is seen at p=.14 using b>.12 there and F₃(.14)<2^(−2.76).

For the remaining p the derivative of R₃ in p has the sign of

    −1+8p−14p³−22p⁴+68p⁵−54p⁶+14p⁷+p⁸.

Indeed this polynomial times p² is the numerator after differentiating the displayed quotient without cancelling p. It is positive at .14 and increasing through .188, since 8−42(.188)²−88(.188)³−324(.188)⁵>0. Hence the logarithm is convex wherever positive. Its increasing positive part is convex in b and therefore also in u. No curvature is asserted for the negative portion.

## One epoch

Use the conditional product calculation of FIXED_FORK_PRICE with the following modification. When β=0, fix all input three-leaf centers defective before starting the epoch. This uses their existing reservations, leaving l,k unchanged. Set h=0 but **leave z unchanged**. Do the same for any newly produced three-leaf stars at exit, without ever adding them to z. When β>0 keep all such stars and update z by exactly the change in h. In all cases retain the two-leaf stars. A fixed center stays fixed and is never again booked. The difference z−h is only a number in the potential. It never imposes a constraint, reserves a defective or earns a test.

More explicitly, condition independent p-bits on the input star requirements still present. As in FIXED_FORK_PRICE take new negatives G, singleton labels F, then a minimum set R of r witnesses hitting all remaining large sets, triangles and three-edge paths. Fix F and R defective and remove pools they hit. Retain or fix star centers as above, always fixing centers with at least four leaves. Book the single edges as pending pairs. Write D for the net increase in fixed or reserved defectives, m=D+G and X=3D−m. Then l decreases by m and v increases by X. The ordinary residual configurations also occur in the literal history, since every discarded positive is certified by a fixed defective or an inaccessible pair. Thus r≤Q by the packing argument of GLOBAL_EXITS. Also r≤L since one hit per new positive leaves at most a subgraph of the incoming star forest.

For G≤20L we have 0≤D≤2G+L+r≤42L by the cover comparison of FIXED_FORK_PRICE. The same comparison extends every consistent prefix to the total with slack, so missing branches and final leaves do not obstruct the projection. The cutoff discards probability at most 2^L(8/9)^(20L)<1/2. Using the numerator probability of disjoint necessary events divided by the exact input probability, the prefix-code calculation gives an outcome satisfying

    t+P ≥ m+uX − α(u)Δc − β(u)Δz −3r−1.                       (3)

Here and below Δ denotes final minus initial. In particular when β=0 no conditioning on input three-leaf stars is used, and output three-leaf events have mass at most x each. The subtraction of r charges is conservative since a≤3.

## Bounded changes

Even if an arbitrary number of centers are fixed in the zero-price step, Δz=0 then. For the other changes consider the actual input forest after those initial fixings. At most 3G+L singleton labels arise, since an input negative meets at most three old edges. Mark old components touched by G, F, R or an endpoint of any new residual pair. There are at most G+3G+L+r+2L≤84L such components, each of size at most four. Every other old component is unchanged, apart from fixing at zero price already handled. All changed output components are supported on the marked vertices and at most 2L additional endpoints. Thus |Δc|, |Δz|≤500L. This argument marks endpoints of new pairs **after** negative deletions. It never charges the original query widths. Also |X|≤84L.

## Potential and terminal cost

Define

    Φ(v,c,z)= max over .70≤u≤1 of
        u v − α(u)c − β(u)z − H(u−.70)²/2.

Use a maximizing u at the start of each epoch. The maximand is H-strongly concave, including at a kink of β. Denote the linear change at a fixed argument w by J(w)=wX−α(w)Δc−β(w)Δz. This is at most 2000L-Lipschitz since α has Lipschitz constant θ<.65, β has constant at most 2 and the preceding bounds apply. If the next maximizer is w, strong concavity at the old maximum gives

    ΔΦ ≤ J(u)+2000L|w−u|−H|w−u|²/2 ≤ J(u)+2000000 L²/H.

This argument uses no differentiation of the maximizer. Insert (3) and sum over at most n/L epochs, proving (1).

At u=1 both prices vanish, so Φ_end≥v_end−.045H regardless of the number of outstanding stars or of z. Consequently l_end≤3k_end+Φ_end+.045H. There are at least U_end−k_end pending pairs that can independently have a good partner in a common completion. Fix each retained center defective, place the remaining k_end defectives on slots minimizing the number on pending partners, then vary the orientations of pairs with a good partner. The worst continuation needs at least U_end−k_end tests. Substitution gives (2). No analogous term is claimed for an unresolved star.

## One path through both regimes

Here is a way to localize the entire outstanding loss. At v≥0 use the upper policy. Upon crossing to v<0, permanently fix all retained centers and erase the auxiliary counter. Record the values c,z **before** erasing them. On the negative side use ordinary epochs with no retained stars, the single-epoch star-forest rule of GLOBAL_EXITS for u≤.70. Use the potential

    Ψ(v) = max over 0≤u≤.70 of u v − H(u−.70)²/2.

It equals .70v for v≥0. Use its maximizing slope. For v≤−.70H take the all-defective branch, giving no decrease in g. Otherwise the lower policy uses its middle or pending adversary with the same Q loss. Its ordinary checkpoints have no star inventory. Both regimes stop below the same 44L count threshold. At entry to v≥0 from the lower side the upper potential with empty inventory is exactly Ψ(v) plus at most v²/(2H). In fact the lower-step Taylor estimate extends directly to the full maximum over [0,1] with empty inventory, since its old maximizer for v<0 is unchanged.

At an upper-to-lower crossing let v′ be the new negative value. Since v′≥−20L, the potential increase caused by resetting is at most

    Ψ(v′)−Φ(v′,c,z) ≤ 200 L²/H + α(.70)c + β(.70)z.

This follows by evaluating the upper maximum at .70 and completing the square for Ψ. Perform this reset even if stopping immediately. Initially the potential is nonpositive when n≤3d. At the stop, with potential V, if k<44L then l≤132L+V+H/2 by evaluating the full empty-inventory maximum at one on the lower side, or using the upper terminal bound. If g<44L then v≥−.70H−20L on entry (an all-defective step never decreases g), so l≤76L+.35H and V≥−.245H. An immediate stop with few goods satisfies l<88L when 2d<n. The pending-pair accounting therefore gives, conservatively,

    T ≥ n − 200L − H − (3Q+1)n/L − 2000200 nL/H
          − α(.70) Σ_exit c − β(.70) Σ_exit z.               (4)

For g<44L the bound uses 2l−V≤152L+.945H, with the immediate stop covered separately. Both sums are on a single feasible path. Each recorded two-leaf star center is fixed permanently at its reset. Each unit of z corresponds either to a then-live three-leaf center fixed at reset, or to a distinct three-leaf center already fixed at a zero-price step. Thus Σ_exit(c+z)≤d. No star is counted on every epoch of its life.

Consequently under W=o(n), a saving εn forces

    .193 Σ_exit c + .029 Σ_exit z ≥ εn−o(n).

In particular, if ε>.029/3 and n=3d, then Σ_exit c≥(ε−.029/3)n/.164−o(n). The bound β(.70)<.029 follows by using p<.18787 at that endpoint. This is a cumulative statement at downward crossings. It does not place the counted components at one history.

## Remaining obstruction

The lower boundary value at u=.70 contains negative charges for both inventories. Returning to a low-weight policy for free would drop these charges. In particular z can exceed the actual inventory after a zero-price step, so a proof using the actual remaining components alone cannot simply reset z. Nor does this argument show W=o(n) for unrestricted optimal trees. The global conjecture is open in this draft.
