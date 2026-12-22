# Simultaneous returns and retained rolling credit

**Unreviewed research draft.** Two conditional extensions of [WINDOWS](WINDOWS.md). Neither closes HHW. The first uses an auxiliary observation hypothesis, the second uses the pre-absorption inequality of [SOURCES §4](SOURCES.md) with its later rolling updates. [Local checks](test_overlap.py) test the constants and the combinatorics, not those inherited assumptions.

## 1. A different way to handle many open windows

Use the two-source hit in WINDOWS. Call its distinct old labels f,g and its fresh recipient M. Start a window at the first subsequent use of either label as ordinary padding, naming the first reused one f. Close at the next ordinary use of g or earlier without success as in WINDOWS. Select starts and deadlines by public history. Do not count an original hit twice. Use fixed physical labels throughout, with no remapping after deletion. The ordinary recipients are fresh, unqueued, with unchanged Gibbs law. Only pre-tail ordinary attempts in the eligibility windows of CHOICE count as uses. They have at most two padding bits and a comparison miss probability greater than .467.

Keep the WINDOWS likelihood conditions at the start, including no intervening retained examination of M. Require the following auxiliary record conditions.

* In a separate record for any predictably chosen collection of label-disjoint pairs, reveal just the two padding values at each selected start, before its answer. These revelations never affect policy. The exact-to-comparison divergence for this enlarged record is O(log(n+1)), as for the public answers. This holds under the earlier input-conditioning argument if the labels are read from the same latent draw under both laws and the same output kernel is used.
* The start likelihood bound still holds given past revelations, and ordinary fresh zero factors at the start and successful close remain independent of these old labels in the enlarged comparison. For product Gibbs weights with the indicated live flips, fixing other labels preserves the bound if it fixes neither source nor any of the original recipient. The latter recipient has never served as padding before this start, since such a use would examine it. Do not apply the claim to redistributed or privately exposed labels without checking these properties.

Then the exact expectation bound of WINDOWS holds **without any bound on the number of windows open at the same time**. With A_1,P_1 the two start counts and A_2,P_2 the successful closure counts,

$$.639 E[A_2]+.739 E[P_2] ≤ .62725 E[A_1]+.45350 E[P_1]+o(H).$$

The labels need not be disjoint across the full collection. This is an aggregate inequality for selected windows. There is no assertion that a second return is impossible or that all ordinary tests belong to these windows.

## 2. Proof

**One collection with distinct labels.** Put z=.235, u equal to the Gibbs one probability of the original queried wing, and K=(1+u/z)/(1+z). At each start let F,G denote the two conditional zero probabilities just before the private label reveal. By WINDOWS §1, G ≤ K(1−F). Therefore the actual expected number of recorded g zeros is at most K times the expected number of recorded f ones, up to o(H). Apply the divergence chain rule to the bounded statistic 1[g=0]−K·1[f=1] at each such reveal. There are O(H) attempts since n=O(H), so Pinsker and Cauchy–Schwarz give total error O(√(H log(n+1))).

To bound demand, split by current attempt type i. Write m_i for the fresh recipient zero probability. The public record gives expected misses of at least .467 per selected A attempt and .468 per P attempt in aggregate, up to the same sublinear error. In the enlarged record the conditional miss probability is at most m_i times the recorded zero indicator of the required label. Use f at starts and g at successful closures. Apply the chain rule again to the observed answers and divide each type by its own m_i. The resulting zero demands exceed .639 and .739 respectively, up to aggregate sublinear error. These transfers are separate. They do not assume that conditioning on a future selection preserves a posterior.

Each successful g zero is among the recorded g zeros. Each f zero consumes one slot that cannot be a recorded f one. Thus, suppressing expectations and sublinear terms, the right side is bounded by K(.361 A_1+.261 P_1), giving the displayed constants. A simultaneous start and close can use the same observed answer in two estimates. There are at most two starts and two successful closes per attempt, because for each participating bit only its immediately preceding ordinary use can originate such a window. Bounded multiplicities suffice in both transfers.

**Reusing labels.** Fix an integer r. At each original double-padding attempt, count the prior ordinary uses of each padding label. Temporarily omit that origin if either count is at least r. Otherwise assign its label pair before the answer to the first color unused at both ends. Each end has at most r−1 earlier colors, so 2r−1 colors suffice, even for repeated pairs. Colors need never be recycled. Each color has disjoint labels and gets its own auxiliary record. For fixed r the summed error is still o(H).

Let N_j count ordinary padding incidences with at least j prior ordinary uses of the same label. N_0 is O(H). Pathwise, an incidence counted by N_{j+1} needs a distinct preceding incidence counted by N_j whose test hit, since a miss deletes the label. The public answer transfer with multiplicity at most two gives

$$E[N_{j+1}] ≤ .533 E[N_j]+o(H).$$

For fixed r this leaves at most O(.533^r H)+o(H) expected omitted origins. Each supplies at most one window. Divide by H, take the upper limit in H first, then let r grow. No uniformity of the transfer constants in r is needed. This replaces the occupancy hypothesis with the auxiliary record hypotheses above. A long interval with many *different* labels costs no extra colors merely because the intervals overlap in time.

## 3. The no-crossing branch has credit left over

Independently use the experiment and 3.2H raw stop of WINDOWS §§3–4. Consider only the terminal branch that avoids the early stop. Write L for its RECOVERY loss and

$$D_+ = .088b+.17A+.18E+.10p+.03w$$

for the five positive terms of SOURCES §4, using the rolling counts there. This notation is local, unrelated to the count deviation D. Before discarding these terms their contribution is D_+−.037HI, with I=1 when neither correction nor the permanent switch occurred. Assume those margins are retained through the substitutions of SETTLEMENT, QUEUE and SHIELD. In particular the coarse X bound is used for the no-crossing stock calculation only, not as a second charge to the entropy inequality.

On I=1 the available stock actually forces **D_+ > .0727H** for sufficiently large H. Here is the joint count. Write T=H+2w. Then q+J ≤ T, v+A+M ≤ T. Endpoint conservation gives u+2c ≤ 2T+2R by QUEUE. Substitution of the coarse X bound into the free-stock inequality of WINDOWS gives

$$3d+2 ≤ 25.278H+28.6585R+4b+.4725A+17.655E+12.5p+50.7w+o(H).$$

Indeed the coefficients of c and u are 1+10.5(.667)=8.0035 and 1+10.5(.223)=3.3415. Together their contribution is at most 8.0035(T+R). Paying a full independent maximum for each would count the same endpoint supply twice. The coefficient collected on T is 10.5(.396+.502)+2+8.0035=19.4325. The direct contribution of w is 10.5(.27)+9 before adding twice the T coefficient.

The last five terms are at most 1690 D_+, tight in this price comparison for w. Since 3d ≥ 240H and R ≤ 3.2H+O(1), the lower coefficient for D_+/H is (240−25.278−28.6585·3.2)/1690, above .07278 before sublinear errors. This gives the following two bounds.

* Always retain at least .49 D_+ on this terminal branch. For I=0 retain the full amount.
* For I=1 retain at least .0356H, even without knowing the five separate counts. Use the better of these two allowances, never their sum.

For example on I=1, L ≤ .03565H still gives gB ≥ .0002342H using the .00029H term of WINDOWS. This is a criterion on **net loss** under the stated hypotheses. It is not a bound on the frequency of such histories. It does not address the 3.2H early stop, or guarantee the same fixed extra credit on I=0. The price comparison by itself cannot exclude large net losses.
