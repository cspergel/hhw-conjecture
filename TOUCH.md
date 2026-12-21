# An entropy charge for first contact with isolated triples

**Unreviewed research draft.** Proposed asymptotic bound: $M(D,N)=N-1$ for sufficiently large $D$ and $D<N\le 2.917D$. This does not reach 3. No independent certification or claim of novelty is intended.

Use the same adversary as [PATHS.md](PATHS.md), including its extension move, and the coupling and exact-count stop of [CHAINS.md](CHAINS.md). Here the probability of hitting a single triple is strictly less than one half. The missing mass is recovered from the biased answers that any subsequent identification tree must handle. The reference law in section 1 is used for analysis only. The algorithm always receives the true answers.

Throughout $p=206/1000$, $q=1-p$, $a=-\log_2 q$, $b=-\log_2 p$, $\lambda=b-2$, with logs in bits. A clause is a required positive OR. An isolated triple has no item in any other clause, counting multiplicities.

## 1. A decision tree inequality

Let $Q$ be independent Bernoulli($p$) bits conditioned on a list of positive clauses. Let $P$ be any law supported on that family. If there are $I$ isolated triples, every deterministic tree identifying the whole assignment on the support of $P$ satisfies

$$
\mathbb E_P T\ \ge H(P)+0.002 I-4D_{\rm KL}(P\Vert Q).
$$

**Proof.** At each node reached under $P$, use its true conditional law and maintain a reference law. Initially the latter is $Q$. Triples still marked fresh are independent of each other and everything else under the reference law, with their original conditional distribution. The other items follow product bits with some fixed zeros and positive OR requirements. Apart from fixed zeros, their individual probabilities are at least $p$ by monotonicity. Discard fixed zeros from the query. Write $m$ for the number of distinct fresh triples touched, $x$ for the true probability of a negative answer and $y$ for its reference probability.

Write $K$ for the current KL divergence of true law from reference, $K'$ for the corresponding child value and $h$ for binary entropy. We show

$$
1-h(x)+4(K-\mathbb E K')\ge 0.002\ \mathbb E[\text{number of marks removed}].
$$

**At most five fresh triples.** Update the reference by ordinary conditioning on the answer, removing all $m$ touched marks. This preserves the stated form. The KL drop equals binary divergence $D_{\rm KL}(x\Vert y)$ by the chain rule. By Pinsker's inequality in bits the left side is at least

$$
2.8[(x-1/2)^2+4(x-y)^2]\ge 2.24(y-1/2)^2.
$$

For $m=0$ this suffices. One designated item of a fresh triple is zero with probability $u=1-p/(1-q^3)$, between 0.58 and 0.59. With $m=1$, testing just that item gives $y=u$. Adding another item outside the triple gives $y\le uq<0.468$. Taking at least two within it gives $y\le q^2p/(1-q^3)<0.468$. Thus the gap of at least 0.032 pays for the mark. For $2\le m\le5$, $y\le u^2$, which pays for five marks.

**Six or more fresh triples.** On a negative answer use ordinary conditioning and remove the touched marks. On a positive answer keep the *entire old reference law* and remove no marks. It may include assignments inconsistent with the positive answer, which is permitted for the divergence bound. It continues to dominate the true conditional law in the sense of support. The algorithm's actual branch is unchanged.

Here $K-\mathbb E K'=x\log_2(1/y)-h(x)$ by expanding the two conditional divergences. Use the limiting convention when $x=y=0$. Since $y\le u^m$ and $u^4<1/8$, after subtracting the desired charge we have at least

$$1-5h(x)+(3-0.002)mx\ge 1-5\log_2(1+2^{-2.998m/5})>0.$$

The minimum follows by differentiating in $x$. For $m\ge6$ the exponent exceeds $3.5$, so the expression inside the log is below 1.1 and $1.1^5<2$.

Sum over the tree with true reach probabilities. The answer entropies sum to $H(P)$ since leaves identify the assignment. At a leaf the true law is a point mass. Every remaining fresh triple contributes at least one bit to terminal KL since its most probable assignment has probability $pq^2/(1-q^3)<1/2$. Thus the terminal $4K$ credit covers all marks left over, proving the inequality.

## 2. Application at the count stop

Let $E$ be the event of hitting all remaining clauses, $n,d$ the remaining population and defective count. Use $Q$ as above and take $P$ uniform on the satisfying assignments of size exactly $d$. This equals $Q$ conditioned on that size. The variance lemma, bounded edits and padding in CHAINS, sections 3 and 5, apply at this $p$. The initial gap $D-pN$ is linear. At the counting stop

$$
H(P)\ge bd+a(n-d)+\log_2\Pr(E)-O(N^{2/3}\log N).
$$

Here $\Pr$ denotes the original independent product law. Since $Q$ gives each such assignment mass $2^{-bd-a(n-d)}/\Pr(E)$, the same bound says $D_{\rm KL}(P\Vert Q)=O(N^{2/3}\log N)$. Section 1 now gives the residual worst-case depth lower bound

$$ L\ge bd+a(n-d)+\log_2\Pr(E)+0.002 I-o(N). $$

## 3. Accounting adjustment

Keep the moves and notation of PATHS. Change the component weights to 1 for cycles and paths with two free ends, 0 for one pair attached to triples at both ends, and $16/25$ otherwise. Temporary isolated pairs have weight 1 before contraction. Let $W$ denote the sum after cleanup. We have **$W\le e/2$**, where $e$ is the total clause count. Every component of length at least two pays its weight out of half its edges. Each remaining positive-weight single edge uses one triple slot. At most three such edges use one triple, and the extra $16/25-1/2$ for each fits within the triple's half unit.

The first two accounting inequalities in PATHS are unchanged. The third becomes

$$ r+W\le g_2/2+2g_1+(89/25)z+4.$$

In detail, each newly exposed endpoint costs at most $16/25$. The largest bonus change is $1+4(16/25)$ for two deleted triples. Cutting a cycle by removing two neighbouring edges leaves at most one path. Joining a path to itself by a positive cross-pair replaces weight one by one. Creating a cycle by shortening a triple costs at most one. The other non-cap increases are at most one per negative pair and two per negative singleton by the same endpoint cases as PATHS. At a cap reset $r+W\le r+e/2<g_2/2+1$ before the move and the increase is at most $1+2(16/25)$. This proves the estimate. The dense stop is unchanged.

## 4. Mass bound with the isolated triples exempted

We need

$$e+\log_2\Pr(E)+\lambda W+0.002 I\ge0.$$

A block's score is its clause count plus log success probability plus $\lambda$ times its weight. We may split an item shared between two clauses into two independent copies to lower-bound success, as in CHAINS. Below we specify which links to retain before doing any splitting.

**Paths.** Keep a three-edge path with at least one attached end as a whole arm assigned to one of its attached triples. Split off its other attachment if any. All other paths of length at least two and cycles are detached, with cycles opened. Their factors $F_k$ obey the recurrence in PATHS. Length three now detached has weight one and nonnegative score. Lengths $2,4,5$ have score at least 0.004 even at weight $16/25$, as do all longer lengths by the recurrence. Reserve 0.002 for each of at most two detached ends when needed.

**Assignments.** Single edges with one attachment are also arms assigned to that triple. Let $l$ count the assigned arms of these two kinds at a triple and $k$ the number of three-edge arms among them. Orient the remaining double-attachment single edges toward the triple receiving the assignment, including loops. Use the orientation in PATHS, section 4, counting all $l$ fixed arms in the starting load. Thus the total load $j$ is at most three, load three requires $l\ge2$, and no zero can reach a load of at least two. Let $S$ be the set of vertices reaching a load at least two, including such vertices themselves. No directed edge enters $S$.

Initially calculate scores with every oriented edge split off from its tail, and direct triple overlaps split. Write $f=2(1-q^2)$ and $g=8(3p^2-2p^3)$. A triple with its arms has factor

$$A_{jk}=2[f^{j-k}g^k-q^3(2p)^{j-k}(4pf)^k].$$

The second term excludes the event that all three central items are absent. With the near end absent on a three-edge arm the next bit is mandatory and one pair remains, giving the factor $4pf$. Define a bad vertex by $j=2,l=0$. For $j\ge1$ the finite inequalities used are

$$
\log_2 A_{jk}+(16/25)\lambda l
\ge 0.09(3-2j+l)-0.027\,{\bf1}_{\rm bad}+0.002 k.
$$

The last term covers a detached far end on each long arm. The first terms sum to a nonnegative value on $S$, since $\sum_S(j-l)$ counts internal edges and $\sum_S(3-l)$ bounds twice that quantity. In fact each unused slot (one not occupied by a fixed arm or an oriented edge incidence) adds 0.09 to the sum's lower bound. Outside $S$ every nonzero load is one, giving at least 0.09 apart from long-arm reserves.

**Recovering the deficit at bad vertices.** Choose a maximal matching of nonloop directed edges entering bad vertices, ignoring orientation for disjointness. Each bad vertex has such an edge, since two loops require four slots. Keep the tail attachment as well on each selected edge. Both endpoints lie in $S$. The tail has load one or two, with at most two outgoing incidences. The head has at most one outgoing incidence. Each unmatched bad vertex has a selected endpoint as an incoming neighbour by maximality. A selected edge can account for at most three bad vertices including its endpoints: with tail load one only the head is bad and at most two more outgoing edges remain. With tail load two at most one more outgoing edge remains.

For clarity, the score gain of restoring each such attachment is at least 0.082. To verify this, set

$$U(i,k)=f^{i-k}g^k,\qquad V(i,k)=U(i,k)-q^2(2p)^{i-k}(4pf)^k.$$

Take $A=U(i,k), B=V(i,k)$ for the tail, $C=U(1,0), D'=V(1,0)$ for the head's other arm. Conditioning on the two central items joined by the selected pair, the combined factor is

$$8[p^2AC+pq(BC+D'A)].$$

Divide by $A_{ik} A_{20}$ for the improvement factor. Its log exceeds 0.082 in all five cases $1\le i\le2$, $0\le k\le i$. Matching disjointness makes these gains additive, and $0.082>3(0.027)$.

**Zero loads.** A bare triple has log factor at least $-0.002$. A truly isolated one is covered by section 1. For the others:

- If there is an outgoing single-edge link, its head has load one outside $S$, so allocate 0.002 from that head. Each head receives at most one such request.
- If there is a detached endpoint of a longer path, charge its reserve. A detached three-edge path with two free ends or an opened cycle has no attached endpoint to pay for.
- Among zero-load vertices choose a maximal matching of direct triple overlaps and keep one shared bit per matched pair. This is disjoint from the earlier matching in $S$. The joint factor $4(1-2q^3+q^5)$ has log greater than 0.02, enough for the pair and any unmatched neighbours (at most four outside incidences).
- A remaining zero with only a direct overlap to a positive-load triple can use one of the latter's unused slots in $S$, or its 0.09 allowance outside $S$. Even one outgoing-link request plus three overlap requests cost only 0.008.

These cover all nonisolated zero loads. All score estimates are for disjoint blocks after the stated splittings. This completes the proposed mass bound.

## 5. Combination

Sections 2–4 give
$$
t+L\ge bD+a(N-D)+(1/2-a)g_2+(1-a)g_1+z-\lambda(r+W)-o(N).
$$

We have $0.33278<a<0.33280$, $2.27928<b<2.27930$, so the three coefficients pay for $\lambda$ times the corresponding terms in section 3. In particular $(89/25)(0.27930)<1$. At $N=2.917D$ the linear margin over $N$ is greater than $0.00021926D$, before the sublinear loss. For smaller ratios it increases. Thus an optimal tree cannot reach the counting stop for sufficiently large $D$. The dense stop gives the desired $N-1$ lower bound.

The argument is proposed for review. No explicit cutoff in $D$ is claimed. In particular, the KL argument and the matching allocation are general claims, not consequences of a finite enumeration. Run **python -m unittest test_touch -v** and **python test_touch.py**. The rational checks cover the numerical estimates and local graph tests, not the unbounded argument. The next limitation is the count inequality for the largest bonus move and the score losses when load two has no fixed arm.
