# Paying at the first query and reducing rolling fallback

Research draft, unreviewed. This uses [BRIDGE](BRIDGE.md), [SOURCES](SOURCES.md) and the ordinary–M rule of [RECYCLING](RECYCLING.md). It replaces the pending-group policy of RECYCLING for this experiment. The earlier reduction lemmas are assumptions of this note.

## 1. Proposed bound

Keep $H=\lfloor d/80\rfloor$, $g=.00403$, $a=.0081$. Let $R=V+Y+W+O$ count residual rolling fallbacks by the four classes in section 3. Use $B,C$ for expected unpaid and first-center contacts in the **new** terminal experiment. Either $R\ge H/10$ or
$$
.285V+.141Y+.800W+.430O+g(B-4C)_+
\ge .00029H+.012v+.045q+.040J+S .
$$
Here S is the sum of the positive margins specified in sections 4–5 times the expected numbers of their applications. One may discard S.

If $R\le .0001H$, some exact-count realization contains more than $.00486H$ pairwise block-disjoint eligible misses, for large H. The previous guarantee was $.0034H$. This does not prove that these misses or larger R are impossible.

## 2. A common counter for new rolling moves

Write $c_0=\mu-1$, $e_0=\eta-\mu-1/3$, so $0<e_0<.308c_0$. Keep the BRIDGE priorities and correction override. Use its optional rules as well. Let $\tau$ start at zero. An ordinary triple plus one free item creates M on nonnegative $\tau$ (subtract $e_0$), otherwise use the K cancellation (add $c_0$). Include the degree-one K rule of BRIDGE. The following additional rules precede residual fallback.

* On just one M noncenter and one free item, when $\tau<0$, miss both, fix the M center defective and release the two remaining positions. Count by L. Add $c_0+e_0$ to $\tau$. This works for either a wing or the pendant. The free population increases by one net. The step removes one defective and two goods, so $\Delta U=0$ and $\Delta D=\eta-4/3=c_0+e_0$. During initialization prospective r is unchanged, $T+j-2r$ rises by one and the goods bound gains two per L. Thus include L alongside K in both initialization identities. The bound on $m+S_{\rm single}$ still follows by dropping these nonnegative terms. Prior to the free-rule switch $\tau\in[-e_0,c_0+e_0)$, so all changes to the correction excursion are bounded.
* Only **after** the permanent switch of BRIDGE section 3, replace the free-triple counter by the same $\tau$. Set $b_*=\sqrt H$. On a pure free triple take a hit when $\tau\ge -b_*+c_0$, otherwise miss. Add $-c_0$ or $+1$ respectively. Also allow the hit on three queried free positions of an otherwise fallback query when the same inequality holds. Count these post-switch triple hits by G and the pure misses by m'. Four-set priority remains unchanged.
* After that switch, if an otherwise fallback query contains the pendant y of M and two free items s,t, and $\tau\ge-b_*+c_0$, impose the hit yst. Other padding is unrestricted. The old xab, xy and new yst are two disjoint triple vertices with one genuine link. Count this conversion by N. Its $\Delta U=1-2/3-1+2/3=0$, and $\Delta D=\eta+2/3-2\mu=e_0-c_0$. Add this latter quantity to $\tau$.

Use deterministic tie breaking. No new item has two links. The post-switch range is $[-b_*,1)$ for large H. Every counter increment is the corresponding change in D. Its upward distance from the **switch value** is bounded by $1+e_0$, so the upper count and feasibility argument persists. In fact the switch crosses zero by at most one, singleton and pair cycles add at most two in total, and the optional p and four-set cycles add less than .09 and 1.19. Including the counter leaves D below 8. Its possible negative contribution to the final count adds at most $b_*+O(1)$ to X, hence costs $o(H)$. Before the switch the range remains bounded. A conversion needs at most one additional defective in a local minimum assignment. The network coupling argument at the stop still changes only a bounded number of clauses per move.

**Stock check.** Let I be the number of ordinary-to-M creations using this counter. Each such M survives or disappears, so $I\le M+E+R+p+L+N$, where p counts the M singleton cycle. Exactly
$$
\tau=c_0K+(c_0+e_0)L-e_0 I-c_0G+m'+(e_0-c_0)N .
$$
Using the upper bound on $\tau$ gives
$$K+L\le .308(M+E+R+p)+G+N+O(1).$$
Each G creates one lineage, and each N replaces one by two. Thus the extra G and N cancel against the added stock on the left of the lineage count. On the no-crossing branch both are zero. In bounding decreases of $P_*$ there, match each L to its originating creation if that creation was an ordinary-to-M move. The two changes cancel. More generally the ordinary-to-M creation count minus L is at most $M+E+R+p$. This preserves the no-crossing bound of SOURCES.

## 3. Fallback costs

If fallback selects a four-set, A or M, use the old move. If there is a queried dangling endpoint instead, fix it positive and delete its link (Y). The remaining network fallback has one private position on a linked vertex and at least one free position. Indeed two private contacts would have used an earlier rule, other occupied blocks would have priority and a singleton is J. **Require the private position and one queried free item to form a positive pair** (V). This creates a dangling link, leaving the vertex intact. Since $F$ drops by one and u rises by one, $P_*$ is unchanged, and $\Delta U=\Delta D=0$. In initialization the matching increases by zero or one, r increases by one or zero and $T+j-2r$ is unchanged. The old bounds $l\le3H$ and active size at most $6H$ still hold there because every link occupies a distinct vertex position. The new V cannot increase the free-stock loss through $P_*$.

W denotes the M wing fallback fixing a wing and contracting xy. O covers M pendant, A wing and four-set fallback. Endpoint accounting now gives
$$u+2c+Y\le 2q+J+V,$$
where c denotes cleanup. In particular K on a degree-one vertex deletes its only link without exposing another endpoint. N adds a genuine link. With endpoint price $b_e=.25+.135(.223)+4a/9$ and stock allowance $s=.00030(2.308)$ the individual upper bounds are

| Type | Loss bound | Rounded up |
|---|---|---:|
| V | $b_e+s$ | .285 |
| Y | $1/3+.135(2/3)-b_e+s$ | .141 |
| W | $2/3+.135(8/3-\eta)+s$ | .800 |
| O | $1/3+.135\max(2/3,1+\mu-\eta,\mu+4/3-\alpha+.045)+s$ | .430 |

The .045 covers A creation when the fallback removes A. The W move releases two free bits including the contracted spare. The A move leaves a triple and one free bit, the pendant move leaves a triple, and the four-set move releases three free bits. Apply these losses in X in place of the pooled $1.11R$ allowance, keeping the same larger allowance for E. Cleanup is still financed by two endpoint prices. For the separate no-crossing contradiction one may revert to the old coarse X and endpoint upper estimates since the new increments are smaller. All other margins in SOURCES are unchanged.

## 4. Immediate joint assignments

At a real unpadded wing–wing or wing–pendant query on two fresh M blocks, choose additional untouched positions deterministically **before** observing any answer. No queried position outside the two blocks is allowed. Do not use positions merely because they remain unresolved. Use untouched initially free items with odds $1/4$ if enough remain, otherwise use additional fresh M blocks. If neither is available use the original MASKS two-block rule without extra gain. This last case occurs only boundedly often because fewer than eight additional fresh M blocks remain at its first occurrence and no terminal rule creates fresh M.

For k M blocks and j initially free items let
$$m=1+5x+4x^2+x^3,\quad w=1+3x+x^2,\quad e=1+2x+x^2.$$
Index by excess ones over k. Let $n=m^k(1+x)^j$ and let d replace the two queried factors by w for each wing and e for each pendant. Let $P_i$ be the input excess distribution under independent M odds .235 and free odds .25. With parameter t set
$$Z_i=t d_i+(1-t)(n_i-d_i),\qquad R_i=P_i/Z_i.$$
Read the combined total privately and draw uniformly within an answer and total, with unconditional comparison mass $tR_i$ per miss pattern and $(1-t)R_i$ per hit pattern. Retire every selected block, including those absent from the test. Nothing is revealed to the decision policy except the real answer. All selected extra positions lose any independent-pool status.

Let $p=t\sum d_iR_i$ and $H_0$ be the sum of the input entropies. The gain over baseline including the test is at least
$$A=1-\sum P_i\log_2 R_i-H_0.$$
Indeed output entropy adds the cross entropy of p against t to the expected negative log R. Subtracting answer entropy leaves an additional nonnegative binary divergence. The inequality is the affine tangent at t and hence transfers as in MASKS.

| Query | k | j | t | Treatment | Margin in S |
|---|---:|---:|---:|---|---:|
| wing–wing | 2 | 25 | .997 | protect both | .0015 |
| wing–pendant | 2 | 10 | .277 | protect both | .0034 |
| wing–wing | 10 | 0 | .999 | retire all as unprotected old | .01915 |
| wing–pendant | 7 | 0 | .220 | retire all as unprotected old | .01187 |

For the protected rows $A+2ap>2[g+a(4-\eta)]$ by at least the stated margin. Combine the original protection budget for **all** free items with the input zero counts of these M blocks. Their combined zero count is preserved, and a miss removes two zeros immediately. No individual output free count is assumed. For the other rows $A>kg$ by the displayed margin. Every consumed M is paid once. A later query of its center earns no fresh-center benefit. The resulting unprotected bits could supply future masks.

This eliminates the need for a pending group, a future rescue or the ten-group restriction in these modes. It changes the population available to future tests. If $D_{10},F_7$ count the last two rows in expectation, then $B+C+10D_{10}+7F_7\le M$. In particular the extra blocks cannot also be counted as fresh recipients.

## 5. Padded tests and narrower eligibility

Apply these rules only on real tests with no other candidates or active continuations. Keep the original protected, reserved and independent-padding priorities for a single M. Keep the L rules of RECYCLING for unpadded ordinary–M pairs (the L in section 2 here counts a different, rolling move). No extra S is claimed for those ordinary pairs.

For three fresh noncenter M blocks choose one queried bit in each. Use section 4 with $k=3,j=0$ and replace all three queried factors in n to obtain d. Use t equal to .344, .360, .373 or .384 for zero through three selected pendants. Since $t<1/2$, the tangent of $1-h_2$ at t is decreasing. Any extra positions only decrease the real miss probability below the local one. Thus A still applies and exceeds $3[g+a(4-\eta)]$ by .010. Protect all three and add .010 to S per such step.

For two single noncenter contacts with ordinary old padding satisfying the .853 cap, protect both on wing–wing with at least two such positions and wing–pendant with at least one. Take $k=2,j=0$, with $t=.366,.367$ respectively. Write $K=H_0-H_{\rm out}$ for the pattern entropy loss. With $r=2,1$ respectively, $p(.853)^r<1/2$ and
$$1-h_2(p(.853)^r)-K>2[g+a(4-\eta)]+.013.$$
Add .013 to S for each. Use the tangent at the displayed cap. This holds under arbitrary dependence among the old positions by the public flip bound.

For an otherwise eligible sparse single M, let y be the hypothetical public miss probability under the original Gibbs mode and $\theta$ the Gibbs miss of its queried bit. Use these modes outside the open interval indicated, before any return assignment.

| Contact | Open interval | t at or below lower endpoint | t at or above upper endpoint |
|---|---|---:|---:|
| Wing | (.467,.532) | .473 | .533 |
| Pendant | (.468,.530) | .467 | .541 |

Here $k=1,j=0$, d is w or e. The new miss probability is $yp/\theta$ by freshness under Q. Evaluating $1-h_2(yp/\theta)-K$ at the corresponding endpoint already gives more than g, on the correct side of one half for monotonicity. Use the tangent there. These paid steps receive no return or newly independent labels. Inside the interval use the original Gibbs rule and later return accounting.

## 6. Transfer and packing audit

**Live flips.** The local conditional comparison mass per assignment is proportional to $R_i$ within a given answer. All consecutive ratios are at least $.147/.853$. For unpadded real queries only within-answer flips matter. With padding a flip can turn a local miss into a hit. Check also the factor $(1-t)/t$, automatic for $t\le1/2$. In the three-block rule the selected local answer is not separately revealed. Positive restrictions preserve all upward flips, and publicly removed zeros no longer participate.

**Exposure.** Use the latent exact input types and count layers of MASKS. Initially free comparison bits used here must never have been observed or privately selected. For the label analysis defer revealing them, selecting by public history only. When a different rule first uses an initially free bit, remove it from eligibility, including uses that leave its value hidden. The unused ones remain independent Bernoulli under Q. Sections 4–5 reveal whole newly selected groups in the analysis record and retain only actual answers publicly. All previous answers are preserved because no selected input position was previously examined. Combined input weight is conserved, including in mixed-odds rows. No policy decision uses a latent total. The final assignment determines the record by deterministic replay, including orientations in earlier contractions. The input split between groups is not recorded.

For a free input later redistributed, count its baseline entropy once at the time of selection, excluding it from the initial exterior reveal. All other initially free bits can be revealed at their first use or at termination. This merely defers the product input factors under Q. Each new label reveal is bounded in size and has bounded surprise on its support. As in RECYCLING section 6 the expected Q surprise of the label record minus its divergence gives exact entropy. Data processing bounds divergence by the input conditioning cost $O(\log(n+1))$. The conditional comparison expectations for bounded local statistics therefore cost $o(H)$ in total by Pinsker and Cauchy–Schwarz. Count the selected input zero totals using the **output** totals, equal pathwise. Transfer public answer tangents separately. Thus the new charges can be inserted into SOURCES without assuming the Q posterior equals the exact posterior.

**Packing.** When $R\le .0001H$, the proposed inequality gives $B\ge .00021H/g$. Count all predictable eligible attempts in section 5, including those later rescued by returns. Their expected number of actual misses is at least $.467B-o(H)$ by the public transfer. Apply the latest-first deletion argument of RECYCLING section 7. Extra retired M blocks can only be sources, and a source still loses a distinct zero on each of these misses. All initially free positions are protected, even after redistribution. Each chosen edge deletes at most five edges, giving
$$.467(.00021)/(5g)>.00486.$$

**Limits.** Bulk retirement can create unprotected masks. One cannot use the same blocks as both removed candidates and guaranteed protected sources. The rolling counter can run out of room, and a sequence of M wing fallbacks is still charged linearly. A complete proof must control both the residual source process and the rolling losses, or bypass them.

[Local checks](test_settlement.py) use rational logarithm enclosures. They verify the numerical inequalities, not the induction or the adaptive proof.
