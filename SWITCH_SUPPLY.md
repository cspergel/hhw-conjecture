# Correction alone is insufficient before the raw stop

**Unreviewed research draft.** Assume the pre-absorption inequalities and earlier-row comparison of [SPLIT_CYCLES](SPLIT_CYCLES.md), [WINDOWS](WINDOWS.md), [SETTLEMENT](SETTLEMENT.md) and [QUEUE](QUEUE.md), with the policy change below. Let $H=\lfloor d/80\rfloor$. In this experiment, for sufficiently large d, a putative counterexample reaching the terminal count stop before $R\ge3.2H$ must have switched permanently. More precisely, for the post-switch moves defined below, it requires

* $B>.2688H$ without initial correction,
* $B>.4159H$ with initial correction.

This is a conditional reduction. The raw fallback stop, long switched runs and upstream entropy hypotheses remain open. The move counts are local to this new policy.

## 1. Policy and definition of B

Keep startup and correction unchanged. Use the two words of SPLIT_CYCLES throughout balancing, including after correction. At the permanent switch restart both words at zero. Keep the SETTLEMENT post-switch rules, including the common counter for free triples and pendant conversions. A bounded number of partial words introduces only bounded errors.

Let B count only the following post-switch moves, once each. This B is unrelated to the unpaid-block statistic. Use the occurrence of the specified rule, not the size of the original query.

* Pure free singleton and pair cycle steps.
* Free triple counter hits and misses, including a hit on a selected free triple in a padded query.
* SETTLEMENT conversions of an M pendant with two free positions into two linked triples.

Neither four-set creations nor the two optional four-set words are counted here. Prior to switching B is zero. As in SETTLEMENT, the crossing overshoot, free singleton and pair excursions, p excursion, common counter and W counter contribute at most $1+2+.09+1.084+4/3$ to the upper bound on D. The two restarted words have maximum prefix increases below 1.06 and .627 respectively. The sum stays below eight. The lower common-counter excursion is $O(\sqrt H)$ and thus absorbed in the previous sublinear error. Only the frequencies of existing feasible local moves change.

## 2. Startup bound before correction

Write G for the number of startup triple births, m for the number of small free startup misses and $c_s$ for startup cleanup. Use the [BRIDGE section 2](BRIDGE.md) prospective comparison at the end of startup. No correction pair has yet occurred. Let $R_s,E_s$ count startup fallback and favorable moves. Then

$$m+E_s\le r,\qquad r=d-k+t+A+M+l-\nu.$$

The first inequality drops nonnegative terms in the comparison identity, including the additional QUEUE miss terms. Here t includes all current triple vertices, l counts links, and $\nu$ is the maximum matching size in the vertex-link incidence graph.

The running quantity $d-k+t+A+M$ is at most $G+E_s+R_s+c_s$. Each new triple adds one. A conversion between a vertex, A and M keeps one lineage. A removed lineage pays for the first defective fixed on its removal. Each E or fallback requires at most one additional defective beyond the lineages removed, including an old W contraction and a triangle. A two-wing miss fixing two centers consumes two lineages. The K and M-plus-free cancellations spend one lineage per removed defective. Cleanup costs one separately. This is the same accounting as WINDOWS, retaining the actual G.

Assign every live link to one incident vertex. Cleanup has already removed links with no such vertex. A vertex receives at most three links since they use distinct ports. Selecting one assigned link per nonempty vertex gives a matching of size at least $l/3$. Hence $l-\nu\le2t\le2G$. Therefore

$$m\le3G+R_s+c_s.$$

The factor two in the link estimate is attained by a single vertex with three dangling links.

## 3. Charging correction

Assume correction actually occurred. Write S for the free singleton misses in correction, C for its contracted free pair hits and c for cleanup through correction exit. At exit $D=O(1)$ since the last move has bounded size. Each startup small miss increases D by at most $2/3$, each correction singleton by $1/3$ and each pair hit decreases it by $2/3$. The two auxiliary counters are bounded before switching. Other contributions are nonpositive apart from bounded errors. Thus $C\le m+S/2+O(1)$.

The extra stock used by these free moves is at most

$$2m+S+C\le 9G+3R+3c+1.5S+O(1).$$

A contracted free pair hit decreases free population by just one. The other creation, removal and endpoint terms keep their former allowances.

Now retain the startup slack in $U-D/2$ through correction exit, returning to U at the bounded crossing. Each startup triple contributes $(\mu-1)/2>.135$ more than its zero U contribution. A free singleton miss contributes $1/2$, a free pair miss or contracted pair hit zero. Cleanup has D change $-2/3$, giving an additional $1/3$ beyond its original U charge. The W and cancellation counter contributions to the change in D sum to bounded errors, with all other occupied D changes nonpositive. Thus retain the extra entropy margin

$$.135G+c/3+S/2-O(1).$$

This uses the correction crossing only. There is no such credit from simply assuming startup ends at negative D. Since $\lambda=.00985$, the last two terms pay the additional stock prices $3\lambda c+1.5\lambda S$. After correction the startup .271H allowance in X is unnecessary because D has reset. The full startup triple cost in stock is now $3G+9G$ including the free moves above. The original .037H entropy deduction is unnecessary as well.

## 4. Post-switch accounting

Use the s, t, r and l columns, $\lambda=.00985$ and $\beta=.075$ of SPLIT_CYCLES. Add at most $4B$ to the stock upper bound and B to the lineage supply. Indeed free cycle moves use at most three free positions each. A pendant conversion consumes two free positions and can require two more units for the earlier M creation. A free triple hit adds one lineage and a pendant conversion replaces one by two. All other listed moves add none. The bound on pure free misses from the old D calculation is now used only up to the switch, before the new cycles start.

The new free singleton and pair cycles have nonnegative aggregate U up to a bounded error. Free triple hits and misses and pendant conversions are neutral. The extra cancellation allowance for post-switch births is already compensated by the same births in the SETTLEMENT stock check. This invokes the inherited entropy transfer on the switched branch. In particular no new payment is assumed for repeated examinations. The combined price of B is at most $4\lambda+\beta=.1144$ per step.

## 5. Numerical comparison

Let $w_*=\max_i(l_i+\lambda r_i)=.558+12.0035\lambda$. Without correction use the old startup allowances even if a switch occurs. The SPLIT_CYCLES comparison gives

$$.1144 B\ge(234.1545\lambda-.03671-\beta-3.2w_*)H-o(H)>.03076H$$

for sufficiently large H. With correction use G as the startup lineage supply and pay the extra $3\lambda R$ from section 3. This gives

$$.1144B\ge [240\lambda+.00029-3.2(w_*+3\lambda)]H+
(.135-12\lambda-\beta)G-o(H).$$

The coefficient of G is negative, so the worst case is $G=H$. The right side exceeds $.04757H$ for sufficiently large H. Using the unrounded comparisons gives the stated bounds. Both exclude B zero.

[Tests](test_switch_supply.py) verify the prefix excursions, rational margins and local assignment bound. Omitting the startup credit makes the displayed correction comparison fail at G=H. Run python -m unittest -v test_split_cycles test_switch_supply. These checks do not prove the global entropy transfer or exclude reaching the raw stop.
