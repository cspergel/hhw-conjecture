# When two probes share an exterior item

Unreviewed local argument. The [three-payment ceiling](RESERVOIR.md#6-why-the-three-listed-payments-alone-fall-short) omits the costs of later tests. Here one such cost can be bounded even when a test addresses many earlier blocks. This note does not claim an improved minimax ratio.

## 1. Setup and result

Use the fixed-tree setting of [CUT §1](CUT.md). The reference $Q$ is the Bernoulli product of parameter $p=(3-\sqrt5)/4$ conditioned on positive clauses before imposing the count. The actual law $P$ is on the exact layer with $D=D(P\Vert Q)$ in bits. Write $q=1-p$ and

$$
n=\frac{q+q^2}{1+q+q^2},\quad h=q(1-n),\quad v=\frac{p}{2-p},
\quad x=\frac{2-p}{4-p},\quad b=(1-x)/2,\quad e_0=1-x/n.
$$

Use nonoverlapping first-touch blocks on distinct initially isolated positive triples before a common cut $Y$. Select by entry history. On the first hit the next test is immediate. The probabilities of a first miss and a second miss given a hit are uniformly $x+o(1)$ and $1/2+o(1)$ under $P$. In this section both masks are the **same single live exterior item** $i$, after removing positions in earlier negative tests. The probes are $u_1\lor i$ and $u_2\lor i$. No third test is required. Let $T$ be the expected number of selected blocks, tending to infinity with $D=o(T)$.

On two hits register the triple and its item until a negative query containing the item, a retest of any triple member, or the cut. A retest takes priority over a simultaneous negative. Never register an item twice while it is pending, keeping the earlier registration. Count the following losses.

- $R$ counts first-miss pairs retested on either surviving member before the cut.
- $W$ counts registrations terminated by a triple retest **while the item is zero**. This is an analytical count, never used to choose queries.
- $Z$ lists the actual bits of the registrations still pending at the cut, in public order. Its length and indices are determined by $Y$.

Then the worst-case depth satisfies

$$
L\ge H(P)+.098435\,T-\mathbb E R
-.75\,\mathbb E W-.375 H(Z\mid Y)-o(T).
\tag{1}
$$

The reward exceeds the local golden-point requirement $.0877594\ldots$ if these losses are negligible. In particular this is so when first-miss pairs remain untouched, and after double hits the mask value is always determined by the cut before the triple is retested. These are restrictions on the protocols. The bound does not rely on a reservoir or on credit for the surviving triple.

## 2. Why padding and pooling cannot eliminate this cost

Fix a real history under $Q$ with a pending registration. The only tests on its triple are the two hits. Integrating out the independent positive triple multiplies the exterior weight by 1 if $i=1$ and by

$$t=\Pr(u_1=u_2=1\mid \text{positive triple})=p^2/(1-q^3)$$

if $i=0$. Pending triples are disjoint and none of their bits is a pending mask item. Earlier use as a mask precludes first touch, and later use ends registration. Thus these factors multiply. All other conditions on the remaining coordinates are fixed zeros or increasing events. No pending item has been fixed zero by a miss. Even conditional on every other exterior coordinate, the chance of a pending zero is at most

$$u=\frac{qt}{p+qt}=.2472135955\ldots <.248.$$

For a proposed query exclude registrations whose triple would be retested now. If it contains $k\ge1$ remaining registered items, its reference miss probability $r$ satisfies $r\le u^k$ by successive conditioning. This holds with arbitrary padding. Write $y$ for the actual conditional miss probability.

**Scalar bound.** In bits, for all $0\le y\le1$ and $r\le u^k$,

$$1-H_2(y)+100d_2(y\Vert r)\ge .75 k y.$$

Minimizing the left side minus the right side over $y$ gives

$$1-101\log_2\left[(1-r)^{100/101}+r^{100/101}2^{.75k/101}\right]$$

by binary entropy maximization, with endpoints by limits. The bracket increases for $r\le1/2$. For $k=1$ substituting .248 gives a minimum greater than .002. For $k\ge2$ substitute $4^{-k}$ and use concavity to bound the bracket above by

$$1-\alpha 4^{-k}+2^{-\beta k},\qquad
\alpha=100/101,\quad\beta=(200-.75)/101.$$

This decreases for $k\ge2$, since $(1-2^{-\beta})2^{(2-\beta)k}>3\alpha/4$ there. At two the resulting lower bound exceeds .56.

On any selected probe $y\ge .46$ for large $T$. If $k>0$, its divergence is bounded below by a positive constant since $r<.248$. Consequently the expected number of these collisions is $O(D)$ by the chain rule. This also bounds skipped duplicate registrations, since a duplicate requires that the first probe already contained a pending item. On collision probes the scalar bound pays for all expected deletions using at most a constant times their divergence alone, since $1-H_2(y)\le1$. On all other deletion queries use the displayed scalar bound directly. Thus if $N_-$ counts registered items removed by a negative query,

$$\mathbb E\ell-H(Y)\ge (1-H_2(x))T+.75\,\mathbb E N_- -o(T).$$

Here $\ell$ is the cut depth. The first probe deficits have been counted only once. The argument also works if other near-balanced probes are reserved for a separate calculation, since their collisions likewise cost only $O(D)$.

## 3. Counting zeros and paying for the first miss

The expected number of double-hit blocks with $i=0$ is $(b-e_0)T+o(T)$. Indeed two hits occur at rate $b+o(1)$, and every $i=1$ forces both hits. The mask-one rate is $e_0+o(1)$ in aggregate by the [sparse inspection argument](REUSE.md). At a conflict-free inspection the first-miss indicator $U$ has reference expectation $n(1-\Pr_Q(i=1))$, with probabilities conditional on the enlarged history. Transfer the bounded linear identity for $U+n\mathbf1_{\{i=1\}}-n$.

For clarity, inspect only the bit $i$ and the three triple bits on a successful independent coin of probability $\epsilon$. Skip if any was recorded earlier. Each recorded position conflicts with at most one later first-touch triple, and when reused as a mask it is permanently deleted with conditional probability at least .46 at the first test. The latter expectation uses only real histories and coins. Thus the expected number of skipped successes is $O(\epsilon^2 T)$. Pinsker and the augmented chain rule cost $O(\sqrt{\epsilon TD})$ for inspected sums. Divide by $\epsilon$ and let it tend to zero with $D/(\epsilon T)\to0$. The same argument gives $vxT+o(T)$ expected double-defective first-miss pairs before retesting losses.

At the cut the reference probability of a specified $Z$ with $s$ zeros is at most $u^s$. Conditional cross entropy and data processing therefore give
$$2\,\mathbb E[\#\text{ zeros in }Z]\le H(Z\mid Y)+D.$$
This allows disclosure by implication on the exact layer without assuming the product law survives the count. Each zero double hit is a duplicate, a deletion, a retest loss, or a pending zero. Hence
$$\mathbb E N_-\ge (b-e_0)T-\mathbb E W-\tfrac12 H(Z\mid Y)-o(T).$$

At the cut apply CUT (1) with **no auxiliary answers**, using only untouched first-miss pairs. Each remains isolated because neither survivor was queried again. Subtract at most one per retested pair. Combining the bounds gives (1) since

$$1-H_2(x)+vx+.75(b-e_0)=.0984359979\ldots.$$

## 4. How common must the shared case be?

In the general near-balanced two-probe setup, apart from $o(T)$ blocks in expectation, each of the first two masks is a singleton after removing earlier zeros. To see this, under the actual public history both reference answer probabilities approach their targets except on a negligible fraction by the divergence chain rule. The second probability is charged with first-hit probability bounded away from zero. An empty first mask gives miss $n$, and at least two live items give at most $nq^2<x$. For one live item its reference marginal therefore approaches $e_0$.

Write $e,a,j$ for the two mask hit probabilities and their intersection under this entry reference. The hit-miss probability is
$$ne+h(1-e)-ha-(n-h)j.$$
An empty second mask would give nearly .38168 instead of $b=.26253\ldots$. If it contains at least two live items, then $a\ge1-q^2$ and $j\ge pa$ by the increasing-event argument. The hit-miss probability would be at most $.25070+o(1)$. Both alternatives have a fixed gap. The remaining cases are therefore a shared singleton or two distinct singletons. This does not force a positive fraction of shared items.

For a mixed collection of the three-probe blocks in [RESERVOIR §5](RESERVOIR.md), let $T$ now count all blocks in expectation and $S$ count the shared ones in expectation. Apply the deletion argument to shared blocks and retain the reservoir payments **instead of** the first-miss payment from (1). When $S=o(T)$ the extra term is immaterial. Otherwise the same sparse bounds apply at scale $T$. With negligible reservoir shortages, retesting losses, $H(M\mid Y)$ and $H(Z\mid Y)$, and $\mathbb E W=o(T)$, the resulting coefficient for two free items per retained pair is at least
$$.0709674+.75(b-e_0)S/T-o(1).$$
Thus $S/T\ge .37$ suffices for this local comparison. No lower bound of .37 is asserted. The shared-item calculation stands separately from the variable-spare proof.

## 5. Nonvacuity and limitations

A family of positive clauses can realize the shared two-probe probabilities. For each block take a fresh positive triple, one exterior bit and $m$ independent auxiliary bits before conditioning. Impose the increasing event that the exterior bit is one or the auxiliary count reaches a chosen threshold. This event is expressible by positive OR clauses, one for each maximal failing assignment using its zero positions. Choose the binomial upper tail approaching $p(1-e_0)/(q e_0)$ as $m$ grows. The largest binomial atom tends to zero, so the resulting marginal tends to $e_0$. Then $n(1-e_0)=x$ and $h(1-e_0)=b$ by substitution at this $p$.

Take $B$ independent copies with $m=B$, and condition on a mode of the total count. The divergence is at most $\log_2(1+B(B+4))$. Run the two probes for each copy and read the exterior bit directly after two hits. Cut before any further tests, then complete by individual testing. At entry count a block only if both actual conditional answers are within a vanishing tolerance of the targets. The reference on unused copies is unchanged. By Pinsker and the chain rule all but $o(B)$ blocks qualify in expectation, choosing tolerance larger than twice the reference approximation error and at least $B^{-1/4}$. There are no retests of survivors or unresolved registrations at the cut.

This example establishes consistency in the stated general clause model. It does not give a bounded-degree construction, an optimal tree or a linear density in the total number of items. Distinct singleton masks, early retests, the occurrence rate in minimax reductions and the global count argument remain open. See [test_disclosure.py](test_disclosure.py) for finite checks.
