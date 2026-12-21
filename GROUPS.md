# Paying for repeated small groups of returns

Unreviewed result for distinct singleton masks. This replaces the product-weight calculation of [TERMINAL](TERMINAL.md) for specified query types. It uses the fact that when one query covers several triples, a miss requires a zero in **each** triple. The rates below allow all first returns to be grouped in threes and all subsequent returns in pairs, without a frequency penalty for these groups.

## 1. Statement

Use the rolling process of [DISTINCT §5](DISTINCT.md), with the exact-layer law $P$, the reference $Q$ before imposing the count, divergence $D=o(T)$ in bits and expected block count $T\to\infty$. First misses are followed by immediate pair contraction. Count blocks selected by the real history on distinct untouched positive triples. The queries are $u_1\lor E$ and, on a hit, $u_2\lor A$. Require $E,A$ to be **different live original items**, never projected spares. Their identities are determined at entry. The actual first miss probability and second miss probability given the first hit are uniformly $x+o(1),1/2+o(1)$, respectively. Define

$$
p=(3-\sqrt5)/4,\quad q=1-p,\quad x=(2-p)/(4-p),\quad b=(1-x)/2,
$$
$$
\nu=\frac{q+q^2}{1+q+q^2},\quad m=\frac{q^2}{1+q+q^2},\quad h=q(1-\nu),
\quad c=\frac{p}{h+p(\nu-h)},\quad v=\frac p{2-p}.
$$

Register each double hit. State 0 waits for a first return. State 1 waits after a first return missed one of the two probed members. On each query apply the following rules, taking all touched open registrations together.

- **First group.** A nonopening query touches $k=1,2,3$ state-0 registrations, no others, and tests just one of $u_1,u_2$ per registration without $u_3$. Finish all on a hit. On a miss move all to state 1 with the same type $k$.
- **Second group.** A nonopening query touches one or two state-1 registrations only, using the other probed member of each. Finish them. Including the third member as well would make the query redundant.
- **Exceptions.** At any other contact retire the touched registrations. Let $N_0$ count such retirements from state 0, and $N_k'$ those from state 1 of type $k$. These include older registrations touched by a selected opening. Other exterior padding is arbitrary.

All choices precede the answer. Use $f(y)=1-H_2(y)$ and
$$B(t)=\min_{0\le y\le1}\{f(y)+ty\}=1-\log_2(1+2^{-t}).$$
Set $a=.22146$, $\lambda=1.215$, $(\lambda_1,\lambda_2,\lambda_3)=(1.215,1.5,1.84)$ and $b_k=B(\lambda_k)$.

**Claim.** With $L$ the original minimax height,
$$
L\ge H(P)+.0880436\,T-a\,\mathbb E N_0-\sum_{k=1}^3 b_k\,\mathbb E N_k'-o(T).
$$

In particular the coefficient before losses exceeds $-\log_2(2(1-q^3))=.0877594\ldots$. There is no uniform bound here on the exception counts or a guarantee that enough specified openings occur.

## 2. A payment attached to each open registration

Let $Z$ indicate both $u_1,u_2$ zero in a double hit. Assign value $a-\lambda Z$ to state 0 and $b_k-\lambda_k Z$ to state 1 of type $k$. These are analytical values, not information available to the testing strategy. At a group we compare the single query deficit with the expected **decrease** in the sum of values.

The joint-zero estimate of DISTINCT §2–3 gives
$$\mathbb E\sum Z\le m(1-x/\nu-cb)T+o(T),$$
where $Z=0$ off a double hit. Thus the entry values, together with first-miss contractions and first-query deficits, supply at least
$$[f(x)+vx+ab-\lambda m(1-x/\nu-cb)]T-o(T).$$
The bracket exceeds .0880436. An exception loses at most the positive constant part of its value. At the terminal singleton the expected number still waiting is at most $D/(-\log_2 q)$ by [TERMINAL §2](TERMINAL.md). It remains to prove that each allowed group pays the decrease in expectation up to errors summing to $o(T)$.

## 3. First groups

For now work under the conditional reference. Fix all positions exterior to the $k$ triples. The triples factor, and each queried member has zero probability at most $q$. Indeed with the two opening answers fixed, its bit is forced positive, free, or part of a positive triple. For each registration $i$, writing $M$ for the current miss,
$$\Pr(Z_i=1,M)\le q^{k-1}\Pr(Z_i=1).$$
This uses no independence between masks. The other $k-1$ queried members must all be zero even with extra padding. Since $\lambda_k q^{k-1}\le\lambda$, at conditional miss rate $y$ the expected decrease in values is at most
$$ka-kb_k y-\lambda\sum_i\Pr(Z_i=1)+\lambda_k\sum_i\Pr(Z_i=1,M)\le ka-kb_k y.$$
Now $B(kb_k)>ka$ for all three sizes. Thus $f(y)$ suffices. The same estimate transfers to the actual law by transferring the linear event inequalities before using the scalar bound.

## 4. Second groups

Each remaining pair consists of the other probed member and $u_3$. Its only extra requirement is that the probed member or its remaining mask bit be one. The mask of the earlier missed member is forced positive. Given the exterior, the chance of $Z_i=1$ is $w=q/(2-p)$ if the remaining mask is positive and zero otherwise. A single second contact therefore has $y\le\Pr(Z_i=1)$ and is paid by $B(\lambda_k)=b_k$.

For two returning pairs let their prices be $l,l'$ from the three-element list above. Put $z=\Pr(\text{both remaining masks are one})$. Then $y\le w^2z$, since the pairs factor given the exterior. We need
$$ f(y)+l\Pr(Z_1=1)+l'\Pr(Z_2=1)\ge B(l)+B(l').$$

A remaining mask at a second contact cannot be a known zero. Otherwise its tested member is already forced one and this query could not be an optimal first test of a nonsingleton family. The relevant masks are original bits. When both pairs are integrated out, the weight for each mask being one versus zero gains a factor $(1-q^2)/p=2-p$. All remaining exterior requirements are increasing after zeros are fixed.

**One shared remaining mask.** Its posterior satisfies
$$z\ge z_*=\frac{p(2-p)^2}{q+p(2-p)^2}.$$
This follows by flipping that bit in each exterior configuration where it is zero. Here each $Z_i$ has probability $wz$. The function $f(w^2z)+(l+l')wz$ is increasing from $z_*$ to 1, by its derivative at $z_*$ and convexity. At $z_*$ its excess over $B(l)+B(l')$ is greater than .00109 for all price pairs. For transfer, use the affine inequality with $f(y)$ replaced by its tangent at $w^2z_*$. The slope is negative, and the same two comparisons prove this stronger inequality.

**Different remaining masks.** Write $P_{ij}$ for their joint reference masses. Flipping either bit alone gives $P_{10},P_{01}\ge rP_{00}$ where $r=p(2-p)/q$. Thus $P_{10}+P_{01}\ge d(1-z)$ for $d=2r/(1+2r)$. With $C=w d\min(l,l')$,
$$
l\Pr(Z_1=1)+l'\Pr(Z_2=1)
\ge C+[w(l+l')-C]z
\ge C+[w(l+l')-C]y/w^2 .
$$
The scalar lower bound is $C+B((w(l+l')-C)/w^2)$. It exceeds $B(l)+B(l')$ by more than .072 in all nine ordered cases. Transfer the displayed linear inequality and then minimize at the public miss probability.

## 5. Why the conditional comparisons transfer

This step matters because recording a future zero early could invalidate the posterior calculation. Fix the original process. Its actions never depend on the following private observations. Use independent coins, each succeeding with probability $\epsilon$, at the allowed groups. On success record the current triples' individual bits, including any already deleted zero, unless a current triple or either of its opening masks has a position recorded earlier. Record the actual group answer in the same observation. In particular a previous inspection of a first group prevents inspecting a conflicting second group.

Under the enlarged reference past at an inspection the current live triple bits and masks have not been recorded. Other records fix original coordinates or restrict earlier independent spares after projection. The current masks cannot have been projected since they were used in actual openings and only fresh triples are subsequently contracted. A position from a still-open triple cannot be a live mask of another open registration. Earlier use precludes first touch and later use in another opening retires the touched registration or involves an already deleted zero. Residual clauses are increasing. Hence the conditional comparisons in §§3–4 still apply. In the shared case this includes the affine tangent comparison, not an average of enlarged entropy deficits.

Here are the conflict counts in detail.

1. There are at most two group appearances per registration. At most $O(\epsilon T)$ registrations have an earlier inspection of their own bits, in expectation.
2. A recorded position used as a later opening mask is deleted with probability bounded away from zero at that opening. The first mask has first-miss probability approaching $x$ and the second has unconditional hit-miss probability approaching $b$. This calculation conditions only on real histories and coins, never on the private values. Each recorded position can be deleted once. At most nine positions are recorded per inspection. Thus the expected number of later entries using earlier records as masks is $O(\epsilon T)$.
3. A mask cannot first be recorded by another group between its opening and its later inspection. A group involving that mask as a live triple member would have been retired upon contact in the opening. A position already deleted as zero cannot be a live mask at entry. No new registered triple can use an earlier tested position by first touch.

Count a group as conflicted if any of its registrations conflicts. Bounded appearances and independent current coins now give $O(\epsilon^2 T)$ skipped successes. Conditional divergence of all inspected outcomes sums in expectation to at most $D$, by the augmented chain rule. Pinsker and Cauchy–Schwarz transfer bounded affine comparisons with error $O(\sqrt{\epsilon TD})$. Restore skipped comparisons at bounded cost and divide by $\epsilon$. Choosing $\epsilon\to0$ with $D/(\epsilon T)\to0$ yields $o(T)$. Only now use scalar bounds on the real conditional probabilities. This proves the claimed aggregate payment. No conditional independence under the exact count was assumed.

## 6. A local counterexample to extending this payment

Suppose three state-1 pairs of type 3 have **different** original remaining masks, with no other constraints on those masks. The posterior probability of each mask being one is $p(2-p)/(q+p(2-p))$. Independently for each pair the tested member is zero with probability
$$u=w p(2-p)/(q+p(2-p))=.1338305\ldots.$$
Query the three tested members together. Then
$$f(u^3)+3\lambda_3u-3B(\lambda_3)=-.2194365\ldots.$$
Thus this particular payment is insufficient. In contrast if the three remaining masks coincide and have no further constraint, the posterior is $z=p(2-p)^3/(q+p(2-p)^3)$, and $f(w^3z)+3\lambda_3 wz-3B(\lambda_3)>.2097$.

These are local reference configurations. They do not demonstrate that a given optimal tree realizes either case at positive density under all the opening hypotheses. The distinction suggests examining the **combined** cost of the first and second returns, since the second group exists only when earlier queries miss. [test_groups.py](test_groups.py) checks the scalar comparisons and independently enumerates residual cells.
