# Following distinct masks to termination

Unreviewed extension of [DISTINCT](DISTINCT.md). The two issues here are indefinite waiting and multiple returns in a single query. This argument replaces the waiting and query-assignment penalties by an explicit expression evaluated as the tree runs. It does not show the expression is small for all trees.

## 1. Process

Use the rolling process of DISTINCT §5. In particular every real query is an optimal first query on the current family. A first miss on a selected block is followed immediately by the isolated-pair reduction, pushing both laws forward. No other pairs are contracted. Continue to a singleton. Statistics refer to this process, not to a fixed tree before replacement of subtrees.

The starting reference $Q$ is the Bernoulli product of parameter $p=(3-\sqrt5)/4$ conditioned on positive clauses before imposing a count. The actual law $P$ is supported on the exact layer, with $D=D(P\Vert Q)=o(T)$ in bits. Select an expected $T\to\infty$ nonoverlapping blocks by the public history. Each is the first touch of an initially isolated positive triple. Its probes are $u_1\lor E$, then on a hit $u_2\lor A$, where $E$ is one live original exterior item, and the exterior OR $A$ excludes $E$. The expected first-miss and hit-miss counts are $TX,TV$. Write

$$
q=1-p,\quad \nu=\frac{q+q^2}{1+q+q^2},\quad
m=\frac{q^2}{1+q+q^2},\quad h=q(1-\nu),\quad
c=\frac{p}{h+p(\nu-h)},\quad v=\frac p{2-p}.
$$

Only entries with actual conditional first-miss probability at least .1 need monitoring. After a double hit at such an entry, register its triple in state 0. The following rules apply to **every** subsequent query, even the opening probes of other blocks. Use its actual tested positions before seeing its outcome. Deleted positions do not count.

| State and query | Hit weight | Miss weight | Action |
|---|---:|---:|---|
| 0, includes both $u_1,u_2$ | $5/4$ | $1/4$ | Finish |
| 0, no $u_3$, includes exactly one of $u_1,u_2$ | $5/4$ | $3/4$ | Finish on hit, move to state 1 on miss |
| 1, includes the remaining member of $u_1,u_2$ | $5/3$ | $1/3$ | Finish |

Use the first applicable row. If no row applies but $u_3$ occurs, close the registration as an exception, with the weights in §3. If no surviving member occurs, leave it alone. State 1 has one deleted zero, one remaining member of $u_1,u_2$ and the untouched $u_3$. A registration finishes at most once. No selection uses hidden mask values.

## 2. What can still be waiting at termination?

Let $K$ be the number of registrations still open at the singleton. Then

$$
\mathbb E K\le \frac{D}{-\log_2 q}.
$$

To see this, condition the reference on the public terminal history and fix all positions exterior to the still-open groups. In state 0 both opening hits are known, with no further test on the triple. If both masks are positive the original positive triple remains. If one mask is zero its corresponding member is forced to one. If both masks are zero then both first members are forced to one. The third bit is free whenever at least one member is forced. Thus every conditional atom is at most $q$.

In state 1 the zero arose on a negative query, which deletes the tested bits and leaves no coupling. Its corresponding opening mask must be positive. The remaining two positions are a positive pair or one forced positive and a free bit. Again every atom has mass at most $q$, since the largest atom of a positive pair is $q/(2-p)$.

For clarity, no live member of one still-open group can be a mask item of another. Prior use would prevent first touch. Later use would trigger the table and either finish the registration or delete the item on a miss. Deleted zeros in another mask are constants. First-miss projections act on disjoint fresh positions and never consume a surviving registered position. Its reference marginal can therefore be analyzed by fixing the exterior as above. The groups factor given the exterior. The largest reference probability of any specified joint residual assignment is at most $q^K$, also after averaging over the exterior.

At the terminal history the actual residual law is a point mass. Apply data processing to the public history together with the residual assignment, both deterministic functions of the initial assignment. The expected conditional divergence is at most $D$, proving the claim. This is an aggregate estimate. It does not say every path has few pending triples. It applies only at identification, not at an arbitrary early cut.

The rule on third members matters. If the first return deletes just $u_3$ and both masks were zero, the two remaining members are forced. Such a group could have reference atom one. It is excluded from the waiting estimate by the exception rule.

## 3. Many returns in one test

Put $a=\log_2(5/4)$, $b=\log_2(5/3)$, $\lambda=\log_2 5$, and $f(y)=1-H_2(y)$. For each exception use neutral weights $(1,1)$ by default. More generally choose weights $(2(1-z),2z)$ for any public prediction $0<z<1$ of the miss probability. The expected log payment at actual conditional miss probability $y$ is
$$r(y,z)=f(y)-d_2(y\Vert z).$$
Neutral weights give zero. One may use $z=y$ for a nonredundant query. In state 0 debit $a-r(y,z)$ for this closure, and in state 1 debit $b-r(y,z)$. Let $J$ sum these debits over the actual process. These debits can be negative.

At a query multiply all applicable hit weights into $H$ and all miss weights into $M$. Empty products are one. Optionally include one opening factor $(2(1-\theta),2\theta)$ if this is a first probe, using a fixed $0<\theta<1$. Set
$$C=(H+M)/2,\qquad \mathcal C=\sum_{\rm queries}\log_2 C.$$

Charge the query only once, with weights $(H/C,M/C)$. Their sum is two. By nonnegative binary divergence the conditional expected log of this normalized weight is at most $f(y)$. Thus the unnormalized log payments can be summed after subtracting $\log_2 C$ **once per query**. This calculation uses no independence among returning triples. It also allows a query to open a new block while processing earlier returns. All actions and weight choices are made before seeing the answer.

For example, with neutral opening and exception weights:

| Simultaneous contacts | $C$ | Debit in bits |
|---|---:|---:|
| Two ordinary state-0 single contacts | $17/16$ | 0.087463 |
| One state-0 single and one state-0 double | $7/8$ | −0.192645 |
| Two state-1 completions | $13/9$ | 0.530515 |

The first row costs less than dropping a whole state-0 payment of $a=.321928\ldots$. A favorable correction is possible because a double contact has weight sum strictly below two. A single very large query may still incur a large debit.

## 4. Bound

With $L$ the initial optimal height, the result is
$$
L\ge H(P)+T\big[vX+r(X,\theta)+a(1-X-V)
-\lambda m(1-X/\nu-cV)\big]
-\mathbb E(\mathcal C+J)-o(T).
$$

Here is the ledger. A true query pays its binary entropy deficit in height minus entropy. The first-miss pair contractions pay $vXT-o(T)$ in aggregate by the projected-double estimate of DISTINCT §5. The opening factors pay $Tr(X,\theta)$ in expectation, since the log payment at a fixed prediction is affine in the actual miss probability.

Before normalization a completed ordinary registration has weight product $5/4$ or $1/4$. The latter requires both $u_1,u_2$ zero on the original double hit. Let $Z$ denote that event at entry. Each completed registration therefore earns at least $a-\lambda Z$ in logs. An exception has prior product one in state 0 or $3/4$ in state 1. Its expected shortfall from $a$ is precisely the corresponding debit in §3. A still-open registration costs at most $b$ relative to $a$, absorbed by §2. Consequently only the initial joint-zero estimate is needed, not independence of contacts later.

Specifically, on monitored entries with first miss indicator $U$ and hit-miss indicator $B$, [DISTINCT §§2–3,5](DISTINCT.md) gives
$$\mathbb E\sum Z\le m\,\mathbb E\sum(1-U/\nu-cB)+o(T)$$
with the sums over those entries. This uses the original-position restriction on $E$. On unmonitored entries the conditional expectation of $a(1-U-B)-\lambda m(1-U/\nu-cB)$ is nonpositive by DISTINCT §3. Including it therefore weakens the lower bound. Combining these estimates proves the display. The separate uses of the initial divergence bound control errors that are each $o(T)$.

## 5. What the inequality buys

Take $\theta=1/2$ so a first probe can also serve earlier returns without paying an opening-factor correction. At $X=(2-p)/(4-p)$ and $V=(1-X)/2$, the bracket exceeds $.0925159$. For example if the only nonzero corrections are at most $.05T$ two-single collisions in expectation, with no exceptions, the result still exceeds $.08814T$ above entropy up to $o(T)$. The local target is $-\log_2(2(1-q^3))=.0877594\ldots$. The example is a sufficient condition, not a claim about the frequency of collisions.

Unlike the original disjoint-assignment estimate, there is no unmeasured cost for waiting until the end. The remaining charges are tied to specific queries. The proof does not bound the total correction for arbitrary trees, control the third-member exceptions, or prove enough eligible openings occur. See [test_terminal.py](test_terminal.py) for scalar and finite checks.

## 6. Guarding against rare large pools

For $\theta=1/2$ there is a useful option when a few queries touch many registrations. Keep all real queries, contractions and block choices determined by the original rolling history. Select queries for refinement before their answers, in expected number $J_*$. The added observations guide the accounting alone.

At a selected query inspect the OR of just its queried live members from **one** returning registration at a time. On a private hit the real answer is positive. On a private miss remove the tested members as zeros and continue through other registrations. If no inspected group hits, evaluate the residual pool, even if empty. Only evaluated contacts change registration states. Use neutral exception weights for these private inspections. A hit on a subset renders the full positive clause redundant. A miss on a subset fixes exactly those tested zeros for the refined history. Stop inspecting a registration within this query after processing all its queried members together.

The real unit cost is allocated to the first private hit or to the residual evaluation. A private node therefore has expected cost minus entropy $1-y-H_2(y)$. For raw hit and miss weights $H,M$ use the correction $C_{\rm priv}=H/2+M$, because the two masses $H/(2C_{\rm priv})$ and $M/C_{\rm priv}$ sum to one. The expected log of the raw weight minus $\log_2 C_{\rm priv}$ is at most $1-y-H_2(y)$. The largest correction factor for one registration with the specified weights is $3/2$. The exception debit per private node is at most $b$. The ordinary residual has no returns left to process.

The telescoping argument still holds. Given the refined past, the old continuation solves the restricted family. At an actual first-miss contraction the new pair is isolated also in this family, since the private splits concerned only older registrations. The projection of every such restriction lies in the original projected family. Thus its entropy loss is bounded by the same orientation calculation, and one may use the original minimax height decrease along with the refined conditional entropies. The actual joint-zero and first-miss totals were proved without the extra observations and have not changed. The waiting proof applies in the refined history: unexamined live members enter no extra constraint when the full answer was implied by an inspected hit. The actual terminal state is still a singleton.

If $K_*$ groups were inspected, each had conditional reference hit probability at least $p$ since it contains a live original position. Other coordinates, including spares, can be fixed first. As in [POOLS §4](POOLS.md), the binary variational bound gives
$$\mathbb E K_*\le (D+J_*)/[-\log_2(1-p/2)].$$
There is at most one private hit per refined real query. Hence the total expected debit at the selected queries is at most
$$
\frac{\log_2(3/2)+b}{-\log_2(1-p/2)}(D+J_*).
$$
In particular $J_*=o(T)$ cannot cause a linear **direct** debit regardless of pool size. All later contacts must still be evaluated in the refined history. This bound does not make frequent collisions or later exceptions negligible.
