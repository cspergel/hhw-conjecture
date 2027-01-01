# Entropy gain with mixed fresh and previously tested items

Unreviewed research draft. The coefficient is small. This rules out attaining the counting rate in the stated interval but falls well short of the HHW cutoff.

For $1-2^{-1/3}\le d/n\le1/3$ we obtain for arbitrary adaptive trees

$$M(d,n)\ge\log_2\binom nd+10^{-12}n-2\log_2(n+1).$$

No run of disjoint openings is required. The issue is how a test can keep mixing one fresh item with previously tested items at almost no immediate entropy cost.

## More general form

Fix $p\in[1-2^{-1/3},1/3]$, $q=1-p$. Start with f free bits, b disjoint positive pairs, t disjoint positive triples and a separate exterior with any positive clauses. Use independent Bernoulli p bits conditioned on these hits as reference. Let $\rho$ denote the reference probability of weight d and N the positive number of allowed weight-d words. Put $\delta=10^{-12}$ and $c=.001$. With logs base two, the height satisfies

$$H\ge\log N+\delta f+c(b+t)-5\delta L_0-2\log(1/\rho).$$

Here L is the live exterior label count minus half the maximum matching size of its positive pair rows. Its initial value is $L_0$. The free-only result follows with $p=d/n$ since the binomial mode d has probability at least $1/(n+1)$.

## Reference and accounting

Use the uniform true law on the N words. As in [Block gain](BLOCK_GAIN.md), maintain a reference measure by restricting the original product weights, divided by the initial hit probability. We will occasionally drop clauses. Every true candidate keeps its original mass $\rho/N$. A normalized reference factors into pending objects (free bits and positive pairs and triples), fixed bits and the exterior conditioned on its positive clauses. Delete fixed goods from queries and clauses. Fix singleton positives defective, removing satisfied clauses. Skip a test meeting a fixed defective or reduced to empty, keeping the state.

Retiring an object moves all its bits and constraints into the exterior. Keep pair clauses even if redundant until an endpoint is fixed. When exterior labels are fixed, matching size can fall by at most their number, so L cannot increase. Adding positive clauses on existing labels also cannot increase L. Every live exterior bit has probability at least p of being defective. More generally the chance of missing s such labels is at most $q^s$ by positive association under the underlying product law.

Let V be total pending credit ($\delta$ per free bit and c per positive object) minus $5\delta L$. At each query write u for the true probabilities, r for ratios of child to parent reference masses, k for the number of pending objects touched. It suffices to prove

$$1-h_2(u)+2\sum_a u_a\log(u_a/r_a)\ge \mathbb E_u[V_{\rm before}-V_{\rm after}].$$

Indeed the sum of answer entropies in expectation is $\log N$. At a true leaf of reference mass R with m pending objects the true word has mass $\rho/N\le R(.794)^m$ by independence. Each pending atom is bounded by .794 using a zero bit, or the all-ones probability. Thus the log ratios telescope to at most $\log(1/\rho)+\mathbb E[m]\log(.794)$. This absorbs the terminal V since $V\le cm$. Sum the displayed inequality to conclude.

## Rules and verification

Unless stated otherwise enforce the answer and retire all touched objects. Write $C=4/(3\ln2)$. For ordinary enforced answers the left side is at least $C(r_{\rm hit}-.5)^2$ by the binary Pinsker calculation in Block gain. The drop is at most $.001001k$ since each touched object adds at most three exterior labels. For free objects alone it is at most $6\delta k$.

1. If k is zero use ordinary enforcement. If $k\ge12$ ignore hits completely and enforce misses with retirement. The miss ratio is at most $.794^k$. Subtracting the expected drop, the same binary minimization as in Block gain leaves at least
$$1-3\log(1+(.794^2\,2^{.001001})^4)>0.$$

2. For $1\le k\le11$ and reduced width at least four the reference hit is at least $1-.794^4$. Pinsker pays all eleven objects.

3. For width at most three touching a pending positive object, use ordinary enforcement. A lone triple member alone has hit probability $1/(1+q+q^2)\le9/19$. A lone pair member has probability at least $1/1.794$. At least two members of the same positive block hit with probability at least $2/3$. A triple member has hit probability at least $2(1-2^{-1/3})>.412$. With any outside live padding it thus gives at least $1-.588(.794)$. This last bound pays for one positive object and up to two free bits (use actual drop at most $c+15\delta+12\delta$). With two or more positive objects the hit is at least $1-.588^2$, paying for three objects. Pair members with padding only improve their hit probability.

4. With only free pending bits touched, a pure singleton has hit probability at most one third. For a pure free pair or triple enforce the answer, keeping it as a pending positive object on hit and fixing the goods on miss. With w the true hit probability use
$$1-h_2(w)+cw\ge1-\log(1+2^{-c})>.00049.$$
This pays the original free credits.

5. For one free bit plus one or two exterior labels, consider a maximum matching before the test. If one exterior label is queried and unmatched, a hit adds a vertex and a disjoint pair edge, increasing L by at most .5. A miss removes at least that unmatched vertex, decreasing L by at least one. For a matched label a hit increases L by at most one. A miss removes both endpoints of its matched edge since the mate becomes forced, decreasing L by at least 1.5. For two queried exterior labels a hit increases L by at most one and a feasible miss decreases it by at least two. Indeed they cannot be matched together and each matched vertex removed takes its mate with it. Any additional deletions only improve these bounds.

Consequently for true hit probability $.5+x$ the expected drop is at most $\delta(-.25+15|x|)$. This is paid by $1-h_2(.5+x)\ge2x^2/\ln2$ by completing the square.

6. For two free labels and one exterior label y let the reference hit probability be r. It is at least $1-q^3\ge.5$. If $r\ge.5+4\cdot10^{-6}$ ordinary Pinsker pays $12\delta$. Otherwise erase all exterior clauses incident to y before enforcing this answer. This makes y an independent free bit. The mass multiplier is exactly the old marginal of y being defective divided by p, since the slice with y defective is unchanged. It is at most
$$1+\frac{r-(1-q^3)}{pq^2}\le1+\frac{4\cdot10^{-6}}{.2(2/3)^2}.$$
Removing y from the exterior cannot increase L. Keep the three labels as a pending triple on hit and fix all three good on miss. The two reference ratios are the ordinary new answer probabilities times the multiplier. The extra cost is twice the log of the multiplier, less than .00014. The .00049 from step 4 covers this and two free credits.

This exhausts the reduced queries. In particular near balance in step 6 is what makes deleting earlier constraints affordable. The bound allows arbitrary interleaving, but the exterior penalty can outweigh the gain if many constraints are present initially.

Run `python -B -m unittest test_interleaved_gain` for checks. They are not a formal verification.
