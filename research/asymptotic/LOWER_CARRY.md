# Keeping forks at the lower transition

Unreviewed research draft. Uses ADAPTIVE_BLOCKS §3, BEYOND_PAIRS, GLOBAL_EXITS and UPPER_EXIT. The change from FORK_CREDIT is that a marked two-leaf star (a fork) need not remain isolated in the auxiliary restrictions. Inventory is carried across the lower transition in both directions.

## Claim and limitations

Consider a deterministic adaptive OR identification tree with exactly d defectives among n labels, 2d<n≤3d. Use W from GLOBAL_EXITS, the maximum number of vertex-disjoint configurations at one feasible history. After deleting negatives and taking inclusion-minimal positive pools, a configuration is a pool of size at least three, a triangle of pairs or a three-edge simple path of pairs. Put

    θ = log₂(8/7)/.30,     κ = (2θ−1)/3 = .09476683987...

For W=o(n), the proposed lower bound is

    T ≥ n − κd − o(n).

In particular at n=3d the coefficient of n is greater than .96841 before the sublinear error. This condition on W is not known for unrestricted optimal trees. The proof below gives a more selective accounting on one path. A residual charge is confined to a short range of lower slopes and to the three-leaf counter at exit.

## Low epoch

Use l,k,g,v,c,h,z and ordinary epochs as in UPPER_EXIT. Write y=v+θc. For y<0 there are c incoming disjoint forks, h=z=0, plus ordinary free labels and virtual slots of outstanding paid pairs. The individual fork edges are positive requirements. Each fork reserves one defective for counting only. For 0≤u≤.70 write a=1+2u, b=1−u and

    δ = 1−2u                       for 0≤u≤1/3,
        min(u,θb)                  for 1/3≤u≤.5,
        θb                         for .5≤u≤.70.

At the end take singleton labels F, exceptional witnesses R, residual stars and matching as in UPPER_EXIT. Keep only those input forks still present as identical two-edge components of the residual star forest. Permanently fix the centers of all other nontrivial stars. Let c′ be the retained count and P the number of single edges. For t ordinary tests there is a transcript with G≤2t newly negative labels and

    t+P ≥ aD+bG + δ(c−c′) − 3r,                                 (1)

where f=|F|, r=|R|, s is the number of residual nontrivial stars including retained forks, and D=f+r+s+P−c. In the range u≤1/3 the fixed choices below may leave an input fork syntactically unchanged even when its auxiliary mark is gone. Retaining it is safe, because auxiliary choices are discarded at the checkpoint.

## Active forks for .5≤u≤.70

Use the middle policy of ADAPTIVE_BLOCKS, including its non-strict endpoint b=.30. Let ρ=.5−b. A clause costs one plus ρ per degree-one pair end. Initialize each incoming fork as two active edges of total ordinary price 2+2ρ=a. Give these edges together a discount δ. This means subtract δ from the clause price, so their initial price is a−δ. Maintain a mark until either original edge is deleted. At the first attachment of a triple to a marked leaf reduce the discount to max(0,δ−ρ), permanently. There is no reduction for attaching a pair.

With A,C auxiliary fixed defectives and goods, J auxiliary pending pairs, e active clauses, w degree-one pair ends, and S the sum of current discounts, maintain

    t+J ≥ a(A+J)+bC + e+ρw−S − (a−δ)c.                        (2)

The initial right side is zero. Here are all the extra checks beyond the unmarked policy.

* The first triple attachment removes the leaf's outside charge ρ, paying for the reduction. A triple added on several marked leaves pays separately for each. A preliminary strengthening only converts triples into pairs. No active triple was present at initialization.
* A degree-two hit removing a marked edge removes edges of just one mark, since marked vertex sets are disjoint. If both removed clauses are pairs, the gain before forfeiting the discount is at least 2b−2ρ≥δ. If one is a triple, the queried vertex is a marked leaf previously attached to a triple. The gain is at least 2b−3ρ≥max(0,δ−ρ). These inequalities follow from 2b−2ρ=4b−1≥θb at b≥.30. A marked edge cannot be involved in the four-exposure preparation at the center, though a marked leaf can be on the periphery. The preparation changes no degrees there.
* If an outside singleton miss removes a marked edge, both deleted clauses are pairs. If the queried position itself lies in the mark, its neighbor is the center with two marked edges. Otherwise the other deleted clause is the marked edge. At most one new outside end appears and the queried end disappears. The gain is at least b≥δ.
* A free or private triple miss cannot delete a marked edge. An intact mark cannot be contracted as an isolated pair. After a deletion remove its discount before the usual pending cleanup.

All other moves use the original nonnegative score changes. In particular a marked leaf extended by a new pair may keep its discount even though it is no longer an outside end. This feature is important when ρ is small.

## Active forks for 1/3≤u≤.5

Use only pairs, each costing one with no outside term. Start each fork with discount σ=2−a+δ, giving price a−δ. Keep this discount unchanged until either edge is deleted. It is at most b since δ≤u. Apply forced and pending priorities as usual. On a degree-two query fix that vertex defective, deleting its two edges. The gain 3−a=2b pays any one lost discount. Otherwise, on width at least two impose a pair on any two queried labels. Miss a free singleton. On an outside singleton miss, fix its neighbor defective and delete the two edges. The neighbor has degree two since isolated pairs are pending. Gain 3−a−b=b pays the lost discount. Contracting an isolated pair has gain 2−a≥0. This maintains (2) with ρ=0, using the new discounts.

## Isolated forks for 0≤u≤1/3

Keep each initial fork isolated with price a−δ=4u. Skip forced answers and redeem pending pairs first. On any remaining query meeting a fork, choose one such fork. If the center is queried, fix it defective and free the leaves. Otherwise fix a queried leaf defective and book the remaining edge as pending. In the latter case the actual test plus the booking give gain 2−a−δ=0 after removing the initial price. In the former the gain is 1−δ≥0. Other queries act on free items. Charge a positive pair at width at least two, contracting it immediately, and miss free singletons. At u=0 instead hit free singletons, so that no ordinary good is removed. The invariant is (2) with e+ρw−S replaced by (a−δ) times the untouched fork count.

## Terminal extraction

Append one auxiliary singleton test per output matching edge, continuing the policy even on forced outcomes. Each forces a defective in its edge. If no fixed defective were present, the original positive pair and the singleton answer could not both be implied, since the auxiliary family allows all ones or any one flip on unfixed labels. Likewise F is fixed defective and all G negatives are fixed good. This is an unrestricted argument. The appended answers are never imposed on the actual continuation.

A residual star containing a fixed defective can charge a to one of its own. Any star with none must have each edge present as an auxiliary pair. Otherwise zero its endpoints and set all other unfixed labels to one, contradicting the required edge. A fixed good endpoint would force a fixed defective at the other end. The degree bound and pending isolation therefore force a two-edge active fork (or an untouched input fork in the isolated policy).

Reserve the two clauses of every such unpaid star. In the middle range each degree-one leaf contributes ρ and each degree-two leaf uses ρ from its other clause, as in STAR_CENTERS. No reserved clause is used for another star's supplementary charge since the stars are disjoint. In the pair-only range the two clauses alone pay at least a.

If both edges of a surviving mark are reserved, they must be reserved by the same star because they share their center. This is an identical input component, retained at exit. Its price is at least a−δ after discount, including the supplementary charges. In the pair-only range use 2−σ=a−δ. If at most one edge is reserved, the other edge has enough spare price to cover the entire discount. Indeed the spare is at least 1−2ρ≥.6 in the middle range, and one in the pair-only range. Assign one distinct spare edge per such mark. Untouched isolated forks have nonnegative price and can be used directly if unpaid. Thus the necessary charges are at least a(f+s+P)−δc′ plus bG. Dropping the pending surplus in (2) proves (1).

For each lost input fork at least one of its vertices is permanently fixed defective at this checkpoint. Otherwise neither original edge can shrink by a negative without forcing its other endpoint, or disappear through F or R. The two edges would be a surviving fork or part of a larger star with permanently fixed center. This also proves that the cumulative losses count distinct actual defectives, irrespective of auxiliary marks.

## Joining the two regimes

Use the upper construction unchanged when y≥0. In particular α(u)=θ(1−u) and β are as there. On y<0 use

    V = −θc + max_{0≤u≤.70} [u y − H(u−.70)²/2].

Use its maximizing u. When z=0 the full upper and lower maxima together equal the same expression extended to [0,1]. Its maximizer lies on the indicated side according to the sign of y. A step from the lower side can therefore use the same strong concavity estimate even if it returns to y≥0, with no reset of c. The linear potential change at fixed u is uX−α(u)Δc, X=3D−m, m=D+G. The only price shortfall in (1) is

    e(u) = max(0,θ(1−u)−δ) ≤ κ.

It is positive only for (1−θ)/(2−θ)<u<θ/(1+θ), and maximal at u=1/3.

On an upper-to-lower crossing fix only the three-leaf centers and reset z, retaining c. The lower value exceeds the pre-reset upper value by at most β(.70)z + y_new²/(2H), by evaluating the old-regime maximum at .70. Here |y_new|≤410L since |X|≤84L and |Δc|≤500L. The lower-side change bound follows also from the old marked-component count of UPPER_EXIT. In particular identical old forks are retained regardless of whether the policy touched them. The same reserves k,g≥44L work, and r≤Q as there. Initial V≤0 when n≤3d.

Stop at either count below 44L. At k<44L, V≥v−H/2 on both sides by evaluating at one in the appropriate full maximum. Thus l≤132L+V+H/2. The outstanding U pairs give at least U−k further tests as in UPPER_EXIT. At g<44L, if not an immediate stop, the last step started at y≥−.70H, since below that threshold no goods are removed. Consequently v_end≥−.70H−θc_start−20L. Since c_start≤l_start/2 and l_start≤l_end+62L, the identity 2l=3g−v gives l_end≤104L+.42H. At an immediate stop l<88L under 2d<n and g<44L. In either regime V≥−θc−.245H (use u=0 below or u=1 and y≥0 above). Hence l+U−V≤250L+2H.

Summing as in UPPER_EXIT gives the finite inequality for T≤n

    T ≥ n−250L−2H−(3Q+1)n/L−2100000 nL/H
          − Σ_low e(u)(c−c′) − β(.70) Σ_down z.

Each z at a downward crossing represents distinct three-leaf centers permanently fixed there or previously fixed at zero price. They are disjoint from the permanent defectives paying for lost lower forks. Since β(.70)<.029<κ, the last two costs together are at most κd. With W=o(n), choose A,δ_sampling,L as in GLOBAL_EXITS and H=√(nL) for the asymptotic claim. This neither rules out W of linear size nor proves the exact strict conjecture.

## A local obstruction

One incoming fork, a single queried leaf and a stop immediately afterwards show the loss at u=1/3 in the present checkpoint rule. A miss gives G=1, D=P=0 and one unit spent, leaving u for the lost fork. A hit gives D=P=1 and two units including booking, leaving 1−2u. Both are 1/3, below 2θ/3. This rules out exact payment at every such checkpoint by these two reductions. It does not bound a longer continuation.
