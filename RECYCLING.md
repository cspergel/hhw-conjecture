# Reusing hidden counts across disjoint groups

Unreviewed extension of [SOURCES](SOURCES.md). All claims about the rolling reduction depend on its earlier lemmas. No asymptotic proof is claimed.

## 1. Why look beyond correlations?

Under the old .628 mode, start with three independent fresh M blocks under the unconditioned comparison Q. Each has clauses xab, xy (juxtaposition means OR). Query one wing a from each of the first two. On a miss query the other wing b of the first block together with a wing of the third. On a hit query b together with the third pendant y. The second miss probabilities are about .491 and .471 respectively. Both are in the sparse window. The b position has no protection or independent-pool status in that rule.

Repeat on disjoint batches. The comparison produces independent batches with linearly many expected sparse misses. This illustrates legal local query shapes only. It does not demonstrate optimal queries, unrescued contacts or a counterexample. In particular, a later center may pay. A proof demanding strong correlations just from many disjoint attempts would need another hypothesis.

The alternative here is to **defer the division of the defective count**. A previously observed group can help even when the current query is disjoint from it.

## 2. Proposed refinement

Use the notation and priorities of SOURCES, with $g=.00403$, $a_0=.0081$. Count the following expected numbers of real tests consisting of just two singleton contacts on fresh groups, without any padding, after deleting known goods.

* $D$: two M wings from different blocks.
* $F$: one M wing and a different M pendant.
* $L_a,L_y$: one ordinary member and respectively one M wing or pendant.

Give the following private restriction first priority. If a query meets at least ten distinct pending groups from section 3, privately examine one queried live bit from each of ten such groups in deterministic order. Retire exactly those ten, and reoptimize on the restricted family. Let T count these steps in expectation. A hit settles the original test and a miss removes the selected positions. By the public flip bound the comparison miss probability is at most $.853^{10}$. The private payment $1-h_2(p)-p$ is decreasing up to this cap and exceeds .066 there. Use its tangent at the cap. This rule consumes no other candidate and adds only linearly many steps because each group retires once. A single very large query therefore cannot cheaply exhaust arbitrarily many pending groups.

Otherwise replace the modes only for the four tests above. In the new experiment the proposed necessary condition is $R\ge H/10$ or
$$
1.4R+g(B-4C)_+\ge .00029H+.012v+.045q+.040J
+.0013D+.0004F+.0024L_a+.048L_y+.066T.
$$

Both blocks of each L test are protected. At every still eligible unpaid attempt there are **no pending groups of section 3 anywhere**, and no unused F hit credits. All counts refer to this one policy. Its B need not be a subset of B from a different comparison.

## 3. Creating pending groups

Let $z=.235$. Index counts by excess ones over one per original M. The counts for M, a wing miss W, and a pendant miss are respectively
$$m=(1,5,4,1),\quad w=(1,3,1),\quad e=(1,2,1).$$
Write $*$ for convolution, $n=m*m$, and $d=w*w$ for D or $w*e$ for F, padded by zeros. Set $\beta=1.27$ for D and $.80$ for F. Preserve the total excess r of the two incoming slots. Among patterns of this total give each miss multiplier $\beta^r$ and each hit multiplier
$$t_r=(n_r-d_r\beta^r)/(n_r-d_r)$$
where hits exist. Divide by $n_r$ to obtain conditional probabilities. At zero excess only a miss is possible. Thus under Q the new mass is the product Gibbs mass times its multiplier. Write p for the miss probability and K for the relative entropy in bits of the modified law against that product. Conservation of the total makes the change of pattern entropy exactly $-K$. Including the test yields $1-h_2(p)-K$.

| Mode | p approximately | Net lower bound | On miss | On hit |
|---|---:|---:|---|---|
| D | .67864 | .009403 | two separate W | one joint hit group |
| F | .38900 | .010949 | one joint miss group | prepay one g |

For D the miss law factors into two independent W laws with odds $z\beta$, since the multiplier factors. For F keep the miss group together. The F hit can be completed immediately and leaves one public credit usable once on any future otherwise unpaid sparse attempt. The F payment exceeds $2g+(1-p)g+.0004$. D exceeds $2g+.0013$.

For a pending group retain its hidden total, with no labels yet assigned. When splitting the D miss, sample the hidden totals given their sum according to the indicated product. Record only the answer for analysis. On the first subsequent examination of any member, complete the whole pending group conditional on its stored total unless released as below. A skipped part of a private test is not an examination. Finish all outstanding groups at termination. None of these groups is an active return candidate or independent pool item.

## 4. Spending a pending group

At a single fresh M sparse attempt that would otherwise enter the unpaid list before later returns, decide from the public history **before** the answer, using the ordinary hypothetical law for eligibility. Prefer a pending group touched now, otherwise take any pending group in fixed order. If none exists use an F hit credit if available. The latter case keeps the usual M distribution. Claim no later return payment for a rescued block.

For a selected pending group and the fresh M, add their hidden counts and redraw uniformly among legal joint labels at that sum, preserving the previous group answer. Complete both, and take the real test. Retire any other examined pending groups normally. Treat released positions as unprotected old positions with no independent-pool or return benefit. This step needs no lower bound on the test deficit beyond zero. In particular the new miss probability need not equal the hypothetical one.

Let $h_i$ count group patterns and $l_i$ be their old multipliers at excess i. For one W take $w,\beta^i$, for the D hit take $n-d,t_i$, and for the F miss take $d,\beta^i$. Put $u_i=h_i l_i$. After redistribution the multiplier is
$$A_r=(u*m)_r/(h*m)_r$$
on feasible totals. The increase in entropy is the divergence from the old joint law to the new one, since they agree on totals and the new conditional law is uniform. Explicitly it is
$$
\frac{\sum_{i,j} z^{i+j}u_i m_j\log_2(l_i/A_{i+j})}
{(\sum_i z^iu_i)(\sum_j z^jm_j)}.
$$
Omit empty levels. The respective lower bounds are .007764, .004796 and .008607. Each exceeds g. Even the last group is spent only once.

## 5. Protecting the ordinary and M pair

Use the ordinary first-touch distribution O from MASKS and the M law P at odds z. Let $D_i$ be the input probability of total weight i, the convolution of their weight histograms. Write $N_i$ for the number of hit patterns and $L_i$ for the number of miss patterns counting a double in the surviving ordinary pair twice. With $u=.21$ for wing or $.29$ for pendant put $Z_i=(1-u)N_i+uL_i$. Preserve i. Give each hit mass $(1-u)D_i/Z_i$ and each miss mass $uD_i/Z_i$, doubled on doubles. These are unconditional Q masses.

Contract the ordinary surviving pair on a miss as in SOURCES. Its extra test less orientation loss pays at least the double indicator in expectation, subject to the same terminal exception. In the pattern entropy this cancels the minus one from the doubled mass. If p is the miss probability, subtracting $h_2(p)$ for the answer leaves the nonnegative binary divergence from p to u in addition to the following lower bound beyond the input entropies:
$$
1+\sum_i D_i\log_2(Z_i/D_i)-H(O)-H(P).
$$
This exceeds .125 for a wing and .171 for a pendant. The target $ .085788+g+a_0(7-\mu-\eta)$ is below .12256. The expected combined zero count is unchanged, even before deducting removed zeros. This pays for protecting both groups, including any projected spare, and leaves the stated surpluses.

## 6. Audit of adaptive use

**Public flips.** On each fixed retained branch the live flip ratio is at least $\rho=.147/.853$. For D and F check $z l_{i+1}/l_i$ on adjacent occupied levels and likewise for A after release. For the ordinary mix check successive ratios of $D_i/Z_i$. On a miss summing the two single orientations gives the same multiplicity as the doubled double, so this includes the projected spare. No local change of answer is needed because the creation queries have no padding. Later positive restrictions preserve upward flips. Private misses remove only selected positions. These checks permit the old-padding estimate even after a released group becomes linked to many other blocks.

**Hidden counts.** Work first under Q. In the analysis record, untouched slots and pending groups have independent comparison laws conditional on the recorded history. This follows inductively by drawing only the birth answer, splitting the D miss as above, and retiring every examined group before it can be involved in another observation. The sole exception to ordinary retirement is the publicly selected redistribution, which uses that same conditional independence. A group previously skipped by a private test contributed nothing to the retained observation. No move uses hidden values to select groups. The exact law imposes the original rounded input types and layers on the latent random experiment, never on the output labels separately. All redraws conserve the required global count. Replaying from final labels reproduces the observed answers, selections, completed labels and discarded orientations. It need not reproduce the original slot totals. They are excluded from the entropy record.

**Entropy transfer.** In the completed-label calculation credit a pending group with its Q entropy at birth and debit that same quantity on completion. Thus the answer entropy plus new pending entropies is the modified joint entropy at birth. Normal completion nets zero and a redistribution earns precisely the increase in section 4 beyond fresh M entropy. These bookkeeping entries cancel pathwise, including terminal completions. For the ordinary mix compare absolute joint surprise to the two incoming entropies, not to an assumption that the outgoing ordinary weight is unchanged.

More explicitly the entropy of the exact record is its expected Q surprise minus record divergence. Divergence is at most the original $O(\log(n+1))$ conditioning cost by data processing. Each new reveal has bounded surprise on its support. Replacing that surprise or a bounded local statistic by its Q conditional mean given the analysis past costs $O(\sqrt{n\log(n+1)})$ in aggregate by the divergence chain rule and Pinsker. Split simultaneous retirements into separate records. Separately apply the public-record transfer of MASKS for answer entropy tangents and eligibility rates. There is no conditioning on a later successful payment. The section 3 hit credit is issued on the actual F hit with its expectation paid via this transfer. The remaining ledger is SOURCES section 4 with the displayed additional surpluses.

## 7. A stronger packing and the remaining gap

For $R\le .0001H$ there are at least $.46B-o(H)$ expected eligible misses, including subsequently rescued returns, as in SOURCES. Each original block occurs in at most three of their edges **including** its fresh recipient incidence. Each incidence removes a distinct zero. An M recipient still has a positive position, so at most two further zeros can be used. An M projected before ever supplying a source has at most three remaining positions. Ordinary blocks have at most three. The new redraws never affect a previously removed zero.

Choose the latest remaining edge. Its fresh recipient has no earlier incidence, and each of at most two source blocks has at most two earlier incidences. Delete at most five edges including the chosen one and repeat. Since $B\ge .00015H/g$, some realization has more than $.0034H$ disjoint eligible misses for large H.

An intervening examination can still consume up to nine pending groups without the ten-group payment or any sparse rescue. Other sources, including padded births, need never create such a group. The packing does not bound either mechanism or the rolling fallback R. The next missing estimate is a charge for those intervening examinations and unprotected births that survives arbitrary positive answers.

[Local rational checks](test_recycling.py) cover the numerical margins and the independent-batch example. They do not certify the adaptive proof.
