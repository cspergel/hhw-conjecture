# Keeping the cost of each move in the no-crossing estimate

Unreviewed research draft. Conditional on the same pre-absorption entropy and stock inequalities as [FLOOR](FLOOR.md) and [OVERLAP section 3](OVERLAP.md). No new assertion about histories where correction or switching occurred.

On the terminal no-crossing branch (I=1) before the raw stop, a hypothetical counterexample requires

$$R > .70790 H, \qquad L > .24812 H.$$

H is floor(d/80), R the raw fallback count and L the aggregate loss from RECOVERY. The L bound is **not** asserted at the raw stop. The R bound there is automatic. The argument still allows expensive fallback sequences.

## 1. Keep q, J and v until the end

Use the notation of [WINDOWS section 4](WINDOWS.md). Before the coarse substitution of H+2w for the individual counts, the free-stock estimate is, up to o(H),

$$240H \le 10.5 X+u+3H+4(b+E+R+2w)+2(A+M+E+2R+p)+c+R+w,$$

where X is bounded above by

$$ .271H+.045A+1.11(E+R)+.396q+.063J+.667c+.502v+.223u+p+.27w+o(H).$$

The letter c counts cleanup and u counts surviving outside endpoints. As in OVERLAP, the coefficient 8.0035 on c is greater than twice the coefficient 3.3415 on u. But now retain the endpoint inequality in the form

$$8.0035c+3.3415u \le 8.0035(q+J/2+R).$$

This follows from [QUEUE section 3](QUEUE.md) since every W exposes at most two endpoints. The q, J and v terms have their own positive entropy margins, so we can pay for their contributions to the stock bound directly.

## 2. Count the cycle once

In the optional w cycle of [BRIDGE section 6](BRIDGE.md), three misses and two hits repeat. A partial cycle changes the following estimates by O(1) only.

* A miss converts at most two four-sets into triples, a hit creates no triple. Thus M <= H+1.2w+O(1) by the same lineage argument. The post-switch duplications are absent here.
* A hit removes **one** four-set even in a query on two, fixing one queried member and leaving the other set unrestricted by that answer. Thus at most 1.6w+O(1) four-sets disappear in these moves. Replace 2w inside the term multiplied by four in the stock estimate by 1.6w. Counting only conversions would miss the hits.
* Only a miss can remove an additional queried free good in this cycle, at most one. Replace the final w in the stock estimate by .6w. Keep the full .27w in X.

These changes only tighten upper allowances on this branch. They change neither the rolling choices nor the comparison distribution.

## 3. Compare coefficients

Let N=(q,J,v,b,A,E,p,w). Substitution gives

$$240H \le 7.845H+28.6585R+s\cdot N+o(H),$$

$$s=(12.1615,4.66325,5.271,4,2.4725,17.655,12.5,12.235).$$

The last entry includes 10.5(.27)+4(1.6)+.6+2(1.2). For entropy allow all M blocks to be unpaid. Use gB <= .00403(H+1.2w)+O(1) in the terminal inequality with the positive margins retained. Then

$$L \ge -.04074H+t\cdot N-o(H),$$

$$t=(.045,.040,.012,.088,.17,.18,.10,.025164).$$

The smallest ratio of corresponding coefficients is the last, so for nonnegative N we have t * N >= lambda s * N with lambda=.025164/12.235. Thus

$$ L \ge (232.155\lambda-.04074)H-28.6585\lambda R-o(H).$$

Use R <= 3.2H+O(1) for the L floor, and L <= .558R for the R floor. Without any refinement of the w cycle, the same argument using the old 2w and w allowances and lambda=.02194/15.835 still gives R > .46999H. This separates the benefit of preserving the positive terms from that of counting the cycle.

[Exact rational checks](test_cycle_price.py) verify the price comparison and both strict roundings. This does not audit the underlying entropy transfer and is not an unconditional group testing theorem.
