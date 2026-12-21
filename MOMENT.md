# A joint-miss criterion and a limit of private splitting

Unreviewed extension of [LOCAL](LOCAL.md). Part I permits dependent pure first returns using two numbers from the actual conditional law. Part II gives an obstruction to a universal pointwise proof by sequential private OR splits, even with arbitrary miss prices. The obstruction concerns a feasible conditional reference, without imposing the near-balanced opening rates or optimality.

## I. Two moments instead of a product law

At a pure first-return pool of at least six registrations satisfying the BATCH contact and live-mask rules, consider just the queried member of each triple. Let $X_i$ indicate a zero there and $Z_i$ indicate zeros in both originally probed members. In the actual refined history before sparse records, let $x$ be the average of $\Pr(X_i)$ and $y_k$ the probability that a uniformly chosen set of $k$ queried members all miss. Equivalently $y_k=\mathbb E[\binom{N}{k}]/\binom{n}{k}$ for $N$ queried zeros among $n$ members.

Use the following sufficient conditions, with no independence hypothesis.

| Mean | Sufficient condition | Private size | Miss label |
|---|---|---|---|
| $x\le .55$ | $y_4\le x^4+.01$ | 4 | 1.215 |
| $x>.55$ | $y_6\le\min(x,.73)^6+.002$ | 6 | 2.24 |

These rules are alternatives to the private steps of BATCH when the real unit is still available. Recheck the residual on a private miss. Keep LOCAL's omission rule at real query entry and its remaining exception accounting. The bound $.0877766$ before exceptional and lower-order losses is unchanged.

### A comparison using the OR constraints

Put $c=mr/t$, $\lambda=1.215$, and let $M$ denote the private miss in a selected group of size $k$. Under a conflict-free comparison law we claim
$$
0\le \Pr(Z_i,M)-c\Pr(M)
\le q^{k-2}[\Pr(Z_i)-c\Pr(X_i)]. \tag{1}
$$
This controls the extra joint-zero credit on the private miss. It is stronger than just bounding each marginal.

Fix exterior coordinates other than the opposite mask $O_i$. If the tested-side mask is zero, both sides vanish. Otherwise use the baseline measure on the other triples conditioned only on their own triple hits. Let $A_0\subseteq A_1$ be the remaining allowed sets there when $O_i=0,1$, including all exterior constraints. The containment follows from positivity. Before the common normalization, writing $b$ for the mass of $A_0$ and $d$ for that of $A_1\setminus A_0$, the joint-zero and member-zero weights are
$$
p(b+d)m,\qquad p(b+d)\nu+qgbq.
$$
Their difference with multiplier $c=pm/(p\nu+q^2g)$ is exactly $p(m-c\nu)d$. Requiring all other members to miss gives the same formula with $d$ restricted to those misses.

If the exterior alone rules out $O_i=0$, the other components on $A_1$ are independent given the fixed exterior and each misses with probability at most $q$. Otherwise membership in the difference means at least one other component fails a probe constraint when the mask is switched off. Partition by the first such component in a fixed order. This imposes separate conditions on independent components. Earlier components satisfy both sets of constraints, later ones satisfy the on constraints, and only the failing component can have miss probability above $q$. Thus the restricted mass is at most $q^{k-2}d$. Integration proves (1), including shared and crossed masks.

### Selecting and paying for the group

For a candidate set $S$ of size $k$, put $y=\Pr(M)$ and $C=kB(L)-1-kLc$. Compute the actual score
$$
F(S)=f(y)+Cy+\lambda c\sum_{i\in S}\Pr(X_i)-ka.
$$
Pick a maximizer, breaking ties by history. Convexity gives a score at least $f(y_k)+Cy_k+k\lambda cx-ka$. The table makes this positive with room for the transfer below. The scalar check uses intervals of length .001 in $x$, taking the right endpoint for the decreasing function $f(y)+Cy$ at the upper bound on $y$, and the left endpoint for the linear term. Above .73 keep the .73 bound. Uniform subset averaging is only a proof of existence.

The difference between BATCH (1) and the score is the actual mean of
$$
U=\lambda\sum_{i\in S}(Z_i-cX_i)-L{\bf1}_M\sum_{i\in S}(Z_i-c).
$$
The comparison mean is nonnegative by (1), since $Lq^{k-2}<\lambda$. Transfer this linear statistic alone by LOCAL §2. Each term on a hit is between $-\lambda c$ and $\lambda(1-c)$, and on a miss is $(\lambda-L)(Z_i-c)$. Hence the range is at most $4\lambda$ for four or $6L(1-c)$ for six. The four score pays its entire range penalty. The six penalty is below $.00495$, already budgeted per six in LOCAL. The two six rules are mutually exclusive on any given first registration. The existing color count suffices because only the selected group needs inspection.

## II. Why sequential splitting cannot settle every conditional law

Take $n$ disjoint positive triples with independent fresh, distinct singleton masks and condition on all double hits. As in FIRST §4 the tested mask is on with probability
$$e=(p^2+pqg)/(p^2+2pqg+q^2p^2/(1-q^3)).$$
Consider a mixture of this product law with weight $1-v$ and the same law conditioned on all tested masks being on with weight $v$. Query all first members without padding. Use $v=.55$ initially.

This law is approximable by positive OR histories. On independent auxiliary bits choose an increasing switch event of probability
$$s=\frac{.45 e^n}{.55+.45e^n}.$$
Impose that the switch holds or every tested mask is on. This is increasing, representable by positive clauses, and uses no triple members. Conditional on switch success the product law remains, while switch failure forces the all-on component. The resulting mixture weight is $.55$. Approximate the switch to arbitrary accuracy by a binary threshold as in FIRST §5. For each fixed width the strict inequalities survive approximation. The condition can be imposed before the openings. This construction makes no claim about how often such histories arise.

### An upper bound even with freely optimized prices

Consider any strategy which privately tests disjoint subgroups of this pool until a hit or exhaustion, closing each inspected subgroup on a hit and moving it to state 1 on a miss. Only subgroup OR answers are observed. Allow every survivor any price $B(L)-LZ$, even separately and without requiring proof that later queries can pay it. The real unit is used once. This includes simply evaluating the whole query.

At mixture weight $v$ the miss probability of a group of size $j$ is
$$y=t^j[v+(1-v)e^j].$$
Given its miss, each survivor has joint-zero probability $c$ in either mode. The remaining pool has updated weight $v/[v+(1-v)e^j]\ge v$. By the definition of $B$, $B(L)-Lc\le f(c)$ for every real $L$. Thus with the unit assigned to this group its best possible surplus is bounded by
$$
G_j(v)= f(y)+j[yf(c)-a+\lambda mr(v+(1-v)e)].
$$
If a residual pool remains, the upper bound becomes $G_j(v)-y+yD$, where $D$ is an upper bound for the residual surplus with the unit restored. This follows by entropy chain rule, including the cost of all private answers. Exchangeability makes the identities immaterial.

For $.55\le v\le1$ a nonempty pool has surplus at most .38, at most .27 with two or more members, and at most .24 with three or more. To prove this inductively, a full query has the respective bounds on $G_j$. A proper first subgroup has bound $G_j-.62y<.24$ using the .38 continuation bound. Both expressions are convex in $v$, so only the two endpoints need checking. For $j\ge12$ even $G_j\le1+j[t^{12}f(c)-a+\lambda mr]<-.007$. The remaining eleven scalar cases are checked in [test_moment.py](test_moment.py).

Now start at $.55$ with **any $n\ge7$**. For $j\le4$ subtract $.76y$ from $G_j$, for five subtract $.73y$, for six subtract $.62y$, and for larger groups just use $G_j$. Every bound is below $-.007$. Thus even the best sequential split has a strictly negative local surplus. Randomizing the order cannot help since the bound holds conditional on the independent random seed.

This is a limitation of paying for each real query separately with the specified state-0 value. It does not apply to omission accounting, which uses a cumulative divergence budget. It also does not show that balanced openings in an optimal tree yield this mixture. A possible next step is to account for how correlations are created before a query, since the pool law alone cannot justify a universal splitting rule.
