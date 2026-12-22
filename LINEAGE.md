# A miss cannot by itself supply the next unpaid mask

Unreviewed structural extension of [SHIELD](SHIELD.md). This concerns the auxiliary comparison, with all previous rolling and exact-count lemmas assumed. It is not a theorem about every transcript of an optimal tree.

## 1. Statement

Keep the SHIELD inequality with $S'$ dropped, $g=.00403$, protection price $a=.0081$ and odds $z=.235$. Change the terminal policy below. Count pre-tail sparse attempts, including later center rescues and queue discharges, only **after** the new priorities. An ordinary attempt here means a nonqueued attempt using the unchanged fresh M distribution, not a test on an ordinary triple.

On each realization let N count actual misses on these attempts. Call an M block born clean if it was the fresh recipient of an ordinary attempt that missed. A queued recipient is excluded because its comparison law can depend on other members of its batch.

* Z counts distinct original blocks **not born clean** used as sources on these N misses. One can count just a single selected nonclean source per miss as in section 5.
* T counts retained positive observations touching still-clean positions of born-clean blocks with total touched clean weight at most four. A private OR counts only the positions actually selected. Weight is defined below.

The proposed pathwise bound is
$$N\le 3Z+4T.$$
In particular a chain cannot keep propagating using only previous ordinary sparse misses and intervening negative observations. Each further miss requires a source from outside that population or a prior positive observation that changed the status of a clean group. The positive observation need not itself have been an eligible attempt.

Writing QD for expected pre-tail discharges, the public comparison gives
$$3\,\mathbb E Z+4\,\mathbb E T\ \ge\ .467B+.358\,\mathrm{QD}-o(H).$$
If $R\le .0001H$, this forces more than $.0271H$ on the left for sufficiently large H, even without the discharge term. There is no upper bound of the required strength on Z and T here.

## 2. What a miss leaves

In M the clauses are xab and xy. On a miss at y the center x is forced and a,b are independent free bits. On a miss at a, retain the wedge W with clauses xb, xy on the remaining three bits. In either case these distributions under the unconditioned comparison are independent of earlier observations and of other groups: the real miss is the intersection of the selected fresh zero and the event that the padding misses. Keep these residual patterns hidden for analysis.

Each free bit is one clean unit of weight one. W is one clean unit of weight two. The weights bound the numbers of zeros. Use the independent pool of [CONTINUATIONS](CONTINUATIONS.md) for clean free bits. Track only units descending from the indicated misses for the weight priority. On any further retained miss a touched free bit disappears. A touched W reduces to forced bits and at most one independent free bit: missing a leaf forces x, missing x forces both leaves. A surviving free bit stays clean. A forced one cannot supply a miss. No other block can impose a new clause on these residual bits by a negative OR.

On the first retained hit involving a unit, retire its clean status. This includes entry into a new active continuation. Section 4 protects the unit on large contacts. Unexamined units on skipped parts of private tests are unchanged.

Keep the optional return mark on x of W until first examination of the unit. If x is selected as a returning candidate use the existing payment, subject to section 4. Otherwise relinquish the mark when retiring or reducing the wedge. This can increase B. No payment is obtained just by retaining W.

## 3. Closing the direct wedge-to-M transition

Use this rule before recording an attempt or assigning a queued pattern. It concerns the sparse shapes with one fresh M and no other candidate active in the test. Previously protected and specially reserved payments can keep priority. If a W position supplies padding, the only difficult case is a single W leaf b with a single fresh wing A and no additional padding.

Indeed, check every nonempty local W subset. Its miss probability is at most .702. With a fresh pendant, with both leaves, or with an additional old bit satisfying the .853 flip bound, the product bound is below .467 and $1-h_2(p)>g$. Use the unchanged product law. The old-bit factor is used only for a different unit, because both leaves of one W have their own joint calculation. A reserved spare uses its own allowance. A hit in these easy cases can retire the touched units.

For b with A alone, write $p=\Pr(b=0)\Pr(A=0)=.5126868459\ldots$. On a hit retain the isolated component
$$U=(xb,xy,XAB,XY,bA).$$
It is isolated because the earlier miss fixed the old tested wing zero, and neither W nor the new M had another retained examination. Give U target .0074. Then
$$1-h_2(p)+(1-p)(.0074)>.00403.$$
On a miss use the usual reductions, retaining the surviving old free bit as clean. No additional target is needed on the fresh residual. Use neither later center payment for this transition.

For U and the six-position path $P=(xy,xb,bA,AX,XY)$ use the following rows in CONTINUATIONS. Each gives an upper bound u on the local miss and a child target V on a real miss. The group targets are .0074 for U and .02148 for P. The symbols H and K in this table are the old continuation components.

| Group | Queried subset | u | Child | V |
|---|---|---:|---|---:|
| U | B | .762 | P | .02148 |
| U | y | .588 | K | .0174 |
| U | Y, or the pair B Y, or the pair B y | .562 | H | .0433 |
| U | all other subsets | .448 | none | 0 |
| P | one endpoint | .597 | H | .0433 |
| P | all other subsets | .413 | none | 0 |

On a miss remove queried zeros and clauses satisfied by forced ones. For example U with y missing forces x and leaves XAB, XY, bA, which is K. The checker verifies the residual clauses up to relabeling for every nonzero-probability child row. New groups use the unchanged odds throughout. As in CONTINUATIONS use the seven-candidate private rule, and no child credit on a private step.

**Mixed exception.** The new exception is U queried only at B together with one fresh noncenter M. The required sum is .01143. Write $q=\Pr_U(B=0)=.7613489263\ldots$.

* For a lone pendant on M, use the single-block weight-preserving kernel of SETTLEMENT with $t=94/194$ (miss-to-hit multiplier .94). Write y for its local miss and K' for the pattern entropy loss. The upper cap $qy$ gives $1-h_2(qy)+.02148qy-K'>.01143$ and the expression is decreasing up to that cap. Live upward flips across a local miss-to-hit change only improve the ratio. This modification does not change the U child on a real miss.
* For a single fresh wing, use the exact unpadded product or the upper cap with an extra factor .853. For multiple noncenter positions use the joint local product cap. With a reserved spare use the unchanged M law and add .017 to the miss credit instead. All pass.

For the other mixed rows apply $\min_{0\le p\le\prod u}(1-h_2(p)+p\sum V)$ as before. The checker tests all new combinations through four candidates. For five to seven, dominate the pairs (u,target) by (.585,.085788), (.610,.05) or (.776,.0174), discarding miss credit and using −1 on private steps. The earlier M and J exception remains unchanged.

If all sparse padding consists instead of clean free bits, the existing independent-pool rules suffice. Therefore **at least one position on every remaining eligible attempt lies outside the clean units**.

## 4. Large contacts cannot erase arbitrarily many clean units

Apply this priority first, before the other terminal rules. Count each clean unit meeting the query once. For total weight at least five, temporarily omit the return marks of the touched wedges from candidate selection. A skipped wedge keeps its original mark. Other active components remain candidates.

**Weight at least nine.** In fixed order select whole units until the sum first reaches nine, so the selected weight k is nine or ten. Privately observe the OR of one queried bit from each selected unit. With i wedges and $k-2i$ free bits the miss cap is
$$u=.702^i .810^{k-2i}.$$
Independence here concerns clean units alone. Even for a private observation,
$$1-h_2(u)-u>ka.$$
On a hit protect all selected units, retiring their marks. On a miss reduce them as in section 2. Leave all other units alone and reoptimize. This step removes or reduces at least one clean unit and cannot repeat indefinitely without new births.

**Weight five through eight.** If the remaining candidates trigger a private six or seven rule, use it without selecting any clean position. Otherwise observe the real answer. With no candidates the same cap satisfies $1-h_2(u)>ka(1-u)$. Thus on a hit pay for all k possible zeros. On a miss the units remain clean after reduction.

With one through six candidates take their ordinary unmodified product laws. Retire affected active components without needing any child, contraction or return bonus beyond the payments below. In particular no fresh M special kernel is used on these steps. The clean factor is at most .4. Each remaining candidate is dominated in (miss cap, required payment) by (.585,.111) or (.776,.051). The first covers ordinary triples including their protection, and fresh centers including protection. The second covers the other active targets, noncenter M and returns. Protect all freshly examined ordinary and M blocks here: even the worst two ordinary zeros or three M zeros fit the indicated allowances. For n candidates, i of the first kind, the certified inequality is
$$
\min_{0\le p\le .4(.585)^i(.776)^{n-i}}
[1-h_2(p)+8ap]>.111i+.051(n-i)+8a.
$$
This pays for all touched clean units on a hit. On a miss use section 2. The same estimates hold if extra old positions are queried since the cap only decreases. We drop the optional S' surpluses in the claimed inequality.

## 5. Counting and audit

For each eligible miss select one padding position outside the clean units, deterministically before the answer. The test fixes that position zero. Protected and reserved positions are already excluded by the earlier rules, and exterior positions were protected. A source outside the born-clean population can be selected on at most three misses because these use distinct removed positions on a positive M or an ordinary triple, with the same projection convention as QUEUE.

If the selected source belongs to a born-clean block, trace that position back through clean miss reductions to its first retained hit while clean. It could not still be clean at selection. A large contact either skipped it or protected it on a hit. Thus the earlier hit had weight at most four. Charge the position to that hit. For each unit the number of distinct such zero positions is at most its weight. A subsequent projected continuation spare has a separate reserve and cannot serve as the selected source. This proves the pathwise inequality. No independence of selected edges or conditioning on future return success enters the count.

For label transfer, split the revelation of a Gibbs M on an ordinary sparse miss into the observed zero and deferred residual. On a miss the fresh and padding restrictions factor under Q. Subsequent retained misses on clean units again factor and on a hit either complete the touched units or retain the isolated continuation specified above. No other active group or pending batch contains a clean unit. Keep the separate public record for tangent bounds and the deferred-label analysis record for pattern entropy, as in MASKS and CONTINUATIONS. Reveals and private selections have bounded size, and the new U and P descendants strictly shrink. For real tests touching many unrelated old positions the only new clean reveals are bounded by the weight priority. This keeps the original sublinear transfer error. The omitted return marks never earn a bonus. Queue discharges still have the SHIELD conditional probabilities since the clean exclusions occur before choosing the next slot and do not inspect it.

[Local checks](test_lineage.py) verify the component transitions, mixed bounds and large-contact inequalities. The remaining issue is that small positive observations can occur frequently, and the source population outside ordinary sparse misses may be large. The pathwise count does not by itself contradict either possibility.
