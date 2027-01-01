# Expected adaptive testing on a known weight layer

Unreviewed AI-assisted research draft. This is an average-case result. The HHW worst-case asymptotic question remains open. No claim of priority.

## Statements

Let E(n,d) be the minimum expected depth of a zero-error adaptive OR tree under the uniform law on d-subsets of n labels, with d known. Put

$$p=d/n,\qquad q=1-p,\qquad p_*=(3-\sqrt5)/2,\qquad R(p)=p+1/(2-p).$$

* On each compact subinterval of $[.276,p_*)$, we obtain $E(n,d)=nR(p)+O(\log(n+1))$. In particular $E(3d,d)=14d/5+O(\log(d+1))$.
* On each compact subinterval of $(p_*,.5]$, we obtain $E(n,d)=n-O(\log(n+1))$.
* For $d=p_*n+O(1)$, we obtain $E(n,d)=n-\Theta(\sqrt n)$.

Logs are base two except for ln. The bounds include unrestricted adaptive trees. Randomization cannot improve average cost since one can fix the random seed.

The pairing comparison was motivated by [Mergen's preprint](https://www.gokhanmergen.com/agentic-information-theory/papers/unrestricted-pairwise-group-testing.html) on expected cost under independent defects. See also [Ungar](https://doi.org/10.1002/cpa.3160130105) and [Aldridge](https://arxiv.org/abs/1901.09687) for background. We use none of their converses. The uniform law on a single layer can make tests informative in ways the independent model excludes.

## Upper bounds

Scan a fixed ordering. Test the next pair, then its first item on a hit. After a defective first item put the second back at the front. Resolve a final singleton individually. The run lengths of goods before each defective and after the last are a uniform weak composition of n-d into d+1 parts. A run of length j contributes $\lfloor j/2\rfloor$ pair misses. Each defective costs at most two further tests and the last run may cost an extra singleton. Since a given run reaches length k with probability at most $q^k$ by sampling without replacement, the expected depth is at most

$$2d+(d+1)q^2/(1-q^2)+1=nR(p)+1/(1-q^2).$$

Individual testing costs at most n. At the transition test all but $m=\lfloor n/2\rfloor$ items individually, then choose between the two procedures according to the remaining count K. With probability bounded below, $mp_*-2\sqrt n\le K\le mp_*-\sqrt n$. Indeed Stirling's bounds in $\binom{m}{K}\binom{n-m}{d-K}/\binom nd$ give order $n^{-1/2}$ per integer in this interval (the linear entropy terms cancel and the quadratic remainders are bounded). Since $R(p_*)=1$ and $R'\ge1$, the pair procedure saves order $\sqrt n$ there in conditional expectation.

## Two histories

Take a finite tree and compare the true law to independent Bernoulli p labels, called the reference. For the transition proof use $p=p_*$ even under bounded rounding of d. The reference probability $\rho$ of the required layer is of order $1/\sqrt n$ by Stirling. Stop the reference process on reaching a branch outside the tree.

We may refine a large test by inspecting successive disjoint batches until the first hit or exhaustion. Only the original answer determines the next original test. The public history for analysis includes batch answers. We later subtract one per continuation to charge just one probe per original test. Under the conditional reference law maintain three parts.

* Free labels are independent p-bits.
* Pending pairs are disjoint, each two independent p-bits conditioned on a hit.
* The exterior is a product law restricted by positive clauses, with known values allowed.

These parts are mutually independent under the reference. Initially all labels are free. Use just public reference information to delete fixed goods and recognize forced tests. A forced answer may be skipped for lower bounds. In particular a pool containing both members of a pending pair is forced. Use the following operations.

1. On two free labels alone create a pending pair on hit and remove both as known goods on miss.
2. On a singleton from a pending pair, remove that pair. A hit leaves its mate free. A miss fixes the mate defective.
3. On a free singleton remove it.
4. Otherwise transfer each touched free label and each touched pending pair **in full** to the exterior and condition on the answer. Remove known goods and simplify the positive clauses. Fixed exterior defectives can be retained as constants.

The first three operations remove known statuses from further accounting, keeping their values in the history. These rules prove the reference factorization by induction. A second, hidden history additionally reveals every transferred word at its transfer, so the entire exterior is known there. This information never chooses the operations. Under the hidden reference the free and pending parts still have the same laws. Under the true law they are conditioned on their remaining total.

For each history separately the sum in expectation of the one-step conditional relative entropies (true versus reference) is at most $\log(1/\rho)$ by the chain rule. This includes the divergence of the residual full word given the history if it is revealed at termination. Indeed the two input laws differ by conditioning on a single event. The two budgets may both be used, each once.

## Charges on actual words

Below the transition, including its rounded boundary case with parameter $p_*$, put $r=R(p)$ and give a free defective and a free good charges

$$D=r+qR'(p),\qquad G=r-pR'(p).$$

Above the transition put $r=D=G=1$. Charge a pending pair $1+D$ for two defectives and $1+G/2$ for a single defective. For the exterior use the negative log of its conditional reference probability for the actual exterior word, minus c per remaining exterior good. The value of c is given below. Write V for total charge. Initially $V=nr+O(1)$ by exact weight. At a true leaf the expected V is at most $O(\log(n+1))$. In fact the public history identifies the word, so its remaining reference surprisal is paid by residual relative entropy. Every free or pending atom has probability bounded away from one. Thus their bounded charges and the exterior surprisal are dominated by a constant times that same surprisal.

Our local expression is $1+V_{\rm after}-V_{\rm before}$, less one for any miss that triggers a continuation batch. Its sum is bounded above by original depth plus final minus initial charge.

## Canonical operations

Use the hidden history. In operation 2 the orientation of a pair with a single defective is fair even after conditioning on the total. Thus expected local expression is exactly zero for either possible pair weight.

For operation 1 below the transition, write X,Y for the two defective indicators. Direct substitution gives the local expression

$$\frac{(X-p)(Y-p)}{(1+q)^2}.$$

Let f be the number of free labels and b the number of pending pairs before this probe. The conditional expectation is at least $-1/[2(f+b-1)]$. To see this, the remaining total above b is a fixed number of selected slots among f free indicators and b indicators of double-defective pairs. Their odds, after removing the common factor $p/q$, are 1 and $1/2$. The two free indicators have equal means. Their covariance is at least $-1/[2(f+b-1)]$ by the calculation below. The squared difference of their common mean from p is nonnegative.

For weighted subsets of N slots with weights 1 or $1/2$, let $\Delta_i$ be the increase of the inclusion probability of i when size changes from $s-1$ to s. With elementary symmetric sums e (superscript omits i, out-of-range sums zero),

$$\Delta_i=\frac{w_i[(e_{s-1}^{-i})^2-e_s^{-i}e_{s-2}^{-i}]}{e_s e_{s-1}}.$$

The bracket expanded in another weight $w_j$ has nonnegative coefficients by log concavity of the elementary sums on the rest. Explicitly the middle coefficient is $e_{s-1}e_{s-2}-e_se_{s-3}$ on those remaining slots and the other two are adjacent log-concavity differences. Log concavity follows inductively since replacing $e_i$ by $e_i+w e_{i-1}$ has the same three-coefficient expansion. Interchanging i,j changes each weighted term by a factor at most two. Thus $\Delta_i\le2/N$ since the increments sum to one. Conditioning on X changes the selected size on the other $N=f+b-1$ slots by one, giving covariance $-\operatorname{Var}(X)\Delta_Y$ (zero if X is fixed).

The integer $2f+3b$ never increases and falls strictly on each of operations 1 through 3. The harmonic sum of these losses is $O(\log(n+1))$.

Operation 3 has expected reference slack $1-r$ and is identically exact when $D=G=1$. Above the transition operation 1 has reference slack $p-q^2$. On a compact interval strictly on the relevant side, the positive slacks absorb errors of changing the answer law by Pinsker and the hidden entropy budget. For operation 1 above the transition the local expression is -1 on two goods, 1/2 on a mixed pair and 1 on two defectives. The transfer must also control the conditional one-item marginal. Let Q be the conditional chance of a free good and m the chance of both good. The conditional slack is $1-Q-m$. By the same covariance estimate, $Q\le\sqrt m+1/\sqrt{2(f+b-1)}$. Further $\sqrt m\le q+|m-q^2|/q$. The inverse square-root error is absorbed by half the positive slack except at bounded clock values. The rest uses only the answer discrepancy. In all such absorptions use $C\sqrt K\le\epsilon+C^2 K/(4\epsilon)$ for a conditional divergence K and fixed positive slack allowance $\epsilon$.

## Ordinary contacts and batches

Use $h$ for binary entropy. Take batch threshold B and price c as follows.

| Range | B | c |
|---|---:|---:|
| Below or at transition, $q\le .700$ | 6 | .030 |
| $.700<q\le .722$ | 6 | .025 |
| $.722<q\le .724$ | 6 | .023 |
| Above transition | 5 | .030 |

For width at least $2B$ after initial simplification, partition into widths B through $2B-1$ (take B until the remainder fits). Charge a continuation only for nonfinal misses. A batch miss cannot force additional goods on the remaining disjoint batches in the reference. If it forces a defective giving a trivial hit later, count that batch as one probe with no state change. Its predecessor already paid the continuation. Empty or initially forced original tests need no work.

Let w be the current batch width, k the number of free bits and l the number of pending pairs touched in operation 4. The reference miss probability u is at most $q^w/(1+q)^l$. Each pending contact misses with probability $q/(1+q)$, and exterior positive clauses can only reduce the chance that all tested exterior labels are good by positive association. This last fact follows by conditioning successively on independent bits, using that two increasing events have nonnegative covariance.

Put

$F=r-h(p)+cq,\qquad P=1-h(1/(1+q))+(F+cq)/(1+q).$

The ordinary local expression in reference expectation is at least

$1-h(u)+(cw-\mathbf1_{w\ge B})u-kF-lP.$

Indeed transferring an object adds its reference surprisal minus c times its good count and removes its word charge. The mean losses are F and P since a pending pair has entropy $h(1/(1+q))+h(p)/(1+q)$ and expected $2q/(1+q)$ goods. Conditioning the enlarged exterior adds the log probability of the observed answer and refunds cw on a miss. Only tested goods are fixed on a miss, since the remaining conditions are positive. A lone exterior test pays a positive margin too. For width one the lower bound $1-h(u)+cu$ has a strictly positive minimum on $[0,1]$ uniformly in the listed c.

For $2\le w<2B$, the finite check below gives slack at least .00004. Under the true law the expected errors in this calculation cost at most half the fixed slack per probe plus $O(\log(n+1))$ in total. Here are the details.

* The transfer terms are bounded functions of at most 22 bits. Their reference means depend only on the publicly chosen types. Use Pinsker with the hidden one-step divergence, since those bits are disclosed then.
* For the answer term use the public one-step divergence K. With true miss probability v, the expected log probability is $-h(v)-K$. The refund and continuation change by $O(\sqrt K)$ by Pinsker. Also $|h(v)-h(u)|=O(\sqrt K)$ uniformly. Indeed $-s^2\log(s^2)$ has bounded derivative on [0,1]. The squared distance between the two vectors of square roots is at most $(\ln2)K$ by Jensen applied to the log of the square root likelihood ratio and $-\ln x\ge1-x$.
* Apply the previous square-root absorption to both errors and sum the two budgets. No independence under the true public posterior is being assumed.

Consequently, uniformly on the indicated compact subintervals away from the transition, the expected depth is at least $nr-O(\log(n+1))$ plus a fixed positive constant times the expected number of ordinary contacts, also counting free singletons below the transition or free pair openings above it. This stability statement refers to the specified refinement after skipping forced tests. In particular an asymptotically optimal sequence in any such subinterval has only $o(n)$ such contacts in expectation.

## At the transition

Only operation 3 needs another argument. Its reference slack vanishes, and its true conditional error is at most a constant times the square root of its hidden one-step divergence. Stop the hidden history at the first clock $2f+3b<m$ or termination, for each dyadic $m=1,2,4,\ldots$ up to $2n$. At that stop $1+2f+3b\ge(m+1)/34$ since each probe removes at most 33 clock units. Reference histories outside the tree also stop at exit.

The stopped likelihood ratio of true to reference equals the conditional reference probability of weight d divided by $\rho$. Given hidden history, the remaining weight is a constant plus independent binomials with f trials of parameter p and b trials of parameter $p/(2-p)$ (the extra defectives in positive pairs). Its largest atom is $O((1+2f+3b)^{-1/2})$ by Stirling on the larger binomial. Thus the entropy budget up to this stop is $O(1+\log(2n/m))$. There are at most $2m$ free singletons while the clock lies in $[m,2m)$. By Cauchy-Schwarz their total expected error is $O(\sqrt{m(1+\log(2n/m))})$. Summing the geometric bands costs $O(\sqrt n)$, as needed.

## Reproducing the local checks

Run `python -B -m unittest test_layer_average`. The rational certificate covers q by cells $[a,b]$ of width .001, extending the transition endpoints outwards in each calculation. Bound F by its larger endpoint value using convexity, then use $1-h(1/(1+a))+(F_{\max}+cb)/(1+a)$ for P. For each l use the largest possible k since F is nonnegative, excluding the pure free pair. For nonnegativity below the transition, expand $(1+q)(R-h(p))=1-h(q^2)+(1-q^2)[1-h(1/(1+q))]$. Above it use $h(p)\le1$. Apart from width two with no pending contact, the upper bound $u\le b^w/(1+a)^l$ is below .39 and the expression decreases up to that endpoint. For the exception use the global quadratic lower bound on $1-h$ minimized together with the linear term. The test uses positive series bounds on entropy and verifies the grid arithmetic, not the full probabilistic argument.
