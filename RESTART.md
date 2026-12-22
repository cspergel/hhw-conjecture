# A restart needs an outside contact

Unreviewed extension of [LINEAGE](LINEAGE.md), conditional on its rolling and terminal reductions. This is a statement about a modified comparison policy. It is not a universal statement about actual testing transcripts.

## 1. Pathwise restriction

Retain the definitions of N, Z and clean units from LINEAGE. The weight of a wedge is two and of a free bit one. Call a retained positive observation **mixed** if it observes both a clean position and a position outside the currently clean units. This includes observations involving other candidates. A privately skipped position does not count. Let T count mixed hits touching clean weight at most three.

The proposed strengthened inequality is
$$N\le 3Z+2T.$$
In particular, repeatedly regrouping clean positions and testing them **without outside contact** never supplies an eligible source. Previously even a clean-only positive test could supply up to four charges.

Keep the SHIELD rolling inequality without optional surpluses. For $R\le .0001H$ it follows as in LINEAGE that
$$3\mathbb E Z+2\mathbb E T\ge .467 B+.358\,\mathrm{QD}-o(H)>.0271H.$$
For example, in the absence of outside source blocks ($Z=0$), this would require more than $.01355H$ mixed hits in expectation. A mixed hit can involve a new candidate, so $Z=0$ by itself does not force $T=0$.

## 2. Pricing protection on a hit

Use $z=.235$, $a=.0081$, $f=1-h_2$. In a touched wedge W with clauses xb, xy, let $l$ be a leaf's miss probability, $d$ the probability both leaves miss, and m the expected number of zeros. Set $s=1/(1+z)$. Directly
$$d=1/(1+3z+z^2),\qquad l=(1+z)d,\qquad m=(2+3z)d.$$

For a collection of clean units let u be the probability that the selected clean positions all miss under the product comparison. Write E for the mean number of zeros in the entire touched units and C for that mean given that the clean selection misses. Add the following E and C entries and multiply the u entries.

| Unit and selection | u | E | C |
|---|---:|---:|---:|
| Free bit | s | s | 1 |
| W, one leaf | l | m | $1+s$ |
| W, both leaves | d | m | 2 |

A selection including a center has miss probability at most $\Pr(x=0)$, small enough in the cases below to use the full weight bound directly. A clean-only test is handled here even if that center had a return mark. Relinquish the mark on actual examination and do not count a later return.

If the full miss probability is p, the expected price to protect every touched clean unit **only on a hit** is $a(E-pC)$. Indeed the full miss factors into the clean restriction and the outside restriction. No independence is needed among the outside items. With miss credit V the test therefore pays by checking $f(p)+(V+aC)p\ge aE$ plus any other targets. Alternatively bound the protection price by $ka(1-p)$ for total weight k.

For the transfer, use the deferred clean-label record of LINEAGE. One may use a separate record that completes the clean units when they cease being clean, even if their labels are left hidden for a continuation in the entropy calculation. Their expected zero count before the observation is E under the comparison; on a full miss its conditional mean is C. Equivalently, transfer the bounded statistic (zero count minus C) times the miss indicator, whose conditional mean is zero even with outside padding fixed. The public answer tangent is transferred separately. Do not expose a surviving clean free descendant to the policy. These are estimates in aggregate with the same sublinear error as LINEAGE.

## 3. Clean-only tests

Retain the weight-at-least-five priority of LINEAGE. For smaller weights with no outside contact, use the real test and protect all touched positions on a hit. On a miss keep the old clean reduction. The table gives additional continuations retained on a hit, with the same letters as in LINEAGE and CONTINUATIONS.

| Selection | Continuation | Credit on hit |
|---|---|---:|
| One leaf from each of two wedges | Six-position path P | .02148 |
| One wedge leaf and two free bits | G | .0174 |
| Three free bits | Positive triple T of CONTINUATIONS | .0433 |
| Both leaves of one wedge and one free bit | Component D below | .0174 |
| Other clean-only tests of weight at most four | None | 0 |

Here the continuation T is unrelated to the count in section 1. The first row follows by joining the wedges with the positive pair. The second has clauses buv, bx, xy. If two wedges are touched with both leaves selected in at least one, the miss cap is $ld$; for both leaves and two free bits it is $ds^2$. Those cases need no continuation. For each exact product the check is
$$f(u)+(1-u)g_{\rm child}\ge a(E-uC).$$
For instance the two-wedge product $l^2$ is about .49226, so the bare entropy deficit is insufficient. The hit leaves exactly the path for which LINEAGE already supplies the continuation.

**D component.** The clauses are xb, xy, byv. At its first examination use target .0174. Local miss probability at most .248 needs no child. Above that cutoff the only possibilities are a single leaf b or y, leaving an isolated positive pair, or v, leaving the triangle xb, xy, by. The miss cap is .648. Use miss credit .0433, so the high and low rows are dominated respectively by K and L of CONTINUATIONS. For a pair follow its ordinary isolated-pair rule. For the triangle use the two symmetric contractions of [THREE](THREE.md), retaining a spare indicating whether all three were defective. At most $\log_2 3$ orientation bits are lost, so $2-\log_2 3$ covers the credit and the .017 reserve on the spare. As before omit contractions in the bounded terminal no-goods exception. The spare has odds $z/3$ and is never treated as a regular .853 bit.

In all these continuations the protection is for any surviving positions **after** they become old padding. An active position is not charged also as protected padding. Replace any projected pair or triangle by its own reserved spare, dropping any unused protection on the removed positions. Actual zero removals cannot exceed the prepaid zeros.

## 4. Mixed tests of weight three and four

Temporarily ignore the return marks of touched clean wedges for candidate selection. If the private six or seven rule applies to the remaining candidates, use that rule and leave the clean units untouched. Otherwise take the real answer. Keep the usual clean reduction on misses.

**With other candidates.** Protect every touched clean unit on a hit. With one to three candidates use the unchanged product probabilities and the continuation/ordinary rows of LINEAGE, including their credits on a real miss. Use the ordinary pair contraction only on a single ordinary contact in that block. No special joint tilt is needed. Keep the fresh center allowance of $5g$ plus at most $3a$ protection per fresh center. Other fresh blocks on these steps need no new protection. For weight k equal to three or four the clean miss cap is respectively .569 or .493. For row parameters $(u_i,V_i,g_i)$, check
$$
\min_{p\le u_{\rm clean}\prod u_i}\big[f(p)+p(ka+\sum V_i)\big]
\ \ge\ ka+\sum g_i,
$$
including the extra center allowances in the target. The only refinement needed in this check is a single K with weight three. There use the exact clean product and $a(E-pC)$ instead. For four through six candidates the two dominating classes from LINEAGE section 4 suffice. This overrides the normal sparse and queue entry rules. No paid M here earns a second return.

**Without other candidates.** The outside positions are old padding. With a reserved spare, use the cap $.928u$ and add .017 to the miss credit, spending it on a real miss. The cap follows because the spare from an isolated pair has zero probability at most $2/(2+z)$ and the triangle spare at most $3/(3+z)$. Subsequent positive OR restrictions preserve the lower odds by the upward flip argument. The projected bit is fresh at contraction and earlier constraints on that isolated component do not distinguish its projected values. This is a weaker cap than the ordinary .853 estimate. The full protection test passes.

With only regular old padding the miss cap is $.853u$. Full protection passes at weight four, or at weight three when both leaves are selected, or when the center is selected. The two remaining weight-three shapes are three free bits or one leaf and a free bit.

**Protect the third use.** For those two shapes, on a hit retire the clean units and group their positions together. Permit at most two later selected source charges to that group. Immediately after the second selected miss, mark all remaining live positions in the group protected. There is no active continuation or projection on this group. Its positions are plain old bits from this point onward. Use the same deterministic single-source selection as LINEAGE.

To spend any of this delayed protection, the group must originally have had all three possible zeros. Then the selected clean positions at the creating test were all zero. For a wedge this follows because two zeros force x alone to be defective. Since the creating test hit, the probability of needing the single remaining zero is bounded by $u-p$. The entire expected cost is therefore at most $a(u-p)$, and it suffices that
$$\min_{0\le p\le .853u}\{f(p)+ap\}\ge au.$$
For the tight shape $u=ls$, at the upper endpoint the deficit exceeds .0006846 and the required cost is below .0006765. The eligibility decision never uses hidden zero counts. For transfer, count the bounded local event that the clean selection misses but the real test hits, before any future choice to charge this group. This avoids conditioning on future use.

## 5. Counting

Leave mixed weight-one and weight-two contacts under LINEAGE. They can expose at most two clean zeros per hit. The new rules make all clean-only hits and all mixed hits of weight at least four unavailable as sources. The delayed group rule limits the remaining weight-three hits to two selected charges, even when all three zeros survive the creating test. Applying the pathwise assignment of LINEAGE gives $N\le3Z+2T$. The new policy can change B, Z, T and the rolling comparison realization. No counts from the old policy are added to these.

[The local tests](test_restart.py) check numerical bounds, transitions and mixed rows. They do not verify the entire induction. The inequality still permits linearly many mixed hits, including highly balanced tests. An upper bound on the combined supply of outside sources and mixed hits, and control of the separate high-fallback regime, are still needed.
