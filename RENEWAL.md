# Counting positive and negative attempts together

Unreviewed extension of [FOREST](FOREST.md). All claims concern its auxiliary comparison policy and are conditional on the previous lemmas. We change only the counting argument. This is not an asymptotic proof.

## 1. Why keep the type of a test?

A pre-tail eligible attempt has one fresh recipient queried at a wing (type A) or pendant (type P). Count all attempts before later center payments, including queue discharges. Ordinary means nonqueued. Write $p$ for comparison miss probability. For ordinary attempts
$$
.467<p_A<.532,\qquad .468<p_P<.530.
$$
An eligible discharge has probability above .358. These are public comparison probabilities before the answer.

Here is a local illustration. Immediately after an ordinary hit with recipient bit i and prior miss probability p, use its other wing b as the only mask for a new recipient of the opposite type j. With $m(S)$ the Gibbs probability that all bits in S are zero, the new miss probability is
$$m(j)\frac{m(b)-p\,m(b,i)/m(i)}{1-p}.$$
This follows by subtracting the mass on the original miss. The function is fractional linear. At both endpoints of each source interval it lies strictly between .468 and .484. Thus the local probabilities alone allow alternating near-balanced hits for arbitrarily many rounds. This example assumes the indicated fresh availability and no intervening evidence. It does not establish optimality or an actual counterexample. A long sequence of hits on this particular path becomes unlikely.

The count below includes both kinds of answer, rather than treating each positive birth as an unrestricted outside source.

## 2. A predictable assignment

Process attempts in order. Choose at most one parent per attempt from its actual padding positions, before the answer. Use the first applicable rule and fixed tie breaking. A parent is always an earlier **ordinary** attempt. Discharges can be children but never parents.

1. **Hit parent.** If a padding position is from an ordinary hit block that has not previously been assigned a child, use that parent. An A hit can supply either type. A P hit can supply only an A child under this rule. Allow the assignment even after other intervening observations.
2. **Free descendant.** For an A child only, use a padding bit that was a tracked clean free bit after an ordinary miss and subsequently lost its clean status on a hit. This includes a free survivor of a wedge leaf miss. Use its original birth attempt as parent. Require an actual live unprotected bit, not a projected spare. Allow repeated assignments of this bit until it disappears.
3. Count the attempt as an exception if neither applies. Let E be the number of exceptions.

Maintain the original selected-source accounting for FOREST separately. These edges need not coincide with the FOREST edges. They give an acyclic graph because all parents precede their children. The choice is public and does not require knowing whether the child answers positively.

Let A and P also denote counts, $J=A+1.354P$, and Q the number of queue discharges. The proposed bound is
$$
1.354\,\mathbb E E\ \ge\ .007\,\mathbb E(J-J_q)+.623\,\mathbb E Q-o(H).
$$
Here $J_q$ denotes the weight of queue discharges. In fact the proof gives a discharge coefficient above .623, namely $1-.176/.467$. In the low-fallback case $R\le .0001H$, this forces
$$\mathbb E E>.00030H+.46\,\mathbb E Q$$
for sufficiently large H. Here $J\ge B-O(1)$ in expectation and $B\ge .0002342H/.00403$. J is local notation, unrelated to the rolling removal count.

## 3. Price of repeated assignments

Let F count the free bits entering the tracked clean state, counting a bit once, and let D count the type-A children assigned by rule 2. Write $A_-,P_-$ for ordinary misses. P misses create two free bits. A misses create a wedge. At most one free survivor can leave each wedge. For this to happen its first retained examination must miss one leaf. The public miss cap is the leaf marginal, below .702. A skipped private subquery does not count. Thus
$$\mathbb E F\le .702\,\mathbb E A_-+2\,\mathbb E P_-+o(H).$$

A bit can supply repeated attempts, but only one selected miss under rule 2. The bit must then have been zero when it lost its clean status. With $s=1/1.235$, the expected indicator of zero and hit at that examination is $s-p$. A low-probability examination with $p\le .425$ protects the bit on a hit under FOREST, except for the separate discharge handling. Clean-only and large-contact protections can only help. On the regular unprotected branches $s-p<.385$. A discharge that touches such a free bit has $s-p<.452$, and at most one such bit is touched per discharge. Thus the expected number of available zero bits is bounded by $.385\,\mathbb E F+.067\,\mathbb E Q+o(H)$.

On the demand side, the expected number of selected misses under rule 2 is at least $.467\,\mathbb E D-.109\,\mathbb E Q-o(H)$, allowing the lower bound .358 for discharges. Consequently
$$
\mathbb E D\le v\,\mathbb E F+\frac{.176}{.467}\mathbb E Q+o(H),
\qquad v=.385/.467 .
$$
Both occurrences of Q are upper allowances. A discharge need not touch a clean bit or be assigned by rule 2. No inference is made conditional on eventual selection as a source.

## 4. Combining the two answers

Set $t=1.354$. For each ordinary A attempt the hit can supply at most t total child weight under rule 1. On a miss, the free-bit estimate supplies at most $.702v$ in the aggregate. For ordinary P the corresponding numbers are 1 and $2v$. Use the actual counts on each branch and then transfer the public affine statistics. The required comparisons are
$$
(1-.467)t+.467(.702)v<.993,\qquad
1-.530+.530(2v)<.993t .
$$
The first expression is decreasing in miss probability, the second increasing. These are bounds on sums in expectation, not conditional guarantees after revealing a future child.

If $J_q$ is the weight of discharges, the expected weight of children of either kind is at most
$$.993\,\mathbb E(J-J_q)+(.176/.467)\mathbb E Q+o(H).$$
All other attempts are exceptions, with weight at most t each. Since $J_q\ge Q$, subtracting gives a coefficient **$.993-.176/.467$** for Q when using J, or **$1-.176/.467$** when using the ordinary weight $J-J_q$. For the low-fallback conclusion use the latter, since $J-J_q\ge B-O(1)$ in expectation.

The comparison transfers are the ones in FOREST. The selected branch and source identities are predictable. The zero-and-hit statistic can be exposed at retirement in a separate deferred record. The bit has mean zero-indicator s before that exposure and an actual miss forces zero. The public record is used for the miss rate. Distinct selected misses remove distinct physical positions. No independence across generations or across different padding positions is needed.

## 5. A stronger bound when each free bit is assigned only once

Run a second count on the same observations, this time disallowing rule 2 reuse. Let $E_1$ be its exceptions. To be assigned once a free bit must first have lost its clean status on an unprotected hit. This happens with probability at most $.642$ at its examination, including discharge steps. Use $v=.642$ with no separate Q penalty, and $t=1.30$. The two comparisons of section 4 now pass with .904 replacing .993. Hence
$$1.30\,\mathbb E E_1\ge .096\,\mathbb E(A+1.30P)+.904\,\mathbb E Q-o(H).$$
In particular $\mathbb E E_1>.00429H$ in the same low-fallback regime. This count and the repeated-use count have different assignment policies.

## 6. What an exception needs

For any ordinary attempt each selected mask bit must have public zero probability exceeding $.467/m(a)>.639$ for a wing recipient or $.468/m(y)>.739$ for a pendant recipient. These comparisons concern the unchanged fresh input, so they apply to the hypothetical eligibility check before a discharge as well.

* A prior ordinary hit block can escape rule 1 because it has already supplied a child, or because it is a P hit facing another P. In the latter case it must have been reexamined. Before the next touch, conditioning on all other blocks makes its law either the original Gibbs law or that law with y forced positive. All four zero marginals in either case are below .739.
* A previously clean free bit that lost its status on an unprotected hit has immediate public zero probability $(s-p)/(1-p)<.705$ since $p>.358$. If used for P later, its marginal must have risen. For A, rule 2 already allows repeated use.
* For an ordinary miss whose wedge first lost its clean status on an unprotected hit, the center could not have been queried since that gives the low-miss protection. Write l for the leaf marginal. Immediately after the hit a queried leaf has zero probability $(l-p)/(1-p)<.482$, an unqueried leaf at most $(l-sp)/(1-p)<.622$, and the center at most $\Pr(x=0)/(1-l)<.45$. Here $p\ge .425$ and a wedge cannot participate as clean padding in a discharge. A later ordinary eligible use requires an increase in the relevant marginal. These calculations apply before subsequent information, which can come through other positions.
* A position outside the ordinary-attempt population, including a former discharge, is a separate source.

Thus alternating fresh hits and repeated wing use of the free descendants cannot account for every attempt. The proof still lacks an upper bound on reused hit blocks, posterior increases and sources from other modes. It also leaves high rolling fallback open. [Local checks](test_renewal.py) verify arithmetic and probability thresholds only.
