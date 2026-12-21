# A depth bound after three probes

Unreviewed partial result. This extends [REUSE](REUSE.md) to a third probe and a stopping line in the actual tree. It applies to the projected pair comparison. It does not establish a new minimax ratio.

## 1. What can be charged at a cut

Start with a family defined by positive OR clauses and an exact count. Let $P$ be any law on it, $Q$ the product of Bernoulli bits of parameter $p=(3-\sqrt5)/4$ conditioned on the clauses before imposing the count, and $D=D(P\Vert Q)$ in bits. Put $q=1-p$. Let $L$ be the worst-case depth of a correct tree. Stop at a prefix-free cut covering all paths. Write $Y$ for the transcript up to the cut and $\ell$ for its length.

At each cut node optionally read a list of auxiliary OR answers $M$ determined by the assignment, with the list of queries specified by $Y$. These are mathematical restrictions only. Delete zeros forced by negative answers. Suppose the surviving clauses, including the transcript and extra answers, after deleting requirements redundant **before imposing the exact count**, exhibit $I$ isolated positive triples and $R$ isolated positive pairs. Let $B$ count the pairs with both members defective. Under the corresponding conditional reference each component must have the independent Bernoulli($p$) law conditioned on a hit, independent also of the exterior. Independence alone is insufficient. For example at $d=n=2$ with singleton clauses on both bits and a pair clause, dropping the singletons only on the exact layer would falsely credit a double at zero depth and zero divergence. Then

$$
L\ge H(P)-D+\mathbb E\ell-H(Y)+\mathbb E[B+0.038 I]-H(M\mid Y).
\tag{1}
$$

**Proof.** At a fixed $(Y,M)$ contract each isolated pair, fixing one defective and retaining a bit for a double. The [isolated pair lemma](DRAFT.md) gives $R$ tests if any good remains. The projected assignment loses at most $R-\mathbb E[B\mid Y,M]$ bits of entropy by counting orientations. Divergence cannot increase under projection. Uncontracted marks retain their independent hit-conditioned reference laws.

For the projected family the [square-root induction](WEIGHTS.md) gives residual depth at least $H(P')-D(P'\Vert Q')+0.038I$ for projected laws. Indeed $2\log_2\sum\sqrt{Q'}\ge H(P')-D(P'\Vert Q')$ by Jensen on the support of $P'$. For this parameter the one- and two-position miss bounds are .595 and .266 and the squared pair multiplier is at most .948. For $k=1,\ldots,7$ marks use $b=.948^k$, $z=\min(.595^k,b/(1+b))$ for all single contacts. Otherwise take $b=1,z=.266(.595)^{k-1}$. In each case

$$\sqrt{(1-z)/2}+\sqrt{zb/2}\le 2^{-.019k}.$$

For more than seven use $1/\sqrt2+\sqrt{.595^7}\le2^{-.019\cdot7}$. These are rationally bounded in [test_cut.py](test_cut.py). The singleton base holds since each marked atom has probability below $1/2$. The induction allows arbitrary exterior reference laws. If no good remains, the assignment is unique and the conditional divergence alone covers $B+.038I$ because every pair must be double and each marked atom has probability below $1/2$.

The original continuation still solves each restricted family. Average its lower bound, add the prefix length, and use the entropy and divergence chain rules for the deterministic observations $(Y,M)$. Dropping their nonnegative marginal divergence gives (1). In particular one cannot simply reveal the masks for free.

## 2. Applying the cut to a specific three-probe pattern

Use [REUSE](REUSE.md)'s first-touch blocks, now with $u_3\lor C$ immediately after the second miss. All three masks are exterior ORs specified at entry. Count nonoverlapping complete blocks before the cut, selected by entry history. Assume the three conditional miss probabilities on their respective branches are uniformly $x+o(1),1/2+o(1),1/2+o(1)$ with $x=(2-p)/(4-p)$. Let $T$ be the expected count, tending to infinity with $D=o(T)$.

Use the following components unless a surviving member is tested again between the block and the cut. Let $R_{\rm lost}$ count such discarded components.

| Event | Component |
|---|---|
| First miss | Pair on $u_2,u_3$ |
| $E=A=1$ | Original triple |
| First hit, second miss, $E=C=1$ | Pair on $u_1,u_3$ |

Here mask notation denotes the OR result. In the last row $A=0$ and $u_2=0$. Choose the list using $Y$ alone, without inspecting latent component status. Include in $M$ the mask answers needed to certify the last two rows, for instance $E,A$ on double hits and $E,C$ on hit-miss-hit paths. Omit queries for components already disqualified by retouch. Keep the indicated mask answers in $M$ even when determined by $Y$ on the exact family. They then contribute zero conditional entropy under $P$. Under $Q$ always condition on their actual outcomes, even if not implied there. More precisely, the original $Q$ in $D$ remains fixed. The conditional reference in a cell is $Q(\cdot\mid Y,M)$, and
$D=D(P_{Y,M}\Vert Q_{Y,M})+\mathbb E_P D(P(\cdot\mid Y,M)\Vert Q(\cdot\mid Y,M)).$
The marginal term pays for any change of reference caused by an exact-layer implication. Only clauses redundant on the resulting reference support can now be removed.

These auxiliary queries cannot couple retained components. Their pools are exterior to their own triple and were actually included in the real queries on the indicated paths. A later pool touching an earlier surviving member would disqualify it. An earlier pool touching a later triple would preclude first touch. The positive answers rendered automatic by positive masks can now be dropped. The remaining designated components are isolated.

**Claim.** For this pattern,

$$
L\ge H(P)+0.0565303\,T-H(M\mid Y)-\mathbb E R_{\rm lost}-o(T).
\tag{2}
$$

In particular, a common cut after disclosure and before retouch has no such penalties if the indicated mask values are determined there. With no synchronization (2) can be vacuous.

## 3. Third-probe calculation

Write $\nu$ for the single-position miss probability called $n$ in REUSE, so $\nu=(q+q^2)/(1+q+q^2)$ and $h=q(1-\nu)$. Put

$$m=\frac{q^2}{1+q+q^2},\qquad v=\frac p{2-p},\qquad b=(1-x)/2.$$

For now work under a reference history with untouched triple. Write $U,V,G$ for the indicators of first miss, hit-miss, hit-miss-miss. Write $e,j,l,z,r$ for the probabilities of $E$, $EA$, $E\bar A$, $E\bar A C$, $\bar E\bar A C$ respectively. Thus $l=e-j$. From direct conditioning,

$$
e=1-\mathbb E U/\nu,\qquad
q\mathbb E V-\mathbb E G=(q\nu-m)l+mz+qhr.
$$

If a live representative of $E$ lies outside $A$, then $r\le qz/p$. Indeed fix $A=0$ and $C=1$ when this has positive probability. The representative is not deleted by the miss, and the hit adds an increasing constraint. Its conditional chance of being one remains at least $p$. The two-mask calculation also gives

$$j\ge \frac{p[\nu e+h(1-e)-\mathbb E V]}{h+(\nu-h)p}.$$

Thus $z$ is at least $[q\mathbb E V-\mathbb E G-(q\nu-m)(e-j)]/(m+q^2h/p)$. The sign $q\nu-m>0$ permits replacing $j$ by its lower bound. The probabilities of a double in the first and third rows of the table are $v\mathbb E U$ and $v\nu z$. The triple event has probability $j$. If instead the surviving $E$ pool is contained in $A$, then $j=e$ exactly, and the first row and triple alone suffice.

**Transfer to the true law.** In each of the two pool classes the resulting comparison is linear in expectations of bounded observations. Apply the sparse inspection proof of REUSE to each class separately, defined at real block entry after removing known zeros. For clarity the changes are as follows.

- Drop any block with a mask of size at least four after deletion of known zeros, or empty $E$. This costs $O(D)$ in expectation by the real-answer divergence bound. The third probe is reached with probability at least $.46^2$ and its preceding miss deletes only $u_2$ and the live items in $A$. For this size check count only $C\setminus A$ at the third probe, replacing $C$ by that pool throughout on second misses.
- Inspect all three mask answers and the triple bits on a successful coin. The effective pools have at most nine positions in total. Record those positions and the three triple bits. Skip conflicts with the current triple or, in the noncontained case, a chosen live member of $E\setminus A$. Earlier inspections fix bits and impose increasing constraints, so the required reference comparisons hold before the new inspection.
- At most twelve positions per inspection give at most $12(1+1/.46)$ expected conflicts per inspection by the same first-miss deletion argument. With coin probability $\epsilon$, bounded linear comparisons thus lose $O(D+\epsilon T+\sqrt{DT/\epsilon})=o(T)$ in expectation by choosing $\epsilon$ as in REUSE. When $D=0$ take the limit. No auxiliary inspection here is a query in the actual tree.

Consequently use the following constants in the summed linear bounds, with total error $o(T)$, even if one pool class is rare.

$$
e_0=1-x/\nu,\quad j_0=\frac{p[\nu e_0+h(1-e_0)-b]}{h+(\nu-h)p},\quad
z_0=\frac{(q-1/2)b-(q\nu-m)(e_0-j_0)}{m+q^2h/p}.
$$

Here $j_0>0.060018$ and $\nu z_0>0.0217454$. In the noncontained class the expected contribution per block before losses is bounded below in aggregate by $vx+.038j_0+v\nu z_0$. In the contained class it is at least $vx+.038e_0$. Subtract at most one per discarded component. Finally $\mathbb E\ell-H(Y)$ sums the conditional binary entropy deficits of actual tests, giving at least $(1-H_2(x))T-o(T)$ from first probes alone. Adding this to the smaller of the two contributions proves (2).

## Limits

At this parameter the projected-spare comparison in [Wu and Peng](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/8a584249f9492c7b6376982314318b81758edd27/main.tex) has local value about 0.051821. The variable-spare benchmark is about 0.070581 and the required golden-point reward about 0.087759. Equation (2) uses a restricted protocol, ordinary projected pairs and a single cut. It does not improve the variable-spare result or their global theorem. A protocol can interleave probes, return to a component before the cut, or delay disclosure. A general proof would have to control these effects or bypass the cut.
