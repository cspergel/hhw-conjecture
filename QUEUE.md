# Balancing wing losses and assigning prepaid patterns on demand

Exploratory draft conditional on [SETTLEMENT](SETTLEMENT.md) and its predecessors. This is a new comparison policy. Its attempt counts cannot be combined with those of earlier policies.

## 1. Claim and scope

Use the same rolling stop $R=V+Y+W+O\ge H/10$. Otherwise the proposed bound is
$$
.285V+.141Y+.583W+.430O+g(B-4C)_+
\ge .00029H+.012v+.045q+.040J+S ,
$$
with $g=.00403$ and S the SETTLEMENT surpluses. The W coefficient is an aggregate allowance. An individual move may cost more. The B attempts left before the final bounded tail can occur only when every previously prepaid extra M pattern has already been assigned.

For $R\le .0001H$ some realization of this experiment has more than $.00536H$ disjoint eligible misses for sufficiently large H, even without counting the prepaid attempts. Neither this number nor the earlier ones are counts on a fixed optimal tree.

## 2. A second rolling counter

Keep the earlier nonfallback rules, in particular the singleton M cycle during balancing. Among residual choices take an available O or Y before a wing fallback. Thus a remaining W query meets one or more M wings, possibly free items and at most one private vertex position. Two positions on one M would already have used the same-side or triangle rule. Other occupied items either had an earlier rule or permit O or Y.

Start $b=0$ (a separate variable from the four-set count). Put $h_0=8/3-\eta$ and $e_0=\eta-\mu-1/3$. On each W add its actual change in D to b. Do not also advance the SETTLEMENT counter on these steps.

If $b\ge h_0$, apply the old W move, fixing one queried wing defective and contracting its isolated xy. Otherwise use the first applicable row below. A miss here always specifies the **whole** query. A hit on a chosen pair leaves other padding unrestricted.

| Move | Change in U | Change in D | New dangling endpoints |
|---|---:|---:|---:|
| Old W | $-2/3$ | $-h_0$ | 0 |
| Only one wing, miss and fix its center | $1/3$ | $\eta-5/3$ | 0 |
| Only one wing and one free item, miss both and fix the center | 0 | $\eta-4/3$ | 0 |
| Only two wings on distinct M blocks, miss both and fix both centers | $-1/3$ | $2\eta-10/3$ | 0 |
| Wing with a private vertex position, link them | 0 | $e_0$ | 1 |
| Wing with a free position, link them | 0 | $e_0$ | 2 |
| Wings on two distinct M blocks, link them | 0 | $2e_0$ | 2 |

In each link move reinterpret every selected M as a triple xab with dangling link xy. Its center is already a port but the queried wing is private. Add the new link between the selected queried positions. The old xy contributes one outside endpoint per converted M. A free partner contributes another, while reducing the free count by one. Thus one conversion gives changes $(\Delta P_*,\Delta t,\Delta l,\Delta M)=(1,1,2,-1)$ and two give $(2,2,3,-2)$. No link overlaps another on an item.

Every increasing step adds at most $\eta-4/3$. Therefore $0\le b<h_0+\eta-4/3=4/3$. In particular the cumulative D change of **all W steps in any interval** has absolute value at most $4/3$. Do not separately charge their full negative D changes in X. This observation also applies when the interval begins at correction or at the permanent switch.

## 3. Checking the rolling reduction

**Initialization.** For a miss row the prospective r of BRIDGE is unchanged. The contribution to $T+j-2r$ is one and at most two goods are removed. Include one count per such row on the right of the initialization identity and two in the goods upper bound. For each link row the change of $T+j-2r$ is zero. If one M becomes a vertex, the matching size increases by at most two (two added link nodes). For two M blocks the new component has matching size two. Consequently r cannot fall. Old W is unchanged. The first-equality argument still works. The new miss rows are W, not E or L.

The lineages converted to vertices were already present. Thus $t+A+M\le G$ in initialization, and the bounds on q, J, l and active size persist. In the upper estimate for r, the increases in removed defectives on the new miss rows consume existing lineages, and new links are counted in l. Endpoint conservation now reads
$$u+2c+Y\le 2q+J+V+\sum_{W} a_i,$$
where $a_i$ is the last column. This still gives $c\le H+R$ before balancing. The extra counter costs only a bounded excursion in the correction estimates and in $U-D/2$.

**Feasibility and crossing.** Each new restriction is feasible with the same local slack as BRIDGE. In particular the two-wing miss replaces two isolated M minima with two centers, leaving four free positions. A new positive pair can be satisfied by adding at most one defective. Only boundedly many clauses change, so the network mean argument still applies. After the permanent switch, the earlier bound on D increases by at most $4/3$. Explicitly
$$1+2+.09+1.19+(1+e_0)+4/3<8.$$
The possible bounded change in X can be absorbed into its constant. Up to the switch the cumulative W excursion from the start is bounded by the same amount.

**Stock.** Each W consumes at most two M blocks. Replace R by $R+W$ in the upper bound on ordinary-to-M creations of SETTLEMENT section 2. The bound on $K+L$ gains at most $.308W$. The stock allowance per W is therefore at most $s=.00030(2.616)$. The other fallback allowances stay as before. In the no-crossing estimate use the former coarse X (in particular $1.11R$ still overestimates the nonconstant fallback contribution). The bounds $q+J,v+A+M<3.5H$, $c<3.6H$ and $u<10.5H$ persist. All new W rows have nonnegative change in $P_*$. Allow $2R$ instead of R in the bound for ordinary-to-M creations, so the last free-stock estimate becomes at most
$$
[10.5(10)+10.5+3+4(.43+.31+2.48)+2(3.5+.41+.38)+3.6+.1+1.24]H <240H.
$$

**Amortization.** Write $b_e=.283705$ for the endpoint allowance. For each row, with changes U and D as tabulated, the local inequality is
$$
-\Delta U+b_e a_i+s+.087\Delta D < .583 .
$$
Summing drops the final nonnegative $.087b$. This is the only place the new price .087 is used. Neither the count-shift estimate nor the endpoint budget can charge these changes a second time. This proves the stated replacement in the rolling ledger.

## 4. Assigning extra M patterns only when needed

In the ten-M and seven-M rows of SETTLEMENT, draw the entire ordered joint pattern at the birth step exactly as before. Assign the first two labels to the queried M blocks. Put the remaining eight or five labels into an ordered queue **without naming physical blocks yet**. These extra patterns have earned g already. Their values are visible in the label analysis only. The free-item rows are unchanged.

Maintain the identity
$$
\#\text{untouched physical M blocks}
=\#\text{unconsumed ordinary M input slots}+\#\text{queued patterns}.
$$
Here "ordinary M input" means the original Gibbs M law, distinct from ordinary triples. Above a cutoff of ten unconsumed M input slots, treat all untouched physical M blocks as prospective fresh candidates. Apply the original candidate-selection rules, including private subqueries. Use new input slots for retained contacts, except for this override:

* On a single prospective sparse attempt meeting SETTLEMENT's eligibility tests before any later return, if the queue is nonempty, give that physical block the oldest queued pattern. Choose this before the answer and without inspecting the pattern. Use the real test. Count one discharge, do not charge g again, and give no return mark. All its positions become unprotected old positions.
* With no queued pattern use the former sparse rule. Only these attempts can contribute to B above the cutoff.

No other candidate can be active on a discharge. Each bulk birth uses at most ten new M slots. When at most ten input slots remain, assign all remaining queued patterns in fixed order to untouched physical blocks and resume SETTLEMENT with the rest. This tail has at most ten further first M contacts. At a terminal singleton complete the assignment in the same manner. Use a fixed canonical order of the coordinates within a queued M, independent of the queried bit.

**Why deferred identities are allowed.** No retained observation involves an unnamed physical block. A portion skipped by a private query is not retained. Under the unconditioned comparison Q the unused input slots are still independent given the completed-label past. An assigned queue entry need not be independent. On a discharge no assumption on its answer is required for the entropy ledger, since the real test pays at least its binary entropy. For an ordinary test the fresh input is independent of the old padding under Q.

Replay from final physical labels first reconstructs the retained observations, slot indices and assignment times. All choices use only public history, including deterministic hypothetical probabilities computed under Q. Thus the history specifies which physical labels occupied each earlier ordered batch, even if the identities are recovered only at the end. This reconstructs the label record without reconstructing latent input weights. On a fixed public path, the assignment of named blocks to slots is fixed. A live upward flip preserving retained answers preserves that assignment, so the same batch ratios as SETTLEMENT apply. No conditioning on later successful discharges is used. The label and public divergence transfers consequently have the same costs as before.

This does not turn every bulk position into a protected one. A discharged pattern can become padding later. The improvement is that an extra pattern cannot be used as padding **before** it has paid for one of these attempts, except in the final bounded tail. In particular at any pre-tail unpaid attempt the number of earlier discharges is exactly eight times the number of earlier ten-M births plus five times the number of earlier seven-M births.

## 5. How many disjoint misses?

For a discharge we can also lower bound the miss probability despite dependence. Given all other patterns of its batch at combined excess i, write $R_i$ as in SETTLEMENT section 4. Both primary contacts are outside this queued block. Hence the original birth answer factor is constant across its possible states. For a wing or pendant let s be the corresponding miss polynomial w or e. The conditional miss probability of this bit is
$$
\frac{\sum_j s_j R_{i+j}}{\sum_j m_j R_{i+j}} .
$$
Checking all i from 0 to $3(k-1)$ bounds this below by .768 times the Gibbs miss for a ten-M batch, and by the full Gibbs miss for a seven-M batch. Public previous observations cannot involve this still unnamed block. Condition on the other labels and the event that all padding misses, then average. The hypothetical public sparse miss probability is above .467, so the actual comparison miss probability on a discharge exceeds .358. This argument uses the **public** history, not the analysis record containing the hidden label.

Write QD for the expected number of pre-tail discharges. Count eligible attempts before testing whether a return will pay. Public divergence transfer gives at least
$$.467B+.358\,\mathrm{QD}-o(H)$$
expected real misses, omitting the bounded tail. As in RECYCLING, each physical block can lose at most three distinct zeros, and the latest recipient has no earlier incidence. Batch dependence adds no edges to this physical incidence count. Latest-first deletion therefore gives a realization with at least one fifth of this bound in disjoint misses, up to the same sublinear error. For $R\le .0001H$, using only B gives
$$\frac{.467(.00029-.583\cdot .0001)}{5g}>.00536.$$

**Open cases.** The bound permits repeated link moves that keep generating dangling endpoints. It also permits earlier discharged blocks to supply later padding, and unpaid runs before any bulk birth. The queue identity is a prefix constraint, not a bound on the number of such runs. A full asymptotic argument is still missing.

[Checks](test_queue.py) cover the row arithmetic, the conditional miss ratios and a small adaptive permutation example. They do not certify the general replay or rolling induction.
