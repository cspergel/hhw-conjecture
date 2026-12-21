# Two different masks and the cost of two later misses

Unreviewed local result. The resource here is the entropy deficit of a pair of later queries. No auxiliary disclosure, common cut in the rolling version, or free-item reservoir is required. There is still a coverage problem: different blocks may compete for the same return queries.

## 1. Statement

Use a family specified by positive OR clauses and an exact count. Let $P$ be any law on that family and $Q$ independent Bernoulli bits of parameter $p=(3-\sqrt5)/4$ conditioned on the clauses before the count. Put $D=D(P\Vert Q)$ in bits, $q=1-p$, and

$$
\nu=\frac{q+q^2}{1+q+q^2},\quad
m=\frac{q^2}{1+q+q^2},\quad h=q(1-\nu),\quad
v=\frac p{2-p},\qquad c=\frac p{h+p(\nu-h)}.
$$

First consider an actual tree of worst-case height $L$. Select nonoverlapping blocks by public entry history. Each starts on a distinct initially isolated positive triple, untouched by previous tests. With $u_1,u_2$ distinct members, test $u_1\lor E$, then on a hit immediately test $u_2\lor A$. Here $E$ is one live exterior item, and $A$ is any exterior OR **excluding** $E$. Both masks are specified at entry. Live means not deleted by an earlier negative test. Item reuse across blocks is allowed. No third probe is prescribed.

Count complete blocks before a prefix-free cut with expected number $T\to\infty$ and $D=o(T)$. Let $X$ and $V$ be the expected numbers of first misses and hit-miss paths divided by $T$. Thus $V$ is an unconditional frequency per block. The expected number of double hits is $(1-X-V)T$.

For each double hit try to assign the following later queries before the cut.

- Use a query containing either $u_1$ or $u_2$. A hit completes the assignment. A miss also completes it if both members occur in that query.
- Otherwise, after a miss, use a later query containing the other member. The assignment then ends regardless of the answer.

The order, delay and padding are arbitrary, and other tests may intervene. The two assignments can use queries long after the first retest of the triple. Assign by the public past before seeing the answer. Do not use a query twice or use any selected opening probe as an assigned query. Let $W_0$ count double hits receiving no first assignment and $W_1$ count those still needing the second at the cut. Let $R$ count first-miss pairs retested on either survivor before the cut.

Write $f(y)=1-H_2(y)$, $a=\log_2(5/4)$ and $\lambda=\log_2 5$. Then

$$
\begin{aligned}
L&\ge H(P)+T F(X,V)-a\,\mathbb E W_0
-\log_2(5/3)\,\mathbb E W_1-\mathbb E R-o(T),\\
F(X,V)&=f(X)+vX+a(1-X-V)-\lambda m(1-X/\nu-cV).
\end{aligned}
$$

Two useful consequences before losses are

- $F((2-p)/(4-p),(1-(2-p)/(4-p))/2)>.0943301$.
- For **any** $X\ge.47$ and $0\le V\le1-X$, $F(X,V)>.0880703$.

Both clear the golden-point local target $.0877594\ldots$. The second margin is small. These comparisons are not a global lower bound at $3d$.

## 2. The event limiting two misses

Let $U$ and $B$ denote first miss and hit-miss indicators in a block. Let $Z$ indicate a double hit with $u_1=u_2=0$. Under a reference history with the triple still independent, write $e=\Pr(E=1)$, $j=\Pr(E=A=1)$, $l=e-j$ and $a'=\Pr(A=1)$. Conditioning on the masks gives

$$
\mathbb E U=\nu(1-e),\quad
\mathbb E B=h(1-a')+(\nu-h)l,\quad
\mathbb E Z=mj .
$$

Indeed when $E=0$ the first hit needs $u_1=1$, and $h$ is the probability of $u_1=1,u_2=0$ in the positive triple. When $A=0$, the item $E$ has conditional one-probability at least $p$ because it is outside $A$ and all residual constraints are increasing after deleting zeros. Thus $l\ge p(1-a')$, and $l\ge c\mathbb E B$. Hence

$$\mathbb E Z\le m(1-\mathbb E U/\nu-c\mathbb E B).$$

This is the opposite direction from the lower bound on simultaneous mask hits in [REUSE](REUSE.md). The exclusion of $E$ from $A$ is essential. It fails for the shared mask.

## 3. Transferring the inequality under adaptive reuse

Call an entry high if its actual conditional first miss probability is at least .1. For high entries the sum of the last linear inequality holds under $P$ up to $o(T)$. Here is a proof specialized to these observations.

Toss independent coins of probability $\epsilon$ on high entries. On success privately record $u_1,u_2$ unless $E$ was previously recorded. This is analysis only. All public choices ignore private values and coins. The current triple is untouched and disjoint from earlier recorded triple bits. Earlier observations fix coordinates and leave an increasing conditional law on the rest. In particular, the present $E$ has not been fixed zero. Earlier recorded coordinates in $A$ do not matter. Group the private observations with the two real answers actually made, which suffices to evaluate $Z,U,B$. Conditional on the enlarged past, the reference inequality applies before the inspection.

Each recorded position used later as the first mask at a high entry is permanently removed by a first miss with conditional probability at least .1 given the public past and coins. At most two positions are recorded per inspection. Thus the expected number of high entries with conflicts is at most $20\epsilon T$, by counting deletions. Independent coins skip at most $20\epsilon^2T$ successes in expectation. Total conditional divergence in the inspected groups is at most $D$ by the chain rule on this augmented transcript. Pinsker and Cauchy–Schwarz transfer the bounded linear inequality with error $O(\sqrt{\epsilon TD})$. Restore skipped successes, divide by $\epsilon$ and let $\epsilon\to0$ with $D/(\epsilon T)\to0$.

For low entries no such transfer is needed. With $u,b'$ the actual conditional means of $U,B$, the expression
$$a(1-u-b')-\lambda m(1-u/\nu-cb')$$
is negative whenever $0\le u<.1$, $b'\ge0$. Its slope in $b'$ is negative and its value at $(.1,0)$ is below $-.22$. Drop all return payments and losses for these entries when proving the lower bound, then include this nonpositive term. This avoids any uniform miss-rate assumption.

## 4. Charging only real queries

For any binary query with conditional outcome probabilities $\pi$, and positive weights $w_{\rm hit},w_{\rm miss}$ of sum at most two, the entropy deficit is at least the conditional expected log weight. This follows by normalizing the weights and using nonnegative relative entropy. Use the following weights for queries assigned to high entries.

| Query | Hit | Miss |
|---|---:|---:|
| First, containing just one of the two members | $5/4$ | $3/4$ |
| Second, after that miss | $5/3$ | $1/3$ |
| First, containing both members | $5/4$ | $1/4$ |

A completed block earns a product of $5/4$ unless the assigned queries miss both members, in which case the product is $1/4$. This bad outcome requires $Z=1$, irrespective of padding and order. Relative to credit $a$ the loss is at most $\lambda Z$. The incomplete products are 1 and $3/4$, giving exactly the two stated penalties as upper bounds on lost credit. The entropy inequalities are summed in expectation. There is no conditioning on future assignments.

Apply §3, then Jensen to the first-probe deficits. For first-miss pairs the expected number of doubles before retesting is $vXT+o(T)$. To verify this, privately observe the double bit on each first miss in a separate analysis. Earlier records concern other triples. Given the public past, earlier private records and the current first miss, the pair under $Q$ has double probability $v$. The augmented chain rule and Pinsker cost $O(\sqrt{TD})$. Each retested pair loses at most one. The remaining pairs are isolated at the cut, so [CUT §1](CUT.md) with empty auxiliary list and no triple marks proves the result.

For the uniform numerical bound, the slope of $F$ in $V$ is negative. At $V=1-X$ the derivative in $X$ is $\log_2(X/(1-X))+v+\lambda m(1/\nu-c)$, positive from $.47$ onward. Evaluate at $.47$. See [test_distinct.py](test_distinct.py).

## 5. Rolling version

Instead use the process in [ROLLING](ROLLING.md) with optimal first queries and **only** immediate contractions of the first-miss pairs from these blocks. No activated triples or private splits are required. Count blocks and assignments on this transformed process until singleton termination. Take each $E$ from original positions, never from projected spares. The second mask may contain spares. Set $R=0$ in the bound. Here $L$ is the original minimax height.

True-query entropy deficits and contraction payments telescope as in ROLLING §2. Each original contracted pair projects to an independent spare of parameter $v$ under the reference. In §3 the only private observations are bits of earlier selected triples. If that triple's pair was contracted, conditioning on its observed bits can change the law of its spare alone at projection, because the pair was isolated. Given those spares, all other surviving original coordinates retain an increasing law after fixing zeros. The lower bound for an unrecorded original $E$ therefore persists, even when $A$ includes spares. The deletion count remains valid. Double probabilities transfer as in §4 by separately recording the projected spare bits. At singleton termination a still-due isolated pair must be double by symmetry. Its lost contribution is bounded by the terminal divergence in expectation, hence $o(T)$. No free items are required.

Statistics of this process cannot be taken from an arbitrary original tree. A contraction may change the subsequent optimal queries.

## 6. Scope and a consistency example

Take $T$ independent copies of a positive triple and a separate positive twelve-item pool. There are no initially free items. Use two different members of the larger pool as $E$ and the singleton $A$. On double hits test $u_1$ individually, then $u_2$ on a miss. Leave first-miss pairs untouched until all copies have been processed. Cut there and finish by individual testing. Every double hit has a complete assignment, and no first-miss pair is lost.

Under the reference each exterior item has marginal $e=p/(1-q^{12})$, and $\Pr(E=1,A=0)=qe$. Thus
$$X_*=\nu(1-e)=.4709386\ldots,\qquad V_*=h(1-e)+(\nu-h)qe=.3048806\ldots.$$
Condition on a mode of the total count. This costs $D\le\log_2(15T+1)$ and the aggregate frequencies approach $X_*,V_*$ by the ordinary divergence chain rule and Pinsker, since unused copies are reference-independent. In particular $F(X_*,V_*)>.0911994$ with one block per fifteen positions. No simultaneous near-fairness assumption is needed.

For an example with only positive triples and unused positions initially, replace the twelve-item pool by two unconditioned exterior items. The same calculation uses $e=p$ and gives $F>.0977822$ with one block per five positions. Neither example uses count redistribution at the cut.

Neither tree is asserted optimal. The main missing step is to prove adequate coverage or a compensating payment when assignments are missing. For example an optimal tree may learn the relevant bits indirectly, or a single query may be the only return for many blocks. The shared-item and distinct-item arguments are alternative local estimates. The same query cannot be paid twice.
