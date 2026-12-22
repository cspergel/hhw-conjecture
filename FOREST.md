# A subcritical bound for the ancestry of sparse misses

Unreviewed research draft. This changes the terminal policy of [RESTART](RESTART.md). It assumes the earlier rolling and entropy lemmas, including the deferred assignment argument of QUEUE and SHIELD. It is not a proof of the asymptotic conjecture.

## 1. Main claim

Use $H=\lfloor d/80\rfloor$ and the SHIELD rolling inequality without optional surpluses. Count pre-tail eligible sparse misses, including misses later paid by a return. Distinguish the $N_o$ ordinary ones (unchanged fresh M law) and the $N_q$ discharges (prepaid queue labels). Write $N=N_o+N_q$. Here ordinary refers to a nonqueued attempt, not to a positive triple.

Before each such attempt select one padding position outside the clean units as in LINEAGE. If it misses, give the new recipient as parent the earlier ordinary miss that produced the selected position's block, if there is one. Otherwise count the new recipient as a root. Let L count roots. Label these nodes by time of birth. This is a forest because a fresh recipient has not previously been used and edges go forward in time. Queued recipients have no children by this definition. Their later use as a selected source produces a root.

With expectations under the exact experiment, the proposed estimates are
$$
\mathbb E L\ \ge\ .066\,\mathbb E N+.272\,\mathrm{QD}-o(H),
\qquad
\mathbb E N_{\ge j+1}\ \le\ .960\,\mathbb E N_{\ge j}+o(H).
$$
Here QD is the expected number of pre-tail discharges, and depth starts at zero. The second statement applies for each fixed j. It does not assert a bound conditional on a selected root or a particular future event. No branching independence is assumed.

This removes the mixed-hit count from the earlier supply bound. If $R\le .0001H$, the first inequality forces **more than $.00179H$ expected root misses** for sufficiently large H. Since an outside block supplies at most three selected zeros, the expected number of distinct outside source blocks exceeds $.000596H$. In particular a sublinear outside supply cannot sustain the required number of attempts. A linear outside supply is not ruled out.

## 2. Assign a value to each clean unit

As in LINEAGE, an ordinary wing miss creates one wedge W with clauses xb, xy. An ordinary pendant miss creates two independent free bits. These units are born only on the ordinary misses counted here. The residual odds are $z=.235$. The units descend from their birth block; the subscript on $N_o$ refers to every ordinary miss, regardless of whether its own parent is outside.

Use two different numerical valuations of the **same policy**.

| Estimate | Free bit F | Wedge D | Extra allowance per discharge |
|---|---:|---:|---:|
| Aggregate | .390 | .934 | .062 |
| Depth | .452 | .960 | 0 |

In each row $2F<D$. At an exposure, count as output every zero in a retiring clean unit that is left unprotected on a hit, even if it is not yet available as padding. On a miss count the value of any surviving clean descendant instead. On a fully protected hit the output is zero. No position counted as output can supply more than one selected miss: that miss deletes the position. A contracted continuation spare has its own reserve and is never selected. Positions can also disappear without being used.

Put $s=1/(1+z)$ and $m=(2+3z)/(1+3z+z^2)$, the free zero probability and mean wedge zeros. Let p denote the **whole** miss probability at the public history under the unconditioned comparison, after choosing the mode. For $p\ge .425$ the following upper bounds on expected output apply separately per touched unit.

| Selection | Output upper bound | Reason |
|---|---:|---|
| Free bit | $s-p$ | A miss removes its sole zero. |
| One wedge leaf | $m-p(1+s-F)$ | A miss fixes x positive, removes a zero and leaves one clean free bit. |
| Both leaves | $m-2p$ | A miss removes both zeros. |

Each bound is below its unit value in both rows. For example the single-leaf bound at .425 is below .93336 with the aggregate valuation. A wedge center cannot have miss probability this high. These estimates are exact comparison expectations before any optional protection, not bounds on how many children one realized block may have.

A discharge can touch at most one clean free bit, never a wedge or two clean bits (section 3). Its public miss probability is above .358 by SHIELD. Thus its free output is below $.452$, paid by $.390+.062$ or by $.452$ alone. It is not necessary to charge this allowance on discharges without clean padding.

For lower p, the entropy deficit can instead protect every retiring unit on a hit. On a miss the only possible survivor per wedge is a free bit of smaller value. The next section checks that the same deficit is not also needed to pay other candidates.

## 3. Policy and simultaneous payments

Use the previous rules away from clean contacts. On a clean contact relinquish the x-return bonus for any wedge actually examined. Ignore such returns when forming the other candidate list. Leave privately skipped units unchanged. On weight at least five retain LINEAGE's large-contact priority. On clean-only tests of smaller weight use RESTART's protection and continuations. These rows have zero unprotected output on a hit. Protection applies to the original positions if they later become old, with projected spares separately reserved.

For mixed clean weight k from one through four, retain the ordinary private six or active private seven rule if triggered by the other candidates, skipping all clean units. Otherwise use the real query. Weight four uses RESTART section 4, which protects its clean units on a hit. For weights one through three use the following priority instead of RESTART's partial protection. Compute the public miss probability $p_0$ under unmodified product inputs. No hidden value is used for this choice.

**Low miss.** If $p_0\le .425$, retain those inputs. Protect all touched clean units on a hit. Each candidate uses the usual continuation row $(u,V,g_i)$ of LINEAGE, including ordinary contractions for single contacts and the .05 payment for fresh centers. Center protection fits that allowance. No other fresh block requires new protection on these steps. With clean cap $c_k=s,l,ls$ respectively, $l=(1+z)/(1+3z+z^2)$, the certificate is
$$
\min_{0\le y\le\min(.425,c_k\prod_i u_i)}
\{1-h_2(y)+y(ka+\textstyle\sum_i V_i)\}
\ \ge\ ka+\sum_i g_i,\qquad a=.0081 .
$$
This includes zero candidates. Through three candidates all tuples are checked, including the former exceptional pairs. For four through six use the three dominating pairs of LINEAGE, dropping successor credits, using $s$ and the worst cost $3a$. The D component of RESTART uses K or L as before. These estimates use a tangent on the indicated interval.

**Higher miss.** If $p_0>.425$, keep unmodified inputs and permit unprotected output on a hit. The same check without the .425 cap and without the $ka$ terms passes except for a sole ordinary singleton or sole fresh noncenter M. With zero candidates the test needs no further credit. Four or more candidates have cap below .425.

* For the ordinary singleton, only one clean free bit can fit this regime. Its exact unpadded miss is $.585s$ and the usual .177 double credit suffices. An extra regular old bit drops the cap below .425. With a reserved spare add its .017 miss credit.
* For a sole fresh M, a multiple noncenter selection already has cap below .425. For one leaf of W plus one fresh wing use U on the unpadded hit as in LINEAGE; for one free bit with a pendant or two free bits with a wing use G or J of CONTINUATIONS. A lone free bit with a wing and a lone wedge leaf with a pendant pay directly. Additional regular old padding reduces the cap below .46 except for one free bit, one fresh wing and **one** additional old position. Reserved or protected payments take their former priority. For a miss outside the open interval (.46,.54) the unchanged law suffices by the deficit.
* In the remaining one-free-bit, wing and old-position case retain the earlier independent-pool priority where applicable. Otherwise use the SETTLEMENT wing tilt only in the two narrow bands inside (.46,.54) but outside (.467,.532). The actual tilted miss still exceeds .425, since the smaller local miss multiplier is above .980. Inside (.467,.532) use the original eligibility and discharge rules. A queued label here is the only case needing the lower .358 estimate from section 2. The selected outside source is the old position, not the clean free bit.

The U and G/J entries above concern tests with no other padding, so they retain the required isolated components. Any clean units going into those continuations on a hit are counted in full as unprotected output. On a miss, surviving descendants from the previously clean units remain clean. Do not mark the additional fresh residual clean unless the test was an actual ordinary eligible miss. There is no need to count the same child twice. These choices can alter B and all subsequent counts.

## 4. From the local values to a forest

Fix a predictable class of parent nodes, for example all ordinary nodes of depth at least j. Include their clean units and descendants. Each unit's class is known when the unit is created. A test can touch several classes. Apply section 2 to the selected units separately, keeping the same whole-test probability p. For clarity, on a single-leaf contact the zeros on a hit have expectation $m-p(1+s)$ because the full miss forces a zero and leaves the other leaf free. The survivor on a miss contributes $pF$. The calculation requires no independence between the output counts of different units.

For the exact transfer use RESTART's deferred clean-label record. At each retained step the earlier public history determines the selected classes. Transfer the total zeros of a newly examined unit and the centered zero count on a full miss separately. The centered term has zero conditional comparison mean even if outside labels have been exposed, since a miss intersects independent clean zero conditions. A surviving free descendant can remain hidden: on a wedge miss the counted hit output is zero, and the expression for the centered term can equivalently be combined with the total into the observable statistic
$$
\mathbf1_{\rm hit}\#\text{zeros}+C\mathbf1_{\rm miss},
$$
with $C=1+s$ for one leaf, 2 for two leaves and 1 for a free bit. Its conditional mean is the original mean. This avoids revealing the survivor prematurely. Use the public transfer for p. In particular a discharge is not evaluated conditional on knowing its queued label. These transfers cost $o(H)$ by the earlier divergence bounds, bounded contact sizes and linear step count. The class indicator multiplies a bounded statistic and is fixed before the answer.

When summed, every carried unit value cancels at its next examination; unused values can be discarded. Each selected nonroot miss charges one distinct output zero of its parent. A queued node has no descendants by definition. With the depth valuation this gives
$$
\mathbb E N_{\ge j+1}\le .960\,\mathbb E N_{o,\ge j}+o(H)
\le .960\,\mathbb E N_{\ge j}+o(H).
$$
With the aggregate valuation on all parents it gives
$$
\mathbb E(N-L)\le .934\,\mathbb E N_o+.062\,\mathrm{QD}+o(H).
$$
Use $\mathbb E N_q\ge .358\,\mathrm{QD}-o(H)$ and $.934(.358)-.062>.272$ to obtain section 1. The stronger .934 factor is **not** claimed as a generation bound without the discharge allowance.

Finally the SHIELD low-fallback estimate gives $\mathbb E N\ge .467B+.358\,\mathrm{QD}-o(H)$ and $B\ge(.00029-.558\cdot .0001)H/.00403$. Substitution yields the stated root requirement. The bounded tail does not affect it.

## 5. Remaining question

The remaining count concerns new roots. A single block outside the ordinary-miss population has limited capacity, but a new outside block can arise on each of many positive tests. Nothing above pays for all those births or rules out frequent rolling fallback. In particular a geometric estimate on descendants does not prove a geometric estimate on the entire process with new roots. The finite numerical certificates are in [test_forest.py](test_forest.py).
