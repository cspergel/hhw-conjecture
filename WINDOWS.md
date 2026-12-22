# Two padding positions and the rolling cutoff

**Unreviewed research draft.** Sections 1–2 assume the public comparison and divergence hypotheses of [RECOVERY](RECOVERY.md) and [TRANSFER](TRANSFER.md). Sections 3–4 are a separate conditional extension of the rolling argument. Neither proves an asymptotic ratio. [Rational checks](test_windows.py) cover the arithmetic.

## 1. Two sources cannot both be eligible at the same history

Consider an ordinary wing attempt using exactly two old live padding positions f and g. Its fresh recipient has clauses xab and xy and the tested wing is a. Take a hit. Look later, before either padding position next feeds an ordinary attempt. Allow arbitrary observations of other items, even f and g. Require that there has been no retained examination of the recipient since the hit and that both sources still have the Gibbs upward flip factor z=.235, preserving other observations. Use the unchanged weight representation in RECOVERY §1 for **both** sources. This excludes, for example, kernels satisfying only the weaker global flip bound. The claim is about the public comparison law, not exact conditional probabilities.

Write p_ij for the current probability of f=i, g=j and u for the original probability that a is one. Here u is approximately .269276. Conditional on the rest of the configuration, except these two bits and the untouched recipient, the original hit supplies likelihood u on 00 and one otherwise. Subsequent public OR constraints can only improve the relative mass of upward flips. Thus

$$p_{10} ≥ (z/u)p_{00},\qquad p_{11} ≥ z p_{10}.$$

In particular, writing F and G for the zero marginals of f and g,

$$G=p_{00}+p_{10} ≤ (1+u/z)p_{10} ≤ (1+u/z)(1-F)/(1+z).$$

This asymmetric bound is attained for independent free labels immediately after the hit. Both then have zero marginal .634708 approximately, just outside the ordinary windows. If f now feeds an A attempt, F exceeds .639, so G is below .62725. If f feeds P, F exceeds .739, so G is below .45350. In either case g cannot also be eligible at that instant. The letters f,g may be exchanged after reading the public history. No inference of posterior independence is needed.

## 2. Separate times, with later examinations allowed

At the first eligible ordinary reuse of either bit as padding, say f, if §1 applies, start a window immediately **before** its answer. Track g to its first later ordinary use as padding, or to a public deadline, whichever comes first. End without success if g ceases to be a live label. Require a fixed latent value of g under the comparison up to any counted reuse. Other positions, including the original recipient, may now be examined. Require the selection and stopping rules to depend only on public history, and eligibility to be judged under the comparison law.

Give the window score .639 for a second use through A, .739 through P and zero if no such use occurs. The conditional expected score at the start under the comparison is bounded by G. Indeed the conditional probability of g being zero is a bounded martingale, stopped before seeing the second answer. It dominates the score at that time. In particular the conditional comparison probability of a second use is below .982 after A and .710 after P.

Here is one version transferring the estimate to the exact experiment. Predictably accept at most O(H) windows pathwise with at most h simultaneously open, where h log(n+1)=o(H). Assign each accepted start to the first free slot and close a window before opening a new one at the same query. Unaccepted windows contribute nothing to these counts. Let A_1,P_1 count starts by type and A_2,P_2 successes by second type. Then in exact expectations

$$.639\,\mathbb E A_2+.739\,\mathbb E P_2
≤ .62725\,\mathbb E A_1+.45350\,\mathbb E P_1+o(H).$$

For one slot the stopped public segments from start through the history deciding closure are disjoint. By the chain rule the sum of their expected conditional divergences is at most the public transcript divergence, O(log(n+1)). This follows also by summing one-answer divergences with the predictable indicator that the slot is active. At each start use Pinsker for the bounded score, a function of that segment given its start. Cauchy–Schwarz over slots and starts gives total error O(√(H h log(n+1))). This does not use the exact posterior in the eligibility cutoff. A fixed cap on the number of starts per test and a deadline of √H tests give one simple application. For arbitrarily long windows the simultaneous occupancy condition still matters. Counts concern selected windows, not necessarily distinct later tests.

**Why one cannot simply forbid two returns.** Take independent free f,g at odds .235. Their joint mask on a fresh wing gives miss probability .47909. After a hit also observe a hit on g together with an independent fair bit h. Now F=(u/2+z)/(u/2+z+z²+z/2), so f alone can pad a second wing at miss probability .49801. Take that hit, then confirm h and the original wing each positive by singleton observations. All constraints on g are redundant and it can pad a fresh pendant at miss probability .51269. This is a local comparison example, not a claim about the rolling policy producing the initial labels.

## 3. A reverse bound for the fallback price

Keep H=floor(d/80) and the rules of [QUEUE](QUEUE.md), [SHIELD](SHIELD.md) and RECOVERY, changing only the raw fallback stop from H/10 to **3.2H**. All counts below refer to this experiment. Define L on any prefix by RECOVERY §3, taking the smaller of its two entire W column sums and adding .270V+.156Y+.430O. Under the earlier rolling hypotheses, either the new stop occurs with L greater than .019H for large H, or the terminal inequality with L is available. In particular the old early-stop alternative is not needed for the conclusion

$$L ≤ .0000558H\quad\Longrightarrow\quad gB ≥ .0002342H,\qquad g=.00403,$$

and hence the expected exception bound in RECOVERY §3. These B and g symbols follow SHIELD and are unrelated to the padding bit g of §§1–2. No upper bound of this size on the actual L has been established.

To see why large R forces a large L, write S_1 for the number of singleton **miss rows of W**. Each consumes an M lineage. After balancing entry singleton noncenters use the separate BRIDGE cycle before W. Earlier there are at most H lineages ever born, so S_1 ≤ H. The wing-plus-free miss is not subject to this argument.

Reprice each W row using

$$-ΔU+.268705a_i+.00030(2.616)+.44ΔD,$$

where a_i counts newly dangling endpoints. This is above .156 for every row except the singleton miss, where it is above −.324. Each of the rounded RECOVERY columns bounds its own unrounded total from above. Changing its multiplier to .44 changes that unrounded total by less than one, since the sum of W increments of D is the counter in [0,4/3). Thus both columns separately give

$$L ≥ .156R-.480S_1-1 ≥ .156R-.480H-1.$$

At R ≥ 3.2H the last expression is at least .0192H−1. No rowwise minimum of the two columns is used.

## 4. Room for the later stop

This rechecks the occurrences of the old numerical stop in [BRIDGE §§2–6](BRIDGE.md), [SOURCES §4](SOURCES.md) and QUEUE §3. It assumes their local move identities, coupling, stock and entropy charges. All bounds allow O(1) overshoot and sufficiently large H.

**Initialization and correction.** Until balancing, the lineage bounds give at most H vertices or other lineages together, 3H links and 6H occupied positions. Cleanup c ≤ H+R and E ≤ 3H as before. For prospective removed defectives r, free correction pair hits P, small free misses m and correction singleton misses S, use

$$r ≤ H+P+E+R+3H+c,\qquad m+S ≤ 5H+P+2R,\qquad m ≤ 5H+2R.$$

The second estimate drops E from the first by the comparison identity. The third is taken at the end of startup before P begins. During positive-D correction, 3D ≤ 10H+4R−P+O(1), giving P ≤ 23H and r ≤ 38H including the last step. These estimates can be applied up to first equality in the comparison argument, which needs r below d, at most 2r goods removed and room for the occupied positions. All fit since d ≥ 80H. Without correction P=0 gives r ≤ 15H.

**Initial distance to the count stop.** Without correction, k ≥ d−15H and at most 6H occupied positions contribute to the mean, so k−6H−(3d+2)/5 exceeds 20. With correction use the crossing D=O(1), not a bound that subtracts all original free bits from d−38H. There are at least 3d+2−3r−6H free bits F. The BRIDGE identity gives

$$Z_* ≥ 2F/15 + D - .502v - .223u,$$

where v ≤ H and the dangling endpoint count u ≤ 3H here. This too exceeds 20. The later feasibility argument uses local increments and the same bounded counters, independent of the stop ratio.

**No crossing.** In the remaining difficult case of SOURCES §4, in units of H use b < .43, E < .21, p < .38, w < 1.24 for the four-sets, favorable moves and two optional cycles. As in QUEUE, q+J and v+A+M are each below 3.5, u ≤ 10.5 and c ≤ 3.5+3.2. The coarse X/H is bounded by

$$.271+.045(3.5)+1.11(.21+3.2)+.396(3.5)+.667(6.7)+.502(3.5)+.223(10.5)+.38+.27(1.24)+o(1)<15.$$

The free-stock bound of QUEUE, allowing two M removals per W, would imply

$$(3d+2)/H ≤ 10.5(15)+10.5+3+4(.43+.21+3.2+2(1.24))
+2(3.5+.21+2(3.2)+.38)+6.7+3.2+1.24+o(1)<229,$$

contradicting 3d/H ≥ 240. All other uses of R in the terminal charge remain linear. The later stop therefore leaves a genuine unresolved alternative of high **net losses**, even though many raw fallbacks can now be accommodated.
