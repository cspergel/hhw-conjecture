# Overlapping rows at an integer mean

Unreviewed research draft. Initial rows can overlap and subsequent tests are arbitrary. The asymptotic conjecture remains open.

Take n independent Bernoulli labels with parameter $p\in[.17,.30]$, $q=1-p$. Condition on the event E that all given rows hit. Each row has size at least two and each label is in at most two rows. Assume the conditional mean d of total weight W is integral. Write N for the number of satisfying weight-d words. With base-two logs put

$$D=-d\log p-(n-d)\log q+\sum_i\log(1-q^{a_i}),\qquad c_a=.0041(20/41)^{a-2},$$

where $a_i$ are the row sizes. Every identifying tree on these N words has height

$$H\ge D+\sum_i b_{a_i}-O(\log(n+1)),\qquad b_a=\frac{17(.7)^a c_a}{131200a^2}.$$

If all widths are at most four take $b_a=c_a$. D is a product estimate. Part of the bonus comes from correlation, so it need not all be a gain over $\log N$.

## The exact layer

Write $\rho=\Pr(W=d\mid E)$. Then $\rho=\Omega(1/\sqrt{n+1})$ even below the number of rows.

Use $\operatorname{Var}(W\mid E)\le n/4$ from [Forcing triple misses](TRIPLE_MISSES.md). For each label choose one other label per incident row as an alternative. Join labels to their alternatives. Every induced subgraph has at most twice as many edges as vertices by counting outgoing choices, hence a vertex of degree at most four. Greedy deletion of a minimum-degree vertex and its neighbors yields an independent set I of at least n/5 labels.

Reveal everything outside I. Call a member of I free if all its chosen alternatives are defective. Its chance of being free is at least $p^2$ by positive association under the original product law. Thus with probability at least $p^2/10$ there are at least $p^2n/10$ free members by the expectation bound and the maximum n.

Reveal the other members of I too. All rows touching a free member already have a witness. The remaining m free bits are therefore independent Bernoulli p. The conditional mean of W given this disclosure has variance at most n/4 by total variance. With probability bounded below we have both $m\ge p^2n/10$ and conditional mean within $3\sqrt n/p$ of d, by Chebyshev. For large n the needed binomial value is within a fixed multiple of $\sqrt m$ of mp. Stirling's bounds give probability at least a constant times $1/\sqrt m$ there uniformly. For bounded n the weight support is an interval by upward closure, and each feasible word has probability at least $.17^n$ after conditioning.

## Grouping hits

Exactly $\log N=D+\log\rho+R$, where R is the log ratio of the probability of E to the product of row hit probabilities. Match any disjoint pairs of row indices that share a label. Positive association applied to these grouped events and unmatched rows gives R at least the sum over matched pairs of

$$\log\left(1+\frac{q^{a+b-j}(1-q^j)}{(1-q^a)(1-q^b)}\right)\ge .17q^{a+b}$$

for sizes a,b with j shared labels. Use $\log(1+x)\ge x$ for $0\le x\le1$ after lowering the fraction to $.17q^{a+b}$.

For widths at most four take a maximal matching. Each matched edge covers its endpoints and at most six other neighbors, and all nonisolated rows are covered. The fraction is at least $q^7/[(1-q)(1+q+q^2+q^3)^2]$, increasing since the reciprocal is a product of decreasing positive functions after dividing the square by $q^7$. At .7 it exceeds .04, paying eight times .0041 in log gain. Apply [Block gain](BLOCK_GAIN.md) to isolated rows with all other rows as exterior. Its proof only needs independence from that exterior. This pays isolated credits with penalty $2\log(1/\rho)$.

## No width bound

Call a row of size a easy if each neighbor of size b satisfies $q^b\le c_a/(16a)$. Easy rows are mutually disjoint since $q^a>c_a/(16a)$ for all a and any easy row has strictly larger neighbors. Omit all their neighbors in the reference law only. By positive association the conditional chance of all omitted hits given the retained hits is at least the product of their individual probabilities. Thus every true word still has reference mass at least $(\rho/N)\prod_{\rm omitted}(1-q^b)$. Using the same telescoping proof for easy rows, the extra penalty beyond $2\log(1/\rho)$ is at most

$$-2\sum_{\rm omitted}\log(1-q^b)\le4\sum_{\rm omitted}q^b\le\frac14\sum_{\rm easy}c_a.$$

Here each omitted $q^b<.01$ and a row of size a has at most a neighbors.

For every other row choose one neighbor with $q^b>c_a/(16a)$. Then $b\le40a$ since $.83^{40}<.001$ and $.001^a<c_a/(16a)$ by induction from two. Put independent continuous uniform priorities on all overlap edges and retain edges first at both endpoints. These form a matching. Each chosen edge survives with probability at least $1/(a+b)$ and is chosen by at most two endpoints. By the grouped bound on the original E and linearity of expectation, R pays at least

$$\sum_{\rm not\ easy}\frac{.17q^a c_a}{32a(41a)}.$$

Together with the easy-row credits and the local probability estimate this proves the result. Run `python -B -m unittest test_interleaved_gain` for checks.
