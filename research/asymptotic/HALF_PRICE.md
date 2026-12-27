# A conditional bound within one part in a thousand of n at n=3d

Local research draft, unreviewed. Depends on CHAIN_PRICES, LOWER_CARRY, UPPER_EXIT and their stated local policy lemmas. Does not use TWO_RESERVATIONS. No claim of an unconditional bound or a proof of strict HHW.

## Result

Use the deterministic adaptive OR model with exactly d defectives and 2d<n≤3d. Let W be the maximum, at a single feasible history, of the number of vertex-disjoint configurations defined in GLOBAL_EXITS. Delete all negative labels from earlier positives and retain distinct inclusion-minimal sets. Count as a configuration a set of size at least three, a triangle of pairs or a simple path of three pair edges.

The proposed bound under W=o(n) is

    T ≥ n − .00148 (n−d) − o(n).

At n=3d this gives T≥.99901333 n−o(n). The decimal bounds are deliberately rounded down for the coefficient and up for the loss.

## A single inventory

Keep only two-leaf stars (forks) and pending pairs. Fix the centers of stars with three or more leaves. Count each retained fork as one reserved defective and two free slots, without actually fixing its center. Let c count these forks, l the number of slots, k the remaining number of defectives after reservations, g=l−k and v=l−3k. Initially l=n,k=d,c=0. Use

    θ=1/2,   y=v+θc,
    V=−θc + max_{0≤u≤1} [u y − H(u−.70)²/2].

Take the maximizing u at each epoch start. With b=1−u and a=1+2u, the fork price is b/2 for **every** slope. In the notation of LOWER_CARRY let D be the net new fixed or reserved defective count, G the newly negative count, m=D+G, X=3D−m, and Δc=c′−c. Set L≥1 an integer and H>0. While k,g≥44L, take L ordinary tests, using the projected tree of BEYOND_PAIRS. The desired local bound is

    t+P ≥ aD+bG − (b/2)Δc − 3r − 1 − .00148 G,               (1)

where P counts newly booked pending pairs, r is the exceptional witness count, and t=L.

* For 0≤u≤.70 use LOWER_CARRY with θ=.5. This regime only retains identical incoming forks. All the charge inequalities there still hold, since the discount can be reduced and 1−2u≥(1−u)/2 up to 1/3, while u≥(1−u)/2 from 1/3 onwards. In the isolated range the credit in excess of b/2 may simply be dropped.
* For .70<u≤5/7 use CHAIN_PRICES and retain all residual forks.
* Above 5/7 retain all residual forks and use the following conditional product argument.

## Product estimate

Choose p in (1/9,.183) via

    F₂(p)=p+(1−p)p²=2^(2.5b−3),    0≤b≤2/7.

Then p≤x=2^(2b−3) and F₃(p)=p+(1−p)p³≤x. Indeed p≤x follows from b/2≤log₂(1+x−x²). The derivative of the right side is ≤2x<.5 and the endpoint comparison holds at b=2/7. For the second inequality the derivative of log₂(F₃/x) in b equals 2.5 F₃′ F₂/(F₃ F₂′)−2 and is positive. For example F₃′≥1, F₂/p≥1+8/81, F₃/p≤1+.183², and F₂′≤1+2(.183)−3(.183)². At b=2/7 we have .178824<p<.179 and F₃(.179)<2^(−17/7).

The sole shortfall is on negative labels. The derivative of log₂(1−p)+b is

    1 − 2.5 F₂/((1−p)F₂′) > 0,

using p<.183 and F₂′≥1. At b=2/7 it is the **value** log₂(1−p)+b, not its derivative, that is less than .00148. Rational comparisons are in test_half_price.py.

As in FIXED_FORK_PRICE, condition independent p-bits on the input forks. The transcript probability is bounded by the product contributions of f singleton labels, G negatives, P matching edges, c′ output forks and the larger output stars, divided by F₂^c. The numerator does not require the r exceptional labels to be defective. Take G≤20L by the tail estimate, and an outcome of mass ≥2^(−t−1) by Kraft. With p≤x, a matching edge costs at most 2x in probability and each larger star at most x. Using the equality for F₂ gives (1) including its signed Δc term.

## Exact total and summation

The reserves, counting and slot updates from UPPER_EXIT apply with no three-leaf counter. For clarity, there are at most G+L extra witnesses beyond the c centers needed for consistency before taking R, since making a center good needs at most one extra defective. Also r≤L. After taking R, D≤G+L+r, and D≥0 since all c original disjoint forks must still be hit. For the change in c, mark old components touched by a negative, singleton, exceptional witness or endpoint of a new minimal pair. There are at most 3G+4L such components since f≤2G+L. Every other input component persists. Changed output forks use only vertices from those components or endpoints of new pairs. Thus |Δc|≤500L even in a transition between policies. Original exact-count paths never require fictitious tests.

The linear change at fixed u is uX−(b/2)Δc. Its Lipschitz constant in u is at most 2000L. The same strong concavity estimate as UPPER_EXIT bounds the error in the change of V by 2000000 L²/H. No boundary reset is taken. Also ΣG≤n−d since all such labels are permanently good. The low stopping proof of LOWER_CARRY applies with the smaller θ, using V≥v−H/2 and V≥−θc−.245H. At u=0 no goods are removed. Consequently, for T≤n,

    T ≥ n − .00148(n−d) − 250L − 2H − (3Q+1)n/L − 2100000 nL/H,

where Q=AW+δn+L exp(−δA) as in GLOBAL_EXITS. Take A=max(4,floor((n/(W+1))^(1/4))), δ=1/√A, L=ceil(n/A^(1/4)) and H=√(nL) when W=o(n).

## Scope

This leaves a positive linear error and an assumption about the graph of past positive answers. Neither the exact strict conjecture nor the general asymptotic cutoff follows. The number .99901333 concerns a lower bound on test count for the stated class of strategies, not a density threshold or a probability of the conjecture.
