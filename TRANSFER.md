# First reuse after information arrives from elsewhere

Unreviewed extension of [RENEWAL](RENEWAL.md), conditional on earlier comparison and rolling lemmas. Section 6 discusses a separate finite reduction using Jung's preprint. No finite lower-bound stream was replayed here.

## 1. A different exception count

In this policy we count **attempts**, before testing whether they miss or receive a later return payment. An ordinary attempt uses a fresh Gibbs M, either at a wing (A) or pendant (P). A discharge uses a queued pattern. Use the pre-tail window of FOREST. Only ordinary attempts can be parents. Allow the following sources for a child that is itself an ordinary attempt, choosing one eligible source in fixed order before the answer.

* A hit block on its first subsequent retained examination.
* A free bit from an ordinary miss, on its first examination after an unprotected activating hit. This includes a clean free survivor from a wedge leaf miss.
* A wedge from an ordinary miss, on its first examination after an unprotected activating hit on that wedge.

Here activation means the contact ending clean status. The child may be arbitrarily far away in time. In particular there may have been any number of observations on other positions, even positions previously tested together with the proposed source. A first examination consumes the opportunity whether or not it supplies a child. A skipped portion of a private test is not an examination.

Let E count attempts without such an assignment, including all discharges. Write Q for the discharge count and J for the total **ordinary** attempt weight with prices 1 for A and $t=1.166$ for P. The proposed inequality is
$$
1.166\,\mathbb E E\ \ge\ .008\,\mathbb E J+.903\,\mathbb E Q-o(H).
$$
In particular the low-fallback regime forces more than $.000398H$ exceptions in expectation. Unlike the repeated-free-use count in RENEWAL this one allows the first return of a wedge after its probabilities change, and allows a free descendant to feed a pendant. It does not control repeated examinations of the same source.

## 2. Funding a later low-miss cutoff

In the mixed weight-one through three policy of FOREST use the low-miss rule through .437, instead of .425. Keep the original rules at all other sizes. Below .425 nothing changes. In the added interval use $a(E_0-pC)$ from RESTART section 2 for protecting the retiring units, where $a=.0081$, $E_0$ is their total mean zero count and C their mean conditional on a miss. For clean product cap u and candidate rows $(u_i,V_i,g_i)$, check
$$
\min_{0\le p\le\min(.437,u\prod u_i)}
\{1-h_2(p)+(aC+\sum V_i)p\}>aE_0+\sum g_i.
$$
The finite check covers all clean selections of weight through three without a center and at most three other candidates. A center or four other candidates already give a cap below .425. The sole tilted wing step starts at .46 and its smaller multiplier exceeds .98, so that its actual probability remains above .437. Discharges retain the separate .358 lower bound. Thus an unprotected activating hit has public comparison miss probability at least .437 except for a discharge touching one clean free bit.

Use the SHIELD rolling inequality without optional surpluses. Nothing requires the old policy's attempt counts to equal the new ones.

## 3. A first examination can see new evidence

Use $z=.235$, $s=1/(1+z)$, and write l for the miss probability of a wedge leaf and d for that of both leaves. Then $l<.702$ and $d<.569$. By the eligibility windows any individual mask position of an A child must have current zero probability greater than .639, and for P greater than .739. As in RENEWAL, an untouched P hit can feed only A: even forcing its pendant positive leaves every zero marginal below .739. Thus an A hit supplies at most t, and a P hit at most one.

**Free descendants.** A clean free bit under consideration supplies at most one child. The activation hit has probability at most .563. The probability of activation hit and free bit zero is at most $s-.437<.373$. Add .079 to both bounds for a discharge activation. Every P assignment needs the free bit's probability of zero at its return to exceed .739. Hence the expected assigned weight per free bit is bounded in aggregate by
$$
v=.563+.166(.373/.739)<.647,
$$
with extra allowance $.079(1+.166/.739)<.097$ per discharge. This uses a budget of actual zero labels, not a claim that the original probability is unchanged following a hit.

**Wedge exposed at one leaf.** Write its clauses as xb, xy. Suppose the activation tests b but neither x nor y. If b is zero then x is forced and y is free. If b is one, xy is a positive pair. Until the next examination these conditional laws given b are unchanged even if the other padding is revisited. In particular neither leaf can feed P: b has zero probability at most l since any intervening evidence away from the wedge only reweights the outside part of its positive OR. The unqueried y then has zero probability at most its original l, since $\Pr(y=0\mid b=0)=s>1/(2+z)$. The center has zero probability at most $1/(2+z)$.

For y to feed A one therefore needs
$$
\Pr(b=0\mid\text{current public history})>
\frac{.639-1/(2+z)}{s-1/(2+z)}>.528.
$$
Selecting b itself needs more than .639. If either is used, charge at most one child to that hit. At the activation step b is zero and the whole test hits with probability $l-p$, where p is the full miss probability. On the alternative miss branch a single free descendant survives. Thus the combined weight allowed per wedge exposed this way is at most
$$
\frac{.702-p}{.528}+pv<.785\qquad (p\ge .437).
$$
The discharge allowance for a later free activation is counted only once.

**Both leaves.** If both were tested in the activation, condition on whether both were zero. Otherwise the wedge is a triangle with at least two ones, so each position has zero marginal $1/(3+z)$. If both were zero, x is one. The posterior probability of both being zero is at most d by the same positive-OR argument. Thus P is impossible and an A assignment needs the probability of both zeros to exceed
$$
(.639-1/(3+z))/(1-1/(3+z))>.477.
$$
The activation supply is at most $d-p$, and $(.569-.437)/.477<.785$. There is no free survivor on the miss branch. Center contacts get low-miss protection. Other protected hits supply no child and a protected-step miss has at most one free survivor, also covered by .785.

## 4. Exact-law audit

There is a subtlety in converting the posterior thresholds into counts. A public comparison posterior is not automatically close to the corresponding exact posterior after conditioning on input types. Use the actual answer at the **child** instead.

For a selected wedge return through y, record the original tested b for analysis at activation, keeping the rest of the wedge hidden. Until its first subsequent examination no observation selects the hidden part. Under the comparison law its conditional zero probability for y is $1/(2+z)+(s-1/(2+z))1_{\{b=0\}}$. Dropping other padding only increases the child miss probability. Multiply by the fresh wing miss probability $m(a)$. The new ordinary recipient is independent in this record. The public record separately gives at least .467 per selected A child. Divide by $m(a)$ and use $.467/m(a)>.639$ to recover the aggregate .528 threshold. For a return through b, the upper factor is simply its recorded zero indicator. Sum the two bounds over the disjoint selections. The two-leaf case records the both-zero indicator instead and proceeds identically. For a P child of a retired free bit, record its value and use $.468/m(y)>.739$.

More explicitly, expose the required clean restriction when its first contact occurs. On an activating hit with no active successor, record the indicated bit or indicator, not all residual values. On a clean miss defer any surviving free position. A hit entering an active continuation cannot be used as an old source on its first return, so it need not be given the deferred wedge record. At first subsequent examination release any remaining hidden pattern as needed. To measure the activation supply on hits and also on misses one can record the queried leaf or both-zero indicator on either outcome. It is already known on a miss. If the new recipient itself creates a clean unit, defer its residual on its own miss as in FOREST. Public assignment times and choices fix these record operations. The estimates use bounded local zero indicators, observable child answers, and a bounded number of selected labels per attempt. Apply the same divergence chain rule to the public record and the auxiliary record separately. This gives the inequalities summed over selections with total $o(H)$ error. In particular no budget is spent repeatedly on the unknown outside padding of an activation.

## 5. Summation

An A miss contributes at most .785 in aggregate before the discharge allowance; a P miss contributes at most $2v$. Use the actual branch counts and then the public transfer. The endpoint checks are
$$
.533t+.467(.785)<.992,\qquad .470+.530(2v)<.992t.
$$
The first expression is worst at the lowest A miss probability, the second at the highest P miss probability. Thus assigned ordinary child weight is at most $.992\,\mathbb E J+.097\,\mathbb E Q+o(H)$. The remainder must fit in ordinary exceptions of weight at most $t(E-Q)$. This gives section 1, even discarding part of the positive Q coefficient. For $R\le .0001H$ use $\mathbb E J\ge B-O(1)\ge .0002342H/.00403-O(1)$.

The policy allows many exceptions supplied by blocks touched again after their first return, by new noneligible sources and by discharges. A lower bound on their number is not an exclusion. High rolling fallback remains open.

## 6. Jung's two finite cores

Henry Chan Jung's [two-boundary-case preprint](https://doi.org/10.5281/zenodo.24975935), sections 1–3, uses two positive triples, either disjoint (U) or sharing one position (V). The v1.0.1 paper gives the same reduction. Jung proves sufficiency by a case split on the second query. The following converse also follows from [REPLAY section 1](REPLAY.md), using Leu's positive-pair identity and the elementary pair upper bound there.

Let $r\ge3$, $n=3r+2$, suppose $M(r,3r)=3r-1$ and $M(r-1,3r-1)=3r-3$. Then
$$M(r,n)=3r\quad\Longleftrightarrow\quad C(U),C(V)\ge3r-2.$$
For sufficiency use Jung's Lemma 1 with $k=3r-2$, then the small first-test miss or positive triple restriction and the standard upper bound. For necessity, test the two specified triples in order, stopping this schedule at the first miss. A first miss gives total cost at most $1+(3r-2)=3r-1$. A second miss for U leaves one positive triple on $3r-1$ items, costing at most $3r-3$ more by REPLAY. For V it leaves a positive pair, costing $1+M(r-1,3r-2)\le3r-3$ by the pair upper bound. Thus if either double-hit family cost at most $3r-3$, the entire problem would cost at most $3r-1$. This is a synthesis of the two reductions; no novelty claim is made.

The local checker reproduces Jung's four Table 1 sizes and informative representative counts. At the next step $r=8$, the U and V sizes are 707617 and 785137, with 101 and 152 first-query representatives by the same symmetry rule. To get the next boundary via Leu one needs both costs at least 22, assuming the earlier rows. Counting the candidates does not prove that. The companion lower-bound certificates for the earlier cases have not been independently replayed here.

[Local arithmetic and count checks](test_transfer.py).
