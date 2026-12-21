# An entropy bound for large pools with arbitrary dependence

Unreviewed extension of [BATCH](BATCH.md). The new observation is that if **every** six-subset is far from a product, five observations must explain a substantial amount of information about the rest of the pool. The cost can be summed over adaptive histories because each live triple brings only two bits of marginal entropy.

## 1. Statement

Keep the rolling process, opening hypotheses, live masks, prices and refined paths of BATCH. Fix an integer $K\ge6$ independent of the asymptotic parameter. At entry to a nonopening pure first-return query with at least $2K$ registrations, each testing one of the two originally probed members and no third member, apply the rule below. The entire query, including its residual, can be removed from the ordinary exception accounting at an **aggregate** cost at most
$$
T\left[\frac{1.96\cdot10^{10}}{K-5}
+aK(.73)^{\lfloor K/6\rfloor}\right]+o_K(T). \tag{1}
$$
Here $T$ is the expected number of selected openings and $a=.22146$. The query must meet the live conditions at entry. The group size is measured on the refined history, before private observations for this query. No conditional independence assumption is made.

Thus subtract (1) from BATCH's lower bound and charge other exceptions as there. In particular, for the remaining query types, use the statuses and live masks **after** refinement. We do not assert that those other losses stay small. The estimate handles a whole class of arbitrarily wide contacts. It gives no useful numerical cutoff for modest widths. At $K=10^{14}$ the displayed coefficient is below $.000197$, within the difference between $.0880436$ and $.0877595$ before any other losses. This comparison is per qualifying opening.

## 2. An elementary pinning lemma

Work at a fixed refined history under the actual law, excluding the independent sparse inspection coins. For $n\ge6$ let $V_i$ be finite variables. Suppose each six-subset has joint law at total variation distance greater than $\delta$ from the product of its own marginals. Put $\rho=2\delta^2/\ln 2$. There exists a set $S$ of five indices satisfying
$$
\sum_{j\notin S} I(V_j;V_S)\ \ge\ (n-5)\rho/5. \tag{2}
$$

Indeed each six-subset has total correlation at least $\rho$ bits by Pinsker. Order six distinct indices uniformly at random. By the chain rule total correlation is the sum of the five mutual informations of positions two through six with their predecessors. In expectation each summand is bounded by the expected last summand. To see this, sample the distinguished index first and then a uniform ordered list of five others. Adding more of that list to the conditioning set only increases the mutual information with the distinguished variable. The last expectation is the mean left side of (2) over uniform five-sets divided by $n-5$. This proves (2) and works even if every pair is independent.

## 3. The rule

At the current residual of size $n\ge K$ write $X_i$ for the queried member being zero, $Z_i$ for both probed members being zero and $V_i=(X_i,Z_i)$. Use $s_i=\Pr(X_i)$ and $z_i=\Pr(Z_i)$. Recompute these on every step. Choose ties deterministically.

1. If some $s_i>.73$ or $z_i<.1338s_i$, privately reveal just $X_i$, retire this registration and charge at most $1+a$. Section 5 bounds the expected number of such steps by $o(T)$.
2. Otherwise, if any six-subset is within $\delta=.00004$ of the product of its marginals, use BATCH §3 on that set. Inspect the four smallest marginals if their geometric mean is at most $.6$, otherwise all six. Projection cannot increase total variation. The product surplus is above $.0015$ and the continuity loss is at most $H_2(\delta)+18\delta<.0015$. For the linear part each $\lambda Z_i-2.24 Z_i{\bf1}_M$ has range at most $2.24$ and the coefficient of the miss probability has magnitude below $3.34$. Give the survivors of a miss the high label.
3. Otherwise choose five as in (2), disclose their $V_i$ privately and retire those five. The total cost is at most $5\log_2 3+5a$ since each $V_i$ has just three possible values. Section 4 pays for this step.

On any revealed hit the real answer is known and all unexamined registrations remain untouched. On a miss remove the examined positions from the query and repeat. For steps 1 and 3 we conservatively charged the disclosure entropy and retirement even on a hit, discarding the available real unit in that case. On reaching $n<K$ retire the remaining registrations for at most $aK$ and use the real unit to pay for the residual answer including padding. For step 2 the private-hit unit was already included in BATCH's accounting.

The private observations introduce no new constraints between untouched triples. In step 3 a tested one fixes that bit and leaves the other member unspecified. A tested zero together with $Z_i$ fixes both bits. On a hit the real clause is redundant even before the count. On a miss the examined tested bits are all zero. Later real probes may use a privately fixed zero as a mask, so the live-mask condition must be checked on the refined paths. Real choices and contractions are still made by the original process.

## 4. The entropy budget and residual

Under the actual law keep a potential equal to the sum over active state-0 registrations of the conditional entropies of their **two ordered probed bits**. This fixed choice permits either member to be queried later. New registrations add at most two bits each. Removal drops a nonnegative term. Conditional on the current history, observing more information decreases each continuing term in expectation. Even if survival depends on the outcome, dropping the terms that disappear only helps. The rolling contractions are on other fresh triples and preserve the tracked coordinates.

At a step 3 disclosure, the expected decrease on the other pool members alone is at least (2), by data processing from the two ordered bits to $V_j$. This is a decrease in the sum of marginal entropies. It is used to **count** disclosures only, never as a second payment in the main entropy bound. Telescoping from zero gives
$$
\mathbb E N_{\rm pin}\le\frac{10T}{(K-5)\rho}.
$$
Multiplication by the step 3 cost gives the first term in (1), rounded up.

There are at most $T$ such query entries in expectation because the first step consumes at least one distinct state-0 registration. Entries encountering any step 1 contribute $o_K(T)$ in residual charges. Otherwise each private miss has conditional probability at most $.73$ because it requires one specified tested member to be zero. This bound applies at each history **before** the next outcome, without conditioning on future absence of step 1. Reaching fewer than $K$ from at least $2K$ requires at least $\lfloor K/6\rfloor$ consecutive misses. Multiplying the conditional bounds for misses with no step 1 so far gives the second term of (1).

## 5. Why marginal failures are rare

At a step 1 select a violated inequality by history alone. Under the reference of JOINT §3 let $I,O$ be the tested and opposite masks. A miss of the tested bit requires $I=1$. Given $I=1$, put $v=\Pr(O=1\mid I=1)\ge r$. Then
$$
s=\Pr(I=1)[q-(q-\nu)v],\qquad z=\Pr(I=1)mv.
$$
The live flip gives $\Pr(I=1)\ge r$, so $s\ge r\nu$. Consequently
$$
.73-s\ge .73-t>0,\qquad
z-.1338s\ge r\nu(mr/t-.1338)>0.
$$
The common strictly positive slack matters. The same bounds hold under any conflict-free enlargement by earlier sparse records. The reference inequalities are affine in the probabilities.

For clarity, toss a separate inspection coin of rate $\epsilon$ at the chosen violations, recording the original triple bits on success unless an earlier sparse record conflicts. Use the same joint scheme as BATCH §6 for other required comparisons. The pin disclosures themselves are part of the refined history, independent of these coins. Each recorded triple can be examined at most twice, so conditional on the process without coins only boundedly many earlier coins can conflict with a given step. Expected skipped successes are $O(\epsilon^2 T)$. By the divergence chain rule and Pinsker the summed inspection error is $O(\sqrt{\epsilon T D})$ for initial divergence $D=o(T)$. Restoring skipped comparisons and dividing by $\epsilon$ gives $o(T)$ by taking $\epsilon\to0$ with $D/(\epsilon T)\to0$. As in GROUPS §5, average the affine comparisons over the extra records before applying any nonlinear operation. Each selected violation costs at least the common slack in this comparison, proving $\mathbb E N_{\rm bad}=o(T)$.

## 6. What remains

The result controls the tail of the pool sizes in the order of limits $T\to\infty$ then $K\to\infty$. A positive density of failures at a fixed intermediate size can still defeat this strategy. Also unresolved are contacts outside the rule, how to force enough suitable openings, and finite losses at the endpoint. The [tests](test_pinning.py) include a parity example invisible to pairwise independence checks and a check of the averaging step for overlapping six-subsets.
