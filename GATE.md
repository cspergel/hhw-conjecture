# How much can balanced auxiliary tests reveal?

Unreviewed continuation of [MOMENT](MOMENT.md). There are two results here. A pre-existing dependence can be revealed by tests with zero limiting entropy deficit, even after the prescribed balanced openings. Conversely, a particular extreme posterior can occur only rarely in a predesignated group under the product opening model below. The upper bound is sharp in the limit.

The distinction between **revealing** dependence and **creating** it matters. We start at a feasible positive-clause history. We give no cheap way to reach that history from an unconstrained root.

## 1. Model and numbers

Take $k$ disjoint positive triples, with all $2k$ exterior singleton masks distinct. Let $E_i$ mask the first probe and $A_i$ the second. Write $p,q,\nu,g,m$ as in JOINT, $h=p^2/(1-q^3)$, and set
$$
x=(2-p)/(4-p),\quad H=(1-x)/2,\quad
E=1-x/\nu,\quad A=1-H/[E\nu+(1-E)qg].
$$
Before opening, require that on marginalizing auxiliary coordinates the masks are independent with positive probabilities $E,A$, independent of the triples. These are about $.200559,.312164$. Each first miss has probability $x$ and the second miss given a first hit has probability $1/2$. The event of $k$ double hits has probability $H^k$. Below, all posterior probabilities are conditional on those hits.

Let $\mu$ denote the auxiliary-free product model with mask parameters both $p$, conditioned on the same hits. Its normalization per block and tested-mask marginal are
$$D=p^2+2pqg+q^2h,\qquad e=(p^2+pqg)/D.$$
Test the **second** originally probed member on return. By exchangeability in $\mu$ the MOMENT construction applies with the names interchanged. Write $i=\sum A_j$, $j'=\sum E_j$. The starting density relative to $\mu$ and the difficult target density are
$$
U=b^k\beta^i\alpha^{j'},\qquad V=.45+.55\,{\bf1}_{i=k}/e^k,
$$
$$
b=\frac{(1-E)(1-A)D}{q^2 H},\quad
\alpha=\frac{Eq}{p(1-E)},\quad \beta=\frac{Aq}{p(1-A)}.
$$
These integrate to one. The target is exactly the mixture in MOMENT §II, with all second masks positive in the .55 component. It defeats the specified sequential splitting schemes for $k\ge7$.

## 2. A probability bound from one edge

From the all-double-hit state allow arbitrary adaptive observations of exterior coordinates **other than these masks**, never touching these triples. Stop at a history-dependent cut. Assume the exterior law before the openings was obtained by conditioning a Bernoulli-$p$ product on increasing constraints. We work before imposing an exact count.

Every resulting posterior density $W$ relative to $\mu$ is increasing in the mask vector. Indeed for each fixed exterior assignment the auxiliary transcript is fixed independently of the mask setting, and the initial acceptance indicator is increasing in the masks. Integrating the indicator over assignments giving that transcript preserves monotonicity. The triple probabilities conditional on the masks and hits never change.

Take any edge that flips the last zero second mask to one while the first masks are all zero. Write $\Delta W$ for its upper minus lower density. This is a nonnegative martingale evaluated at the cut, since the posterior densities average to $U$. More precisely its process over observation histories is a martingale. Consequently
$$
\Pr(W=V)\le \delta_*=
\min\left\{\frac{b^k}{.45},
\frac{b^k\beta^{k-1}(\beta-1)e^k}{.55}\right\}.
$$
The first term uses the density at the zero vector, the second uses the edge. In fact these are exactly the conditions for $U-\delta V$ to be nonnegative and increasing. The only positive jumps of $V$ are on last-second-mask edges, and among those the jump of $U$ is smallest when all first masks are zero.

For $k=7$ the edge binds and $\delta_*=.0274983389\ldots$. Even the probability of **ever** reaching $\Delta W\ge\eta\Delta V$ is at most $\delta_*/\eta$ for $0<\eta\le1$ in this case, by stopping at the first crossing. This controls a neighborhood without requiring exact equality. The edge alone is a diagnostic, not a characterization of all unpayable pools.

### Multiple candidate groups

In the independent marginal opening model, open a bank of $T$ blocks first, and predesignate $M$ seven-subsets before any openings. The choices of which successful group to use and when to inspect its posterior may still be adaptive. For each candidate, after its own double hits, observations of the other blocks and auxiliaries count as exterior observations until its first mask or member contact. The event of selecting that first contact is decided by the prior history. Count a candidate at most once. Thus the expected number selected above the edge threshold is at most $M H^7\delta_*/\eta$, even with overlapping candidates. This uses linearity of expectation, not independence of their selections.

For example, if these contacts each retire just their seven state-0 registrations at price $a=.22146$, their expected charge is below $.000003665 M/\eta$. With $M\le T$ and $\eta=1/2$ this is smaller than LOCAL's numerical margin per opening. This comparison is only for the indicated class and law. An unrestricted tree can select from far more candidates, use the masks directly, or start with different marginals. Small initial divergence by itself does not transfer an arbitrary event-frequency estimate.

## 3. Attaining the probability bound with fair tests

Let $d$ be a number of auxiliary Bernoulli-$p$ bits, $l$ their sum and $s$ an integer cutoff. Put
$$
w_l=(p/q)^{(l-s)_+},\quad
\delta=\mathbb E[w_J],\quad J\sim\mathrm{Bin}(d,1/2).
$$
Choose $\delta<\delta_*$. Then $R=(U-\delta V)/(1-\delta)$ is an increasing probability density. With $W_l=w_l V+(1-w_l)R$, impose an exterior acceptance probability proportional to
$$
(q/p)^l W_l(\text{masks}).
$$
Use one common scaling factor small enough that every acceptance probability is at most one. This function is increasing in the masks. It is increasing in the auxiliary bits as well, because both coefficients $(q/p)^l w_l$ and $(q/p)^l(1-w_l)$ are nondecreasing.

After the double hits, the original mass $p^l q^{d-l}$ of any particular auxiliary string cancels the factor $(q/p)^l$ up to the same constant for all strings. Each $W_l$ integrates to one against $\mu$, so the string is uniform. Its posterior is $W_l$, and the average posterior is $U$. Before the openings, marginalizing the string gives a mask tilt proportional to $U$, hence exactly the required independent probabilities $E,A$. The triples are untouched by acceptance.

Now test the auxiliary bits individually. Every next test is fair on **every** reached branch. The posterior is $V$ when $l\le s$. With $d=50,s=17$, the conditional reach is $.0164195688\ldots$ and $\delta=.0225264448\ldots$. Thus none of these intervening tests supplies an entropy deficit to fund the later loss.

For sharpness, $\delta-\Pr(J\le s)$ is at most $(p/(q-p))\max_j\Pr(J=j)$ by summing a geometric tail. This tends to zero. Take the largest cutoff with $\delta<\delta_*$ as $d$ grows. Successive values of $\delta$ differ by at most the largest atom (sum the differences of the shifted weights). Hence the reach approaches $\delta_*$. This proves sharpness in the closure of the model.

## 4. Returning to actual OR histories and an exact layer

For fixed $d,k$, realize the increasing acceptance function to arbitrary relative accuracy with fresh Bernoulli-$p$ bits. Interpret their string as a binary integer and require it to exceed a threshold decreasing with the desired acceptance probability. The largest atom is at most $q^L$ for $L$ extra bits. This is one increasing event on masks and auxiliaries, expressible by positive clauses using its maximal false vectors. All target weights are strictly positive, so the relative error can be made uniformly small. The history can be extremely costly. We make no claim about its original probability, height or optimality.

For a fixed choice such as $k=7,d=50,s=17$, take $N$ independent copies, increasing the precision with $L=O(\log N)$. Open all blocks, then inspect auxiliary strings only on all-double-hit groups. On success issue the seven-member return query. With $m_0=O(N\log N)$ nonreservoir bits append $R_0=N^4$ unrestricted bits and condition on total count $\lfloor pR_0\rfloor$. The binomial reweighting argument of FIRST §5 changes all nonreservoir probabilities by a uniform relative $1+o(1)$, even after conditioning on feasible nonreservoir histories. The divergence cost is $O(\log N)$. The auxiliary tests are now asymptotically fair and have total deficit $o(N)$. The difficult query is reached an expected $(H^7\Pr(J\le17)+o(1))N$ times. The strict seven-member splitting obstruction persists by continuity of the finite conditional laws and optimized entropy expressions.

The reservoir gives a density far from the conjectured boundary. This is a feasible adaptive prefix, not a demonstration of a minimax policy. The example rules out paying the entire loss from intervening test deficits alone. It does not rule out using the original cost of establishing the clauses, other branches' surplus, or a different price.

[Checks](test_gate.py) enumerate the seven-block mask patterns, verify the edge bound and its failure above the limit, and check monotonicity of the fair-test construction.
