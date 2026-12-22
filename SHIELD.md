# Protecting the final discharge of a batch

Unreviewed continuation of [QUEUE](QUEUE.md). The previous rolling and exact-count reductions are assumed. Numbers from different policies do not refer to the same experiment.

## 1. Proposed refinement

Use the same stop $R=V+Y+W+O\ge H/10$. Otherwise the proposed inequality is
$$
.270V+.156Y+.558W+.430O+g(B-4C)_+
\ge .00029H+.012v+.045q+.040J+S' .
$$
Here $g=.00403$. Both large M-only batches now have ten blocks, with eight queued patterns. In $S'$ keep the SETTLEMENT margins except that the two M-only bulk rows contribute **.0033 per wing–wing batch and .0002 per wing–pendant batch** in expectation. The rest of their payment is used below. The Y charge increases because deleting a dangling link now releases a smaller reserve.

At any pre-tail unpaid attempt, all earlier M-only batches have discharged all eight patterns, and the eighth in each batch is protected. That physical block cannot supply even one live padding position to such an attempt. For $R\le .0001H$ the conditional packing guarantee increases to more than $.00542H$.

## 2. A distribution for the wing–pendant batch

Use the polynomial notation of SETTLEMENT, $z=.235$, and let $n=m^{10}$, $d=we m^8$. At total excess i the unnormalized mass of each legal pattern before modification is $z^i$. Set $t=.104$, $r=.17234$ and use the following masses per pattern for a miss and a hit:
$$
u_i=\max\left(r^i,\frac{z^i t n_i}{t d_i+(1-t)(n_i-d_i)}\right),
\qquad v_i=\frac{n_i z^i-d_i u_i}{n_i-d_i}.
$$
Set a mass to zero when that answer has no pattern, before evaluating a fraction with zero denominator. The floor on miss mass enforces the live flip constraint at low excess. The hit branch is checked independently. The probabilities are obtained by dividing by $Z=\sum_i n_i z^i$. The following finite facts use [test_shield.py](test_shield.py).

* Both sequences are positive on their feasible levels. Successive ratios there exceed $.147/.853$. The test has no padding, so a public upward flip need only preserve the observed branch.
* $d_i u_i+(n_i-d_i)v_i=n_i z^i$ at every level. This preserves the combined input count. Draw the ordered patterns conditional on that count, recording the patterns but never the original split.
* With $p=\sum_i d_i u_i/Z<.104$, the gain over the ten baseline entropies, including the test, exceeds $10g+.01571$. Specifically it equals
$$
1-h_2(p)-Z^{-1}\sum_i\left[d_i u_i\log_2(u_i/z^i)+(n_i-d_i)v_i\log_2(v_i/z^i)\right].
$$
Terms with zero mass are omitted. The logarithmic cost is the entropy decrease because the input log mass depends only on the preserved count.

For wing–wing retain the original ten-block distribution with gain above $10g+.01915$. If fewer than ten unconsumed inputs remain, the QUEUE bounded-tail rule takes precedence. Keep the initial-free-item rules where applicable.

## 3. Why the last discharge can remain protected

Mark the **eighth** extra label in each such batch before seeing any values. Preserve FIFO order. At its first sparse discharge use the ordinary QUEUE rule with the real test. Protect all its surviving positions thereafter using SOURCES at price $a=.0081$ per remaining zero. If the queue is closed at the bounded tail without discharging this label, assign it normally without the protection. There are at most ten fresh contacts left in that case.

Fix the other nine patterns of an emitting batch at combined excess i. For the remaining label the mass per pattern of excess j is proportional to $L_{i+j}$ where L is the relevant branch sequence. For wing–wing use the $R_i$ of SETTLEMENT, since the answer factor is constant. Put
$$
E_i=\frac{3L_i+10L_{i+1}+4L_{i+2}}{\sum_{j=0}^3m_j L_{i+j}},
\qquad
Q_i(s)=\frac{\sum_{j=0}^2s_j L_{i+j}}{\sum_{j=0}^3m_j L_{i+j}}.
$$
These are the conditional expected number of zeros and the miss probability of a selected wing or pendant ($s=w,e$). Let $Q_z(s)=s(z)/m(z)$. Direct bounds over all feasible i give

| Birth | Range checked | Upper bound on $E_i$ | Lower bound on $Q_i(s)/Q_z(s)$ |
|---|---|---:|---:|
| Wing–wing | 0 through 27, a superset | 2.313 | .768 |
| Wing–pendant miss | 0 through 25 | 2.439 | 1 |
| Wing–pendant hit | 1 through 27 | 2.374 | 1 |

For the public discharge probability, condition on all other labels of this batch and the old padding values. Before assignment no retained observation used this label. Hence the ratio bounds apply even when the other labels are correlated with the padding. Average against the event that the padding misses. By the hypothetical eligibility threshold .467, the actual comparison miss probabilities exceed .358 and .467 respectively. These bounds apply to **all** eight discharges.

A discharge miss removes at least one zero on the assigned block. For wing–wing the expected cost of protecting the designated block is therefore at most $.0081(2.313-.358)$ per birth. For wing–pendant the cost is at most
$$.0081\big[2.374-.467+.104(2.439-2.374)\big].$$
Both estimates are aggregate up to sublinear transfer error. For the latter, first multiply each branch-specific bound by its actual number of designated discharges. Each coefficient is positive and each count is at most the number of corresponding births. Only then use the birth probability bound. In particular we do **not** assert a miss-branch frequency of .104 among batches that eventually discharge. Subtracting these two costs leaves the margins in section 1.

**Adaptive transfer check.** Use a separate observation record for the zero estimate. At birth expose the other nine ordered patterns for analysis and defer the marked eighth extra pattern until its discharge or terminal assignment. The publicly observed birth answer is determined by the first two patterns. Under the comparison law the omitted pattern still has exactly the conditional law used for $E_i$ when needed, because previous selections are public and its anonymous slot has never participated in an observation. If many slots remain at the tail, reveal them successively. Under exact input conditioning, data processing bounds the divergence of this record by the original logarithmic cost. The chain rule and Pinsker transfer the bounded zero counts with total error $O(\sqrt{n\log(n+1)})$. Use the **public** record separately for actual miss indicators, and the original completed-label record for entropy. We do not charge an extra test or reveal a hidden bit to the policy. The new protected flag is determined by slot number and public history, so replay still applies.

## 4. A smaller reserve for dangling links

Use [NETWORKS](NETWORKS.md) section 2 with reserve .235 rather than .25 in the disjoint-triple case of BRIDGE. Keep the odds at .25. A vertex of degree i with j dangling endpoints has at most $i-j$ distinct neighbors. Write
$$
y_i=(4/5)^{3-i}(4/9)^i,\quad
m_i^0=5i/9+(3-i)/5,\quad r_{ij}=y_i/.715^{i-j}.
$$
The insertion bound for failure given all other successes uses only genuine neighbors, since the outside endpoint has no other vertex. Thus the upper count correction in SOURCES can use
$$d_{ij}=m_i^0-\mu+(i/9+(3-i)/5)r_{ij}/(1-r_{ij}).$$
For $j=0$ retain the old degree estimates. For $j>0$ the log contribution before inserting the vertex success is
$$3\log_2(5/4)+(i/2)\log_2(.72)+j\left[\tfrac12\log_2(.72)+\log_2(5/4)-1/3+.235\right].$$
Add $\log_2(1-y_i/.8^{i-j})$ for degrees one and two (at degree one here $i=j$). For degree three use the average of $\log_2(1-y_i/.885^s)$ over $0\le s\le i-j$ by random ordering within degree. Subtract $.135d_{ij}+.0081(3-m_i^0)$. Every result exceeds .0123, leaving .012 after the stock charge. The tight dangling case has three links, all dangling.

The endpoint price including the count and zero allowances is now
$$b_e=.235+.135(.223)+4(.0081)/9=.268705.$$
Twice this still pays the double-outside cleanup. The smaller price can only help q and J. For V and Y substitute this price in SETTLEMENT. In the QUEUE wing table replace the multiplier .087 by .113. Each row satisfies
$$-\Delta U+b_e a_i+.00030(2.616)+.113\Delta D<.558.$$
The same nonnegative counter telescopes. No earlier rolling choices change.

## 5. Consequences and limits

With $R\le .0001H$ we now have $B\ge(.00029-.558\cdot .0001)H/g$. Retaining the QUEUE notation for expected pre-tail discharges, the latest-first packing gives a realization with at least
$$\frac{.467B+.358\,\mathrm{QD}}5-o(H)>.00542H$$
disjoint eligible misses. This is a physical incidence bound. Correlations within batches are allowed.

The first seven discharged blocks in each batch can still supply later padding. The new comparison trades some surplus for a restriction on which sources can occur. It does not dominate QUEUE's numerical surplus in every regime. Neither repeated creation of endpoints nor a large remaining pool of sparse attempts is excluded. This is not an asymptotic proof.
