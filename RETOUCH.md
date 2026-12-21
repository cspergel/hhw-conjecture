# Delaying disclosure and counting the first return

Unreviewed local results. [CUT](CUT.md) correctly debits information that is unavailable at the cut. It does not establish a useful cut for every tree. Section 1 constructs a protocol where that debit or the retesting loss remains linear. Sections 2–4 give a different bound that uses the retest itself for shared singleton masks.

Write $p=(3-\sqrt5)/4$, $q=1-p$, $\nu=(q+q^2)/(1+q+q^2)$, $x=(2-p)/(4-p)$, $b=(1-x)/2$, and $e_0=1-x/\nu$. Use binary entropy $H_2$ and $f(y)=1-H_2(y)$. A double hit means two positive answers, not necessarily two defective items.

**Correction on pooled tests.** One large pooled test can make the first-return rule of §2 lose a linear number of payments. [POOLS.md](POOLS.md) details the obstruction and replaces raw contacts by evaluations in a refinement of the analysis. The original conditional bound below retains its loss term.

## 1. A delayed protocol with no inexpensive cut for CUT's table

Take $B$ disjoint copies of the shared-item example in [DISCLOSURE §5](DISCLOSURE.md). In each copy the first two tests are $u_1\lor i$ and, on a hit, $u_2\lor i$. The triple is initially isolated and the exterior bit $i$ has reference probability tending to $e_0$. Add an independent exterior bit $c$ with probability tending to $1-1/(2q)$, using the same threshold construction on another $B$ auxiliary bits. Both desired marginals lie between $p$ and one. The threshold construction for marginal $a$ imposes the increasing event that the bit is one or the auxiliary count reaches a threshold, with binomial tail tending to $p(1-a)/(qa)$.

On hit-miss perform $u_3\lor c$. On this branch $i=0,u_1=1,u_2=0$, so the reference third miss probability tends to $1/2$. The first two reference miss probabilities tend to $x,1/2$. Finish the blocks in order without further queries. In a second phase test $u_1$ individually in every double-hit block. Only then complete identification by individual testing. Additional independent free items may be included, for example $12B$.

Condition the product of these clause-conditioned laws $Q$ on a mode of the total count to obtain $P$. With $O(B^2)$ items we have $D(P\Vert Q)=O(\log B)$. The actual conditional probabilities need not be exactly the reference ones. As in DISCLOSURE §5, by the divergence chain rule all but $o(B)$ blocks in expectation have the required near-balanced splits. Use entry-history selection with a vanishing tolerance at least $B^{-1/4}$ and twice the maximum reference approximation error. All three target branches have reach probabilities bounded away from zero. The construction allows general increasing clauses and is not claimed optimal or of bounded degree.

Take any cut counting complete blocks selected at entry with expected count $T$ and $D=o(T)$. It may depend on the transcript. Among selected double hits let $K$ count copies still awaiting the individual retest and $J$ those already retested at the cut. Then $\mathbb E(K+J)=bT+o(T)$. Under $Q$ each waiting bit has posterior
$$
r_B=\Pr_Q(i=1\mid\text{double hit})\longrightarrow r=e_0/b=0.763932\ldots.
$$
The posterior factors across waiting copies conditional on each cut transcript, because it fixes a path of tests confined to separate copies and no further test has touched any waiting copy. A stopping decision based on that same path adds no constraint.

For CUT's prescribed disclosure list $M$, the waiting bits are included, so
$$
H(M\mid Y)\ge H_2(r)\mathbb E K-o(T).
$$
Indeed the cross entropy with the conditional product law is $H_2(r_B)\mathbb E K+o(T)$. The sum of expected absolute marginal errors is $O(\sqrt{TD})$ by Pinsker, Cauchy–Schwarz and the chain rule against the product. The conditional divergence subtracted from cross entropy is at most $D$.

Just before each first retest the corresponding bit still has reference marginal $r_B$. Record that bit privately at this time. Earlier records from disjoint copies do not change the reference marginal. The enlarged transcript has divergence at most $D$, giving $\mathbb E R_{\rm lost}\ge r\mathbb E J-o(T)$ since a retested copy with $i=1$ loses its row-two triple. Consequently
$$
H(M\mid Y)+\mathbb E R_{\rm lost}\ge b\min(H_2(r),r)T-o(T)=e_0T-o(T).
$$

This exceeds the entire $.0565303T$ credit in CUT (2). That formula returns less than the ordinary entropy bound for this protocol. The example is a limitation of that choice of credits and disclosures. One could decline to claim a row rather than disclose its mask. No contradiction to CUT (1) follows.

## 2. A replacement payment without mask answers

Now allow arbitrary overlap among exterior pools, with the first two probes of each selected block using the same single live mask item as above. Use the fixed-tree hypotheses of DISCLOSURE §1 with $T\to\infty$, $D=o(T)$. No third probe is required. All selection uses real histories. Work up to a common cut.

- On a first miss keep the pair $u_2,u_3$.
- After a double hit wait for the first subsequent query touching that triple. Assign it to this query if it contains $u_1$ or $u_2$. Do not assign it to a query reserved as either initial probe of another counted block. Assign at most seven returning triples per query, choosing by public history before its answer. Let $W$ count unassigned double hits, including those still waiting at the cut.
- If a return query takes **exactly one member from each assigned triple** and misses, keep a pair from each. Indeed the touched bit was zero, so the two earlier hits imply $i=1$. The other two members form an isolated positive pair. If any assigned triple contributes two or more members, claim no pairs from that query.
- Discard a kept pair if either survivor is tested again before the cut. Let $R_{\rm loss}$ count discarded pairs and $R$ the retained count. Let $F_*$ be the number of additional free items at the cut, before imposing the exact count.

No mask is disclosed. The deductions above follow from the actual transcript even off the exact layer. The first two positives on a returning triple become redundant when $i=1$ is forced, and the negative return deletes the touched member. No earlier query except the two initial ones used that triple. Thus the retained pairs satisfy the required isolation.

**Claim.** With $\gamma=G(1,12)$ and $v=p/(2-p)$ from [RESERVOIR](RESERVOIR.md),
$$
L\ge H(P)+.0878795\,T-.128\,\mathbb E W
-\gamma\,\mathbb E R_{\rm loss}
-\frac{\gamma-v}{12}\mathbb E(12R-F_*)_+-o(T).
$$
The no-loss coefficient is just above $.0877594\ldots$. A very small loss can erase this margin.

## 3. Charging a return query once

Set $t=(\nu-x)/b$, $s=f'(t)+\gamma$, $a=f(t)+\gamma t-st$. Numerically $t=.453835\ldots$, $s<-.125$, $0<a<.128$. Consider a query with $k$ assigned returning triples. For each triple choose the first available of $u_1,u_2$ in the query, and let $Z_j$ indicate that this chosen bit is zero. The target payment is
$$ka+s\sum_{j=1}^k\mathbb E_P[Z_j\mid\text{public past}].$$

For the reference comparison condition on the public past and optionally on individual triple bits recorded at **earlier** return queries, never on the current ones. Conditional on the exterior of the $k$ triples, each has its original hit-conditioned law if its mask is one. If its mask is zero both earlier probed members are forced to one. These conditional laws factor since there were no intervening contacts. A pending triple cannot contain another assigned triple's mask item, as that would contradict first touch or first return.

For single-member contacts, write $y$ for the public actual miss probability. Under the reference with the enlarged past the analogous miss probability is at most $\nu^{k-1}$ times the conditional mean of each $Z_j$, even with arbitrary additional pool members. This follows by conditioning on the exterior and requiring the other $k-1$ queried bits to be zero. Transfer this linear inequality to the actual laws by recording the $Z_j$ with the query outcome. The sum of expected absolute transfer errors over the queries is $O(\sqrt{TD})$, since $k\le7$, these records are deterministic observations of the initial assignment, and there are at most $T$ such queries in expectation. Average out the earlier private records **only in the linear relation** $\mathbb E Z_j\ge r/\nu^{k-1}$ after transfer, using the tower property. Then evaluate $f$ at the public conditional miss probability. Convexity gives $\mathbb E[f(y_{\rm enlarged})\mid\text{public past}]\ge f(y_{\rm public})$, so a lower bound for the enlarged deficit would not suffice. Thus, up to summable errors, the desired payment follows from
$$
f(y)+k\gamma y\ge ka+ksy/\nu^{k-1}.
$$
For $k=1$ this is the tangent inequality at $t$. For $2\le k\le7$ the minimum of the left side minus $ksy/\nu^{k-1}$ is
$$1-\log_2(1+2^{-k(\gamma-s/\nu^{k-1})})>ka.$$

If some assigned triple contributes at least two members, the public reference miss chance is at most $.266(.595)^{k-1}$ by the same conditioning. Here $f(.266(.595)^{k-1})>ka$ for $1\le k\le7$. The public chain rule transfers the deficit with $o(T)$ total error by uniform continuity and Pinsker. No pair credit is needed for this case. These comparisons charge one deficit per query regardless of pooling.

## 4. Summing the linear terms

Under $Q$ at block entry the chance $u_1=0$ is $\nu$. Privately recording this bit at entry in a separate analysis gives expected total $(\nu+o(1))T$ under $P$, since previously recorded triple bits belong to other blocks and the current triple is untouched. Use the same chain rule and Pinsker estimate as above. When $u_1=0$ either the first test misses or the shared mask is one and both tests hit. Hence the expected number of double hits with $u_1=0$ is $(\nu-x)T+o(T)$.

At each assigned return, the conditional reference marginals of $u_1,u_2$ coincide even given earlier return records. Both were tested against the same bit and neither was retested. In the return analysis record both bits together with the query outcome. The summed expected difference between $Z_j$ and the indicator of $u_1=0$ is $o(T)$ by bounded group size and the enlarged chain rule. Therefore $\mathbb E\sum Z_j\le(\nu-x)T+o(T)$. The inequality direction matters since $s<0$.

There are $bT-\mathbb E W+o(T)$ assigned returns in expectation. Applying the reservoir estimate with $F=\min(12R,F_*)$ and the chord bound, all its sublinear errors are $o(T)$ because $\mathbb E R\le T$. Add the first-probe deficits and first-miss pairs to §3. The coefficient before losses is
$$
f(x)+\gamma x+ab+s(\nu-x)=f(x)+bf(t)+\gamma\nu=.0878795987\ldots.
$$
The losses are exactly those bounded in §2. In the delayed example, place the cut after all the singleton retests and before final identification. With the extra $12B$ free bits there are no losses. This repairs that example by using different payments. It gives no general guarantee of free bits, a useful cut or this pattern in optimal trees.

[Finite checks](test_retouch.py) cover the scalar bounds and probe cases. The transfer and asymptotic argument remain hand proofs.
