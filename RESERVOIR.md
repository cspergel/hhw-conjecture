# Sharing the count change across free items at a cut

Unreviewed extension of [CUT.md](CUT.md). The idea of replacing the law of a spare after a pair contraction and balancing the count across other components comes from [Wu and Peng](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/8a584249f9492c7b6376982314318b81758edd27/main.tex). Here the balance is done once at a common cut using unconstrained bits. The resulting conditional bound leaves the timing and disclosure penalties in place.

## 1. Statement

Take a finite OR tree of worst-case depth $L$ identifying the members of an exact-size layer of a family given by positive OR clauses. Let $P$ be any law on this layer and $Q$ the independent Bernoulli($p$) law conditioned on the clauses before imposing the count, with $p=(3-\sqrt5)/4$ and $q=1-p$. Write $D=D(P\Vert Q)$ for relative entropy in bits. All logarithms are binary except $\ln$.

Use a prefix-free cut meeting every path, with transcript $Y$ of length $\ell$ and optional auxiliary OR answers $M$ to queries specified by $Y$. At each cell $\alpha=(Y,M)$ delete forced zeros. Among the residual clauses select $R$ isolated positive pairs and $I$ isolated positive triples. Also select $F$ surviving free items occurring in no clause. All these choices are functions of the cell. Require isolation and freedom before imposing the exact count, deleting only redundant requirements. In particular the selected components are independent of one another and of the rest under $Q$ conditional on the cell. These choices and their sizes may vary across cells.

Define
$$
v=\frac{p}{2-p},\qquad \delta=\log_2\frac{2}{2-p},\qquad
m=F+R,\qquad s=\frac{pF+vR}{m}.
$$
When $m=0$ put $s=p$, and set fractions with numerator and denominator both zero below to zero. Let $d_2$ denote binary relative entropy. The payment per cell for the pairs will be

$$
G(R,F)=\delta R-m\,d_2(s\Vert p).
$$

The following finite estimate uses expectations under $P$. Set
$$
A=\ln 3+D\ln 2,\qquad
J=D+\log_2(1+\mathbb E m)+\frac{A}{vq\ln 2},\qquad
C=\frac{p-v}{vq\ln 2}.
$$

**Claim.**
$$
L\ge H(P)+\mathbb E\ell-H(Y)-H(M\mid Y)
+\mathbb E[G(R,F)+.038 I]-2J-C\sqrt{A\,\mathbb E R}.
\tag{1}
$$

## 2. Exact count after contraction

Fix a cell of positive $P$-probability. Write $P_\alpha,Q_\alpha$ for its conditional laws. Let $d$ be the remaining required count after deleting known zeros. Contract the $R$ pairs, fixing one defective per pair and leaving one bit per pair equal to the indicator of a double. The $m$ positions consisting of these spares and the chosen free items form the reservoir. Write $X$ for everything else after contraction. Under the projection of $Q_\alpha$ the reservoir count $S$ sums $R$ independent Bernoulli($v$) bits and $F$ independent Bernoulli($p$) bits. Its mean is $ms$. Under $P_\alpha$ it must equal $t=d-R-|X|$, where $|X|$ counts ones.

Use the following three laws after contraction.

- $P'$ keeps the marginal of $X$ under $P_\alpha$ and, given $X$, draws the reservoir uniformly at count $t$. This is feasible since the original projection realizes that count and the reservoir bits are free.
- $Q'$ keeps the marginal of $X$ under $Q_\alpha$ and independently draws $m$ Bernoulli($s$) bits.
- $Q^*$ uses the same law as $Q'$ with parameter $p$ in the reservoir.

When $m=0$ these rules leave only $X$, with $t=0$ on the actual support.

The continuation depth at this cell is at least
$$
R+H(P')-D(P'\Vert Q')+.038 I.
\tag{2}
$$
With a good left, use the [isolated pair lemma](DRAFT.md) successively, then the square-root bound of [CUT §1](CUT.md) with $Q'$ on the contracted family. The isolated triples retain their reference law. If no good remains, $P'$ is concentrated on all ones. In that case $D(P'\Vert Q')\ge R+.038 I$ since $s\le p<1/2$ and the all-one atom on each marked triple has probability below $1/2$. Thus (2) needs no contraction in this exceptional case.

All original feasible atoms in the cell have the same $Q_\alpha$ mass $a_\alpha$, by the exact count. Replacing the factor $p^2/(1-q^2)$ or $pq/(1-q^2)$ for a particular pair pattern by $p$ or $q$ multiplies its mass by $2-p$. Every contracted exact atom used by $P'$ therefore has $Q^*$ mass $(2-p)^R a_\alpha$. Consequently
$$
R+H(P')-D(P'\Vert Q')
=-\log_2 a_\alpha+\delta R
-\mathbb E_{P'}\log_2(Q'/Q^*)-2D(P'\Vert Q').
$$
Averaging the first term gives at least $H(P\mid Y,M)$, by nonnegativity of the conditional divergence. It remains to bound the last two terms.

## 3. Cost of changing the law

For $m>0$, Hoeffding gives
$\Pr_{Q_\alpha}((S-ms)^2/m>z)\le2e^{-2z}$ for $z\ge0$. Integrating the tail gives $\mathbb E_{Q_\alpha}\exp((S-ms)^2/m)\le3$. The same bound holds for $m=0$ by convention. Extend the observation map arbitrarily off the exact layer along the tree, giving unused cells statistic zero. Applying the entropy variational inequality to the full assignment with this cell-dependent statistic yields

$$
\mathbb E_P[(t-ms)^2/m]\le A.
$$

Indeed tilting $Q$ by the exponential of the statistic and applying nonnegativity of divergence yields the bound in natural units. Here $S$ is defined for every assignment in the cell, even off the exact layer.

By the chain rule, the divergence for $X$ averaged over cells is at most $D$. Conditional on $X$ the remaining divergence is minus the log of the binomial $(m,s)$ probability of $t$. This is at most
$$
\log_2(m+1)+m\,d_2(t/m\Vert s)
\le \log_2(m+1)+\frac{(t-ms)^2}{m vq\ln 2}
$$
for $m>0$, since $t$ is a mode at parameter $t/m$ and $\ln u\le u-1$. The divergence is zero for an empty reservoir. Jensen's inequality now gives $\mathbb E_\alpha D(P'\Vert Q')\le J$.

Finally
$$
\mathbb E_{P'}\log_2(Q'/Q^*)=
m\,d_2(s\Vert p)+\mathbb E_{P'}(t-ms)\log_2\frac{s q}{(1-s)p}.
$$
The absolute log-odds difference is at most $C R/m$ by the mean value theorem on $[v,p]$. Cauchy–Schwarz and $R^2/m\le R$ bound the average absolute correction by $C\sqrt{A\,\mathbb E R}$. Adding prefix length and using $H(P\mid Y,M)=H(P)-H(Y)-H(M\mid Y)$ proves (1).

## 4. Three free items per retained pair

With $F=0$, $G(R,0)=vR$ since $d_2(v\Vert p)=\delta-v$. By convexity of $d_2(\cdot\Vert p)$, adding free items never decreases $G$. When at least $3R$ free items are available in every cell of positive $P$-probability, choose exactly $F=3R$. Then
$$
G(R,3R)=\gamma R,\qquad
\gamma=\delta-4d_2((3p+v)/4\Vert p)>.13602170.
$$

Use the first-touch three-probe pattern, near-fairness conditions and retained components of [CUT §§2–3](CUT.md). Write $T$ for the expected number of counted blocks, tending to infinity, with $D=o(T)$. As $\mathbb E R\le T$ and $m=4R$, the errors in (1) are $o(T)$ without a population-size condition. Apply the same sparse inspection estimates to the indicators of the two pair events themselves, instead of their double-defective subevents. Their reference probabilities are $\mathbb E U$ and $nz$ in CUT notation. These indicators are bounded observations of the same inspected bits, so the transfer argument is unchanged.

At the target $x=(2-p)/(4-p)$, the resulting coefficient is at least
$$
1-H_2(x)+\gamma x+
\min\bigl\{.038 e_0,\ .038j_0+\gamma n z_0\bigr\}>.0716535
$$
using the constants of CUT §3. Each component discarded through retesting costs at most one unit. Thus

$$
L\ge H(P)+.0716535\,T-H(M\mid Y)-\mathbb E R_{\rm lost}-o(T).
$$

**Allowing shortages.** If $F_*$ free items are available, use $F=\min(F_*,3R)$, so $m\le4R$. For fixed $R$, $G$ is concave in $F$ because the subtracted term is the perspective of convex binary divergence. Equivalently, mixing two reservoir sizes mixes their means with weights proportional to the sizes. The chord between $0$ and $3R$ gives
$
G(R,F)\ge\gamma R-\frac{\gamma-v}{3}(3R-F_*)_+.
$
A discarded pair costs at most $\gamma$ and a discarded triple costs $.038<\gamma$. Therefore a version without the uniform free-item assumption is
$
L\ge H(P)+.0716535\,T-H(M\mid Y)-\gamma\,\mathbb E R_{\rm lost}
-\frac{\gamma-v}{3}\mathbb E(3R-F_*)_+-o(T).
$
The shortfall is measured on retained pairs. For example, with negligible disclosure and retesting costs, an expected shortage at most $.10T$ still leaves a coefficient above $.07063$. This does not follow from a bound on the average number of free items alone.

The no-loss coefficient exceeds the 0.070581… local variable-spare benchmark of Wu and Peng **under stronger hypotheses**. The argument leaves open the existence of suitable cuts, availability of free items, control of retesting and disclosure, and unrestricted protocols. Even sending $F/R$ to infinity in the displayed numerical coefficient gives only about 0.076011, below the golden-point target of 0.087759. No improvement of the global minimax ratio is claimed.

## 5. Two free items using the residual triple bound

The finite estimate (1) retains the square-root coefficient. In the asymptotic application only, replace the residual triple argument in (2) by [ROLLING §4](ROLLING.md). This applies **after** the reservoir redistribution, without making assumptions about continued blocks in the projected subtrees. Indeed $\mathbb E I\le T$, and $\mathbb E D(P'\Vert Q')\le J=o(T)$ for $\mathbb E m=O(T)$. The rebalanced reference leaves the triples untouched. For cells with no good left the expected $R+I$ on those cells is $o(T)$ by the same divergence estimate, since their projected law is a point mass and each spare and triple costs at least one bit. Thus in the averaged inequality (2) the coefficient .038 may be replaced by .0518 with an $o(T)$ loss. The added credit replaces the previous one on the same triples.

For $k=2,3$, put $\gamma_k=G(1,k)$, choose $F=\min(kR,F_*)$, and apply the chord bound of §4. The resulting estimate is

$
L\ge H(P)+a_k T-H(M\mid Y)-\gamma_k\mathbb E R_{\rm lost}
-\frac{\gamma_k-v}{k}\mathbb E(kR-F_*)_+-o(T),
$

where valid rounded-down values are $a_2=.0709674$ and $a_3=.0724818$. They come from
$
1-H_2(x)+\gamma_k x+
\min\{.0518e_0,\ .0518j_0+\gamma_k n z_0\}.
$

For $k=2$ the no-loss margin above $\log_2(4/(4-p))$ is less than .00039 per block. Even a small disclosure cost could consume it. The common cut and pattern hypotheses in §4 remain essential. The stronger residual estimate is independent of the rolling **block** estimate, so adding the latter again would double count.

[test_rolling.py](test_rolling.py) checks the updated coefficients. [test_reservoir.py](test_reservoir.py) checks finite identities, count feasibility, exceptional cells and the numerical comparisons. It does not certify the asymptotic transfer or the general induction.

## 6. Why the three listed payments alone fall short

Keep the fixed-tree pattern and reference hypotheses of CUT. Consider only the score consisting of the three probe deficits and the three rows of CUT's table. Ignore retesting and disclosure losses entirely, pay every eligible pair the full $\delta$, and pay each surviving triple $w$. Do not count any later tests separately. This is an upper bound on that particular score, **not** on tree height or on what other proof methods can earn.

Let $j$ be the expected number of double mask hits divided by $T$. Then $j\ge j_0-o(1)$ by [REUSE](REUSE.md). The expected number of third-row pairs divided by $T$ is at most $n(e_0-j)+o(1)$. Indeed drop the requirement that $C$ hits. It remains necessary that $E=1,A=0,u_2=0$. Under each conflict-free inspection the probability of that event is $n(e-j_{\rm local})$, and $ne=n-\mathbb E U$ with $U$ the first miss. This is a bounded linear identity, so the same sparse transfer as in CUT applies. The first-row rate is $x+o(1)$. The second and third probe deficits sum to $o(T)$ by near-fairness.

Thus for $w\le\delta n$ the score per block is at most

$$
1-H_2(x)+\delta(x+n e_0)+(w-\delta n)j_0+o(1).
$$

At the residual payment $.0518$ the constant is below $.085780$. Even granting $w=\log_2(4/(4-p))$ hypothetically gives less than $.086907$, below $-\log_2(2(1-q^3))=.0877594\ldots$. This bound allows any number of free items. It uses no assertion that the upper envelope is attainable.

Consequently tuning only the reservoir size or the lower bound on the frequency of these three outcomes cannot close the gap at those prices. A possible next target is a separate charge for the exterior tests that establish the masks. It must be derived from previously unused deficits or another disjoint resource to avoid counting the same information twice.
