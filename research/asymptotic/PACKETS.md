# First-touch labeling for simultaneous positive triples

Unreviewed proof draft. We give a lower bound on a fixed-count family of disjoint positive triples with **unrestricted adaptive OR queries**, then use it to rule out a long prefix from [REPLAY](../../REPLAY.md). It does not establish Hu–Hwang–Wang for general trees.

## 1. Result

Let $L(h,d)$ be the minimum height on $h$ disjoint triples known positive, with exactly $d$ defectives and no other items. Define
$$
s=.585,\quad w=.179,\quad z=.2,\quad
\mu=1+sw+2(1-s)z=1.270715.
$$
For $h\ge1000$ and $|d-\mu h|\le1$, the proposed finite bound is
$$
L(h,d)\ge (2\mu+.0003948)h-4\sqrt{6h}-6\log_2(h+1)-67. \tag{1}
$$
In particular $L(h,d)>2d$ for $h\ge10^9$ in this window. The large explicit threshold is sufficient only. The slope is small. It is important that $h$ is chosen near $d/1.270715$, not the different ratio $61d/75$ used in the counting barrier.

Write $H_2$ for binary entropy, $f=1-H_2$ and $B(w)=1-\log_2(1+2^{-w})=\min_y[f(y)+wy]$. The main point is to choose the **order of labels within a triple only when it first matters**. Giving the first queried member a special role is compatible with the total count.

## 2. A fixed type with deferred labels

A packet is an ordered triple of bits. In the comparison distribution $Q$, the first bit is zero with probability $s$. In this case the last two bits are $11$ with probability $w$, and $10,01$ equally otherwise. When the first bit is one, the last two bits are independent Bernoulli($z$). Its seven masses, in order $100,010,001,110,101,011,111$, are
$$
.2656,\quad .2401425,\quad .2401425,\quad .0664,\quad .0664,\quad .104715,\quad .0166.
$$
Their mean weight is $\mu$. The packet entropy is
$$H_Q=H_2(s)+s[H_2(w)+1-w]+2(1-s)H_2(z)=2.4550992303\ldots.$$
Thus $H_Q+B(w)-2\mu=.0003948681\ldots$.

Take integer counts by rounding each expected count except $011,100$ to the nearest integer. Set the count of $011$ so the number of doubles plus twice the number of triples is $d-h$, then fill the remaining slots with $100$. The errors for these last two counts are at most 3 and 2.5 respectively. All counts are positive and total absolute error is at most 8. Draw a uniform permutation of this multiset of $h$ packets. Write $P$ for the resulting law, with label assignment below. The type entropy estimate gives
$$
H(P)\ge hH_Q-48-6\log_2(h+1).
$$
Indeed each mass stays above .013 and the absolute entropy summand derivative is below 6 on the relevant interval. The multinomial coefficient is at least $2^{hH(\mathrm{type})}/(h+1)^6$, since under the type probabilities the prescribed counts are a most likely type and there are at most $(h+1)^6$ types.

Whenever a fresh marked triple is examined take the next packet and assign its first bit to a deterministically chosen queried member. Assign the other bits in a fixed order. Do this in a deterministic order for simultaneous groups and complete any still unassigned triples in canonical order at termination. The process in §3 uses only earlier observations for its choices. Unexamined marks never influence an earlier observation, including on a privately settled hit. Given the final labeled assignment, replay the deterministic process, including projections, to recover the entire packet sequence. Thus this assignment map is injective, preserving the entropy and the count. The minimum heights always refer to the full restricted exact family, never just the support of the chosen type.

## 3. Height and entropy bookkeeping

Use a first query of a minimum-height tree on the current family. When an observation leads to a restricted family, choose an optimal continuation there, breaking ties deterministically. Let $k$ be the number of as yet unexamined marked triples touched.

- At $k=0$ take the real query. One unit of height pays its binary entropy.
- At $1\le k\le3$ take the real query and unmark those triples. If each is touched in just one member and the answer is negative, contract all $k$ isolated positive pairs by [DRAFT §1](DRAFT.md). Project each to its double indicator, retaining one spare. Each contraction gains one unit of height, and entropy drops by at most the probability of a single defective in that pair, since only a single has two orientations. For several pairs use the sum of these bounds. If no goods remain, omit the contractions and allow a total loss of at most three units. This exception can occur only once since the family is then a singleton.
- At $k\ge4$ choose one queried member in each of four such triples. Observe only the OR of these four bits and unmark those four. A hit implies the real hit and reduces minimum height by at least one. A miss restricts the old family, reducing height by at least zero. **Re-optimize immediately on either restricted family.** There is no need to finish evaluating the old query on a miss. The other marks are genuinely isolated in these new families. Do not contract on this step.

This process terminates since each step either decreases height or consumes marks without increasing height. It is a lower-bound comparison of decision problems, not a new test available to the actual tester. In particular we never treat a pair as isolated merely because an unrecorded part of a real test went unexamined in a fixed tree.

Subtracting entropy loss from height decrease and telescoping gives the following expected payments in addition to initial entropy. For real queries it is at least $f(y)$ plus the expected number of doubles on a contracting miss, where $y$ is the conditional miss probability. For the four-member private query it is at least $f(y)-y$, because only a hit earns a unit. The three-unit exception above is charged separately.

## 4. Local comparisons

First replace the next $k$ packets (four on a private step) by independent copies of $Q$, keeping the conditional distribution of the already assigned data unchanged. Use a bar for the resulting comparison law. We exhibit a supporting tangent of the entropy deficit at each step. The resulting affine payment is the expectation of a statistic of range length at most 4, including any double credit. This permits transfer to the actual law even when the query has arbitrary padding among old items.

1. One member per triple, $k=1,2,3$. Under the comparison the expected double credit is $kw\bar y$, since the queried zeros leave independent positive pairs. For $k=1$ take the tangent at $1/(1+2^w)$, giving comparison payment $B(w)$. For $k=2,3$ take the tangent at $s^k$. Since $\bar y\le s^k$ and $f'(s^k)+kw<0$, the payment is at least $f(s^k)+kws^k>kB(w)$. The statistic apart from a constant is zero on a hit and the tangent slope plus the number of doubles on a miss. Its range length is at most 4.
2. Some triple touched at least twice, $k\le3$. Then $\bar y\le b_k=s^k(1-w)/2$. The tangent at $b_k$ has negative slope of magnitude below 4. Its comparison payment is at least $f(b_k)>kB(w)$ without any contraction.
3. Four-member private query. Here $\bar y=s^4$. The tangent of $f(y)-y$ there has slope of magnitude below 4 and $f(s^4)-s^4>4B(w)$.

The inequalities follow by direct substitution. [test_packets.py](test_packets.py) checks the constants, including the slope bounds. Tangents are taken before averaging. Convexity gives a lower bound at the actual miss probability.

## 5. Finite transfer and terminal marks

For each slot after $i$ packets have been exposed let $\delta_i$ be the total variation distance from $Q$ of the next packet law given the entire exposed sequence. The remaining multiset is sampled without replacement. For a symbol of type probability $u$ the variance of its remaining fraction is $u(1-u)i/[(h-1)(h-i)]$. Summing the mean absolute deviations and using Cauchy–Schwarz over seven symbols gives
$$
\mathbb E\delta_i\le 4/h+\tfrac12\sqrt{6/(h-i)},\qquad
\sum_{i=0}^{h-1}\mathbb E\delta_i\le4+\sqrt{6h}.
$$
The first term allows for rounding. At a selected step first condition on the already exposed packets, even though those data are not supplied to the tester. Sequentially replacing the new packets by independent draws costs in total variation at most the conditional sum of their expected $\delta_i$ by the chain rule for coupling. Equivalently telescope the hybrids with an actual prefix and an independent suffix. Average back over the exposed sequences at the common history. Selection and block length are determined before those slots are drawn. Thus the expected loss of the tangent statistics sums to at most four times the slot budget, with no factor for the number of intervening queries.

At a terminal singleton every still untouched triple must be $111$ by symmetry in the full family. The next such packet is certain even conditional on all earlier exposed data. Hence $\delta_i\ge1-.0166$ for each such slot. Its unused $B(w)$ credit fits in the same $4\delta_i$ allowance. These slots are disjoint from the ones already charged.

Combining §§2–5 gives (1), with $67=48+16+3$. For the displayed sufficient threshold compare $.0003948h$ with $4\sqrt{6h}+6\log_2(h+1)+69$ at $10^9$ and divide by $h$ to see monotonicity thereafter.

## 6. Consequences for the long disjoint prefix

Take $N=3d+2$ and budget $3d-1$. On a prefix of $d$ disjoint triples choose $h$ nearest to $d/\mu$ hits and the rest misses, fixing the two outside items good. The residual has budget $2d-1$, impossible by (1) for sufficiently large $d$. The same calculation at $3d$ also excludes budget $3d-2$. This is an adversarial choice of a count layer, not a uniform additive bonus for all layers.

More generally take $t=\lceil .992d\rceil$ disjoint triple queries and $F=3d+2-3t$. Fix the number of outside defectives at the nearest integer $r$ to $F/5$ and choose $h$ nearest to $(d-r)/\mu$. Use the type for $h$ triples with $d-r$ defectives and an independent uniform size-$r$ layer on the outside items. The same proof adds $\log_2\binom{F}{r}$ in initial entropy. The entire outside assignment can be drawn before the first packet, independently. This proves a total lower bound
$$
t+2d+.0003948h+F\log_2(5/4)-o(d)>3d
$$
for this branch including the prefix, by Stirling and $h/d\to .9952/\mu$. In fact the leading excess exceeds $.000035d$. The condition on the prefix need only hold on the chosen path with the first $h$ answers positive, then misses. These answers are jointly feasible and already avoid the pair switch of REPLAY §6 since $3h>2t$. Hence the counting counterpolicy in REPLAY is ruled out as a complete solution, even permitting arbitrary adaptive behavior afterwards.

## 7. A residual estimate with four-sets

We will also use $b$ disjoint positive four-sets and $h$ disjoint positive triples, with no free items and
$$k=\mu h+4b/3+O(1),\qquad h+b\longrightarrow\infty.$$
Give each four-set a uniformly placed singleton with probability $2/3$ and a uniformly placed double with probability $1/3$. The entropy is $H_4=H_2(1/3)+4/3+(\log_2 6)/3$, with $H_4-8/3>.11+1/3$. Then
$$
L\ge 2k+.0003948h+(.11+1/3)b-o(h+b).
$$
Use an integer number of double four-sets near $b/3$, choosing those sets and the orientations uniformly. Independently use §2 on the triple layer. Round both totals and adjust the larger population by a bounded number of defectives to reach $k$. The errors in the type estimates stay bounded apart from logarithmic and square-root terms. If one population stays bounded it can instead be fixed at an admissible count nearest its mean with bounded loss. All four-set data can be drawn first. There is no restriction on which queries can subsequently mix these populations. The selected prior may have zeros since the minimax reductions continue on the full families.
