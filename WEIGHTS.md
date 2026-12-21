# Square-root weights and isolated positive triples

**Unreviewed proof draft.** Proposed conclusion: for sufficiently large $D$ and $D<N\le 2.922D$, $M(D,N)=N-1$. This is short of the conjecture. The argument uses [DRAFT](DRAFT.md) section 1, [CHAINS](CHAINS.md) sections 1, 3 and 5, [PATHS](PATHS.md) sections 1 and 4, and the path bookkeeping and block formulas in [TOUCH](TOUCH.md) sections 3–4. It replaces the KL argument in TOUCH. The numerical and local tests below do not prove the unbounded claims.

Use $p=0.2051$, $q=1-p$, $a=-\log_2 q$, $b=-\log_2 p$, $\lambda=b-2$. Logs are base two.

## 1. Weighted first-contact lemma

Let $\mathcal F$ be an exact-count family given by positive clauses after deleting fixed items. Mark $I$ isolated positive triples. Take any reference probability $Q$ giving positive mass to every feasible assignment, factoring over the marked triples and the remaining population. On each mark use iid Bernoulli($p$) conditioned on a hit. Write

$$S=\sum_{x\in\mathcal F}\sqrt{Q(x)}.$$

**Claim.** The minimax depth $L$ satisfies $2^{L/2}\ge 2^{0.035I/2}S$.

We induct lexicographically on the number of marks then the optimal depth. A singleton family satisfies the claim since each reference atom on a marked triple has mass at most $pq^2/(1-q^3)<1/2$. Empty branches contribute zero. Take a first query in an optimal tree.

If no mark is touched, condition on the answer, delete fixed items and retain all marks. The two resulting families have depth at most $L-1$. Their contributions to the starting square-root sum are multiplied by the square roots of their respective reference probabilities. These sum to at most $\sqrt2$, as needed. Conditioning on a query involving only unmarked items leaves the required factorization intact.

### Exact pair saving

When a negative answer removes exactly one item of a marked triple, the two survivors form an isolated positive pair. Under the conditioned reference law their pattern probabilities are

$$ (q,q,p)/(2-p)\qquad\text{for }10,01,11.$$

Contract the pair by fixing the first member defective, keeping a single bit indicating whether both were defective. The two orientations for a single defective give precisely the same outside possibilities. On the retained bit use reference probabilities $(4q,p)/(4-3p)$ for zero and one. Squaring the sum of the two orientation weights gives $4q/(2-p)$, so the square-root sum before contraction is exactly $\sqrt{(4-3p)/(2-p)}$ times the new one. The isolated pair lemma saves one depth unit, yielding the net multiplier

$$\sqrt{c},\qquad c=(4-3p)/(4-2p)<0.943.$$

Multiple such pairs contract successively. The outside clauses remain upward closed before imposing the total. If no goods remain, the pair must be double defective. No depth saving is needed in that case: directly bound its old weight $\sqrt{p/(2-p)}$ by $\sqrt c$ and remove both fixed bits. This exception still respects the same upper bound on the original sum.

### Queries touching 1 to 7 marks

Let $m$ be the number touched, $s$ the number touched in exactly one member and $y$ the reference probability of a negative answer. Remove the $m$ marks from the bookkeeping on either branch. On the negative branch, use the pair saving for all $s$. Conditioning preserves the untouched marks and the negative answer factors over the touched groups. Conditioning on a positive answer can correlate the newly unmarked groups, which is allowed.

After applying induction, the sufficient inequality is

$$\sqrt{(1-y)/2}+\sqrt{yc^s/2}\le2^{-0.035m/2}.$$

When $s=m=1$ the square of the left side is at most $(1+c)/2$ by Cauchy–Schwarz. For $s=m\ge2$, $y\le0.59^m$ since one item is absent with probability less than 0.59. Otherwise $y\le0.27(0.59)^{m-1}$ since two specified items are both absent with probability less than 0.27. In the latter case replace $c^s$ by one. These caps lie below the respective maximizing values of $y$ for the indicated expressions. The endpoint checks are rational after squaring twice, see [test_weights.py](test_weights.py).

### Queries touching more than 7 marks

Partition the family by the result of the *subquery* consisting only of the queried members from seven chosen marks. This partition is for bounding the sum. No extra test is assumed available. On a positive subquery, the full answer is known positive, so the restricted depth is at most $L-1$. On a negative subquery, the restricted depth is at most $L$ by running the original tree. Both restrictions have seven fewer marks, so induction applies even without a depth decrease. The reference negative probability is at most $0.59^7$. The sufficient inequality, even ignoring pair savings, is

$$1/\sqrt2+\sqrt{0.59^7}\le 2^{-7(0.035)/2}.$$

This proves the claim. In particular, no charging of a large positive pool once per item is necessary.

## 2. Use at the stopping state

Use $Q$ given by independent Bernoulli bits conditioned on all clauses being hit (event $E$), and mark all truly isolated triples. If the remaining $n$ items have $d$ defectives, every feasible point has reference mass $p^dq^{n-d}/\Pr(E)$. The count-stop estimate from CHAINS gives

$$\log_2|\mathcal F|\ge bd+a(n-d)+\log_2\Pr(E)-o(N).$$

Since $S=|\mathcal F|\sqrt{p^dq^{n-d}/\Pr(E)}$, the claim gives

$$L\ge bd+a(n-d)+\log_2\Pr(E)+0.035I-o(N).$$

Only $0.007I$ is needed below. The dense stop, coupling and bounded-edit arguments are unchanged. The initial gap $D-pN$ is linear throughout the proposed range.

## 3. Path accounting

Use the moves of PATHS. Give weight one to cycles and paths with both ends free, zero to a single pair with both ends attached, and $5/8$ to all other paths. Write $W$ for the weight after cleanup. As in TOUCH, $W\le e/2$: each one-edge positive-weight path uses one triple slot, and three such excesses above $1/2$ total $3/8$. The maintained inequalities are

$$t\ge 2r+g_2/2+g_1+e+z,\quad g_2\le2r+e,\quad
r+W\le g_2/2+2g_1+(7/2)z+4.$$

The last follows by the endpoint check in TOUCH with exposure cost $5/8$, so four exposures plus one defective cost $7/2$. The cap starts with $r+W<g_2/2+1$ and adds at most $1+2(5/8)$. A negative pair adds at most one, a singleton at most two.

## 4. Stronger matching estimate

Use the splitting, orientation, directed set $S_*$ (called $S$ there), arm factors $A_{jk}$ and score definitions of TOUCH section 4. We need

$$e+\log_2\Pr(E)+\lambda W+0.007I\ge0.$$

A detached path of length 2, 4 or 5 has score at least 0.014 even at weight $5/8$. The positive recurrence with coefficient sum above one extends this to all lengths at least four. Detached length-three components have weight one and nonnegative score. Attached length-three arms remain on one triple.

At a triple, $j$ is its total load, $l$ the number of fixed arms and $k$ the number of long arms. Define types $B=(j,l)=(2,0)$ or $(3,2)$ and $C=(2,1)$. The following comparison is only for $1\le j\le3$, $0\le k\le l\le j$ and $l\ge2$ if $j=3$. Indeed $j\le l+\lceil(3-l)/2\rceil$ by balanced orientation. The inequality need not hold at $(j,l)=(3,0),(3,1)$. On the stated domain the rational checks give

$$\log_2 A_{jk}+(5/8)\lambda l\ge
0.084(3-2j+l)-0.044 {\bf1}_B+0.044 {\bf1}_C+0.007k.$$

As before the first term sums nonnegatively on $S_*$ and pays 0.084 per unused slot there. No edge enters $S_*$. Only loads zero and one occur outside. Type $B$ has either two incoming and at most one outgoing edge, or one incoming and no outgoing. Type $C$ has at most one outgoing. A load-three vertex has no outgoing edge.

Let $B,C$ also denote the respective counts. At least $B-C$ directed edges into type $B$ come from load-one tails: sum the required indegrees and subtract all possible contributions from load-two tails. Loops at load two are included in the subtraction. If $B>C$, the bipartite graph of these load-one to type-$B$ edges has maximum degree two. Its paths and even cycles have a matching of size at least $(B-C)/2$ by alternating colours. Keep both incidences of each selected edge.

The gain is at least 0.178 per selected edge. In the restored-edge formula of TOUCH the tail has one arm, possibly long. The head has one remaining short arm for type $(2,0)$ or two remaining fixed arms for type $(3,2)$. The eight possibilities are checked in the tests. The matching therefore compensates more than $0.044(B-C)$ when positive. When $B\le C$ compensation was unnecessary.

A zero-load triple needs at most 0.007. A truly isolated one uses the mark allowance. An outgoing edge points to a load-one vertex outside $S_*$ with 0.084 available and at most one incoming request. A detached path end uses 0.007 of the reserved path or long-arm score. Choose a maximal matching of direct overlaps among **all** zero-load triples, including those with other payment options, using at most one payment per triple. Its combined log factor per pair is at least 0.05, covering the pair and up to four external requests. Any still unmatched bare vertex with a direct overlap to a positive load can use the unused-slot credit in $S_*$ or the outside 0.084 allowance. Outside, at most three overlap requests and one edge request fit. All links counted for gain have disjoint block supports after the prescribed splits.

## 5. Result and remaining gap

Together the lower bounds yield

$$t+L\ge bD+a(N-D)+(1/2-a)g_2+(1-a)g_1+z-\lambda(r+W)-o(N).$$

We have $0.33115<a<0.33116$ and $2.28560<b<2.28561$. Thus $(7/2)\lambda<1$, $\lambda/2<1/2-a$ and $2\lambda<1-a$. After accounting, the linear margin above $N$ is greater than $0.0000703D$ for $N\le2.922D$. The counting stop contradicts optimality for sufficiently large $D$. The dense stop supplies $N-1$.

The numerical bottleneck is now explicit. The bonus bound $(7/2)\lambda\le1$ alone requires $p\ge2^{-16/7}$. The point where $b+2a=3$ on the small-$p$ side is about 0.191. Simply increasing the isolated-triple allowance cannot bridge that difference.

Run **python -m unittest -v** and **python test_weights.py**. The finite checks do not establish the general induction, orientation, exposure bounds or conditioning step. These are priorities for independent review.
