# Charging intervening misses in the return matching

**Follow-up.** [REUSE_GATE](REUSE_GATE.md) bounds a subset of
wing returns using the first ordinary contact with x, a or y.

**Unreviewed conditional research draft.** Keep the hypotheses and
public graph of [REUSE_MATCH](REUSE_MATCH.md), including the full
record of [REUSE_EXACT](REUSE_EXACT.md). The four counts below
include **every** tracked return, even if negative answers cleared
all its peers. No bound on OR width is needed.

## Claim

Use a deterministic horizon of $T=O(H)$ observations including
private OR feedback, padding stopped paths with idle steps.
After an A opening hit track peers x,b in its fresh block. After
a pendant opening hit track x. Count a peer until the first
intervening miss containing it or until retirement, whichever
comes first. Exclude the interval's opening and return queries.
Intervals and retirement decisions must be predictable, and
tracked blocks must have disjoint labels.

In addition require that at each public history under Q, changing
any currently tracked zero to one preserves feasibility and
multiplies the configuration weight by $z=.235$.
This applies to product Gibbs inputs with upward native clauses
and ordinary OR evidence. Past hits survive the change, and
past misses exclude none of the tracked positions from being one.
A disclosure fixing a peer to zero must count as a clearing miss.
Arbitrary extra conditioning can break this hypothesis.

Let $a_t,b_t$ count distinct tracked peers in query t from A and
pendant openings respectively. Put

$$
n_t=a_t+b_t,\qquad W_t=.057105a_t+.06605b_t,\qquad
q_t=Q(\text{miss at }t\mid\text{public history and query}).
$$

Use zeros for idle steps. With expected counts under the exact
law P and the original five-row maximum matching size $\nu$,

$$
.00638N_{AA}+.11421N_{AP}+.02810N_{PA}+.06605N_{PP}
\ \le\ \mathbb E_P\left[\nu+\sum_t W_t q_t\right]+o(H).
$$

Evaluate q on the history actually visited under P. In particular
one can replace each $W_tq_t$ by $W_ts^{n_t}$ with $s=1/(1+z)$.

## Paying the difference

First use actual miss indicators $M_t$ in place of q. Apply
REUSE_MATCH simultaneously to the original rows. For each
realized return compare its desired price with the price in that
table, using zero when absent.

* AA with any clearing needs .00638 more.
* AP with one clearing needs .04816 more. With two it needs
  .11421, exactly twice .057105.
* PA or PP with x cleared needs .02810 or .06605 more.

Each first clearing pays its own coordinate's share from
$W_tM_t$. A miss can pay for several peers. No peer pays twice
and abandoned openings merely add slack. This is a pathwise
comparison of coefficients before taking expectations. The
matching bound itself is in expectation.

## Transfer without truncating wide queries

Fix the history. Starting with all n queried peers zero, turn
on any subset of them. The images for different subsets are
disjoint and each map is injective. Summing weights gives
$q\le Q(\text{all n zero})\le (1+z)^{-n}$. There is no
independence assertion about the posterior.

Write $c=.06605$, $k=\ln(1+z)$ and take $0<\lambda\le k/(2c)$.
Conditional on the public history and query,

$$
\ln E_Q e^{\lambda W(M-q)}
\le q(e^{\lambda W}-1-\lambda W)
\le \tfrac12\lambda^2 c^2 n^2 e^{-kn/2}
\le C\lambda^2 .
$$

The first step uses $\ln(1+x)\le x$, the second the exponential
Taylor remainder. The supremum defining C is finite. Iteration
bounds the log moment of the sum by $CT\lambda^2$. For
$S=\sum W_t(M_t-q_t)$, Jensen applied under P to
$e^{\lambda S}/(dP/dQ)$ gives

$$
E_P S\le \delta\ln(2)/\lambda+CT\lambda,
\qquad \delta=D_2(P\Vert Q)=o(H)
$$

where divergence is in bits. Divide by H, take a limsup at fixed
lambda, then send lambda to zero. This gives the required one-sided
error even when individual W are unbounded.

## Costs visible before a query

Set $I_t=1$ if a query omits the corresponding source and
touches a for some intervening A block or y,a,b for some
intervening pendant block, taking the union over live intervals
regardless of peer clearings. Otherwise set it to zero. This
predictable superset of possible neighbors gives
$\nu\le\sum I_t(1-M_t)$. The bounded transfer in REUSE_EXACT
therefore allows the entire right side to be replaced by the
expected sum of

$$ I_t(1-q_t)+W_tq_t $$

plus $o(H)$. When I is zero this is at most .11495, attained
as an upper estimate by rounding $5cs^5$ up. When I is one
the cost is at most 1 for $n\le15$ and below 1.004712 for all
n. Indeed the forward difference of $(cn-I)s^n$ divided by
$s^n$ is decreasing affine in n, changing sign at the integer
maximizers 5 and 20 respectively.

For an ordinary test with an independent fresh recipient of type j
outside the tracked peers, $q\le m_js^n$ by the same injection
with that recipient zero. The miss floors .467 and .468 thus
allow at most two peers on a wing test and one on a pendant test.
[Exact checks](test_reuse_clear.py) verify these comparisons,
the discrete maxima, local OR restrictions and every price gap.

This gives an alternative to [exposing winners](REUSE_POSITIVE.md)
when the public graph has few matchable hits. It still allows a
linear supply of both matches and clearings. No general bound
on that supply in optimal trees or new HHW ratio follows here.
