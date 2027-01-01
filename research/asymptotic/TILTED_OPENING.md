# Choosing a different number of positive triples

Unreviewed research draft. This sharpens the restricted opening in [Block gain](BLOCK_GAIN.md). Assume the first d tests partition 3d labels into triples on every path, possibly adaptively. Then

$$H\ge 2.9527489d-O(\log(d+1)).$$

This restriction is essential to the argument. The asymptotic conjecture remains open.

## Local prices

Use the reference proof in Block gain for disjoint positive triples with parameter p sufficiently near $.238$. Set $q=1-p$, $\alpha=1/(1+q+q^2)$ and $\beta=1/(1+q)$. Keep positive pairs after one-bit triple misses as described below. Set triple credit $T=.0172$, pair credit $P=.0131$ and coefficient $\lambda=1000$ on log ratios instead of two. The terminal deduction per pending object still exceeds its credit, since every pending word has conditional probability at most q. The resulting bound for t initial triples alone is

$$H_{\rm remaining}\ge\log N+Tt-\lambda\log(1/\rho).$$

Delete fixed goods and skip queries meeting fixed defectives. Track the exterior as product weights restricted by positive clauses after fixing labels. Each live padding label has marginal at least p by positive association. Put $C=2\lambda/((1+\lambda)\ln 2)$. Let k count touched pending blocks and r denote ordinary reference hit probability. For k below 20 enforce answers and retire touched objects unless indicated. Zero contacts cost nothing. As in Block gain, the local entropy deficit plus weighted divergence pays at least $C(r-.5)^2$.

* For k from 2 through 4 and from 5 through 19, $r\ge1-(1-\alpha)^k$. Substitute the smallest k in each range to pay respectively $4T$ and $19T$.
* A single pair gives $r\ge\beta$ and pays P. Two or more queried positions of one triple give $r\ge2/3$ and pay T.
* For a single triple touched in one position, retain the remaining positive pair on a miss. With true hit probability w the available amount including this rebate is at least
$$\frac{2}{\ln2}[(w-.5)^2+\lambda(w-r)^2]+P(1-w).$$
Minimizing in w gives
$$C(r-.5)^2+P\left(1-\frac{.5+\lambda r}{1+\lambda}\right)-\frac{P^2\ln2}{8(1+\lambda)}.$$
Either $r=\alpha$ or $r\ge1-(1-\alpha)q$ by independence and live exterior padding. At $p=.238$ both endpoints give more than T and the quadratic is increasing on the padded interval.
* At $k\ge20$ ignore hits and enforce misses retiring touched objects. The miss ratio is bounded by $(1-\alpha)^k$, so after paying the expected drop we have at least
$$1-(1+\lambda)\log\left(1+((1-\alpha)^\lambda 2^T)^{20/(1+\lambda)}\right)>0.$$

All the numerical inequalities hold strictly at $.238$ and hence throughout a fixed neighborhood.

## Opening

Let $p_0=.238$, $x_0=p_0/(1-p_0)$ and $s=1-p_0+p_0^2/3$. Force t hits with t nearest sd and miss the other triples. For large d this is feasible because $t<d<3t$. Center the t independent positive triples to have total mean d by solving $1-p+p^2/3=t/d$. The solution is within $O(1/d)$ of $p_0$ by the nonzero derivative. Thus the prices apply and $\rho\ge1/(3t+1)$ by Block gain. With $x=p/(1-p)$,

$$\log N=\log\rho+t\log((1+x)^3-1)-d\log x.$$

Adding opening tests and substituting $p_0$ at bounded cost gives coefficient

$$1-\log x_0+s[T+\log((1+x_0)^3-1)]>2.9527489.$$

This still leaves a linear gap, and the logarithmic penalty has a large constant. Run `python -B -m unittest test_interleaved_gain` for checks.
