# Paying for part of a large return query

Unreviewed extension of [FIRST](FIRST.md) and [JOINT](JOINT.md). This resolves the local seven-return example in FIRST §5 by changing which registrations pay for the query. It gives sufficient conditions for arbitrarily large pure first-return pools, including heterogeneous product laws and certain shared masks. No independence of arbitrary adaptive histories is claimed.

## 1. Rules

Keep JOINT's rolling process, live masks, openings, notation and original state-0 value $a-\lambda Z$ with $a=.22146,\lambda=1.215$. Give a state-1 pair label $L$ and value $B(L)-LZ$. Ordinary misses use $L=\lambda$. Some private misses below use $L=2.24$. The label is fixed until retirement.

Use JOINT §7's private refinement. Before answering a pure first-return query of size at least six, select a subset and inspect the OR of just its queried members. A hit settles the query and closes only those selected. A miss moves just those selected to state 1 and we repeat on the residual pool. For one to five remaining first returns use the ordinary JOINT or FIRST calculation including padding. For zero remaining, the full unit cost is available for the padding, even if empty. For pure second returns use §4 below. Keep earlier rules for mixed groups with ordinary labels only. Count other contacts as exceptions if no rule applies.

Selection depends on the refined history before the subanswer, without any sparse inspection records. The real tester sees only the real answer. A private hit implies the real positive clause even before imposing the count. A private miss fixes just the examined bits zero until the residual is evaluated. Untouched registrations therefore remain available. The real unit cost goes to the private hit or final residual, exactly once.

For a private group of $k$ first returns put $M=$ private miss, $y=\Pr(M)$ and $Z_i=$ both originally probed members zero. Its expected surplus is
$$
f(y)+(kB(L)-1)y-ka+
\sum_i[\lambda\Pr(Z_i)-L\Pr(Z_i,M)]. \tag{1}
$$
This subtracts the full subanswer entropy even on the zero-cost miss branch. Nonnegative surplus suffices. A private group is an analytical refinement, not a new test available to the tester.

The resulting JOINT bound keeps $.0880436T$ before exceptions and lower order losses, deducting $a$ per exceptional first registration and $B(L)$ per exceptional second registration in expectation. Counts refer to refined paths. The terminal estimate is unchanged since all prices are bounded.

## 2. The seven-return example

If two queried members jointly miss with actual conditional probability at most $.12$, inspect those two with ordinary labels on a miss. Their last sum in (1) is nonnegative. The remaining expression is decreasing up to $.12$ and exceeds $.023$ there.

In FIRST §5, a queried member misses with probability about $.314231$. Two independent members therefore miss together with probability below $.10$. The uniform fixed-count likelihood estimate there preserves the strict inequality after any feasible history of the other blocks. Inspect two, then on a miss use the ordinary five-return bound. On a hit the other five retain their registrations. This pays for the repeated problematic queries. It does not pay in advance for how the tester later revisits those five.

## 3. A four-or-six rule without identical marginals

Suppose the actual conditional law of the queried triples' pairs of indicators $(X_i,Z_i)$ is a product across registrations, where $X_i$ indicates that the queried member is zero. Write $s_i=\Pr(X_i)$ and $z_i=\Pr(Z_i)$. Assume
$$0\le s_i\le .73,\qquad z_i\ge .1338 s_i.$$
These marginal inequalities hold under the live conditional reference of JOINT §3. Indeed conditional on the tested mask being one, the opposite mask is one with probability $v\ge r$, so the ratio is $mv/[q-(q-\nu)v]\ge mr/t>.1338$ when defined. **The product assumption is additional.**

Take the four smallest $s_i$ if their geometric mean is at most $.6$. Otherwise take any six with geometric mean at least $.6$ (even the smallest six work). Use $L=2.24$ on a miss. Let $x$ denote the selected geometric mean so $y=x^k$. Since $Z_i$ implies $X_i$,
$$
\sum_i z_i(\lambda-L\prod_{j\ne i}s_j)
\ge .1338 k(\lambda x-Lx^k).
$$
Every multiplier is positive since $2.24(.73)^3<1.215$. The rest follows by arithmetic-geometric mean, including zero factors.

Using $B(2.24)>.72298$, (1) is at least
$$
f(x^k)+[k(.72298-.1338L)-1]x^k+.1338 k\lambda x-ka.
$$
This exceeds $.0015$ on $[0,.6]$ for four and $[.6,.73]$ for six. [The checker](test_batch.py) partitions at multiples of $.001$. The first two terms combined decrease since $x^k<1/5$ and the coefficient is below two. Use their right endpoint and the linear term's left endpoint. Integer powers certify the rounded logarithms.

It also suffices that the actual law on the chosen group is within total variation $10^{-5}$ of such a product with the stated geometric mean range. The entropy changes by at most $H_2(10^{-5})$, and all linear terms together by at most $18\cdot10^{-5}$ using the range of $\lambda Z_i-LZ_i{\bf1}_M$. The total is below $.0005$. These are actual-law tests. Small initial divergence alone does not establish them after adaptive conditioning.

## 4. Regrouping pairs with either label

A single second return is ordinary and pays by $\Pr(Z)\ge y$ and the definition of $B$. In larger pure second-return pools inspect two with distinct surviving masks if possible. If all masks agree inspect any two. Use a private inspection while more than two remain, otherwise an ordinary query with padding. Both labels close on either answer.

Let the two prices be $L,J\in\{1.215,2.24\}$, let $w=q/(2-p)$ and $S_d=p(2-p)^d/[q+p(2-p)^d]$. In the reference let $P_{ij}$ denote the joint surviving mask law. We need
$$
f(y)-\epsilon y+w[L\Pr(D_1)+J\Pr(D_2)]\ge B(L)+B(J),
$$
where $D_i$ indicates a positive mask and $\epsilon=1$ privately, zero ordinarily. Here $y\le w^2P_{11}$.

For distinct masks put $d=(L+J)S_1/(1+S_1)<\min(L,J)$. The two single flips give $P_{10},P_{01}\ge S_1P_{00}/(1-S_1)$. Thus the square bracket is at least $d+(L+J-d)P_{11}$. Even privately the margin is at least
$$wd+B((L+J-d)/w-1)-B(L)-B(J)>.0017.$$

For a common mask put $V=S_{2+\epsilon}$. In a private step at least three active pairs share it. Thus $P_{11}\ge V$ and the weighted term is at least $w(L+J)\max(V,y/w^2)$. The minimum occurs at $y=w^2V$ since the left derivative is negative and the right derivative positive. The margin exceeds $.00029$ for all label choices. For transfer use the convex combination of the two affine bounds cancelling the derivative there. Equivalently apply the fixed tangent of $f$ there. This completes the payment even after arbitrary regrouping in pure second-return queries.

## 5. A dependent case, six tested masks almost all on

This is a separate reference-law sufficient condition. For a chosen six let $H$ count their positive tested masks with multiplicity. Suppose $\Pr(H\le4)\le .005$ under the conditional reference, including after conflict-free earlier sparse records. This holds, for example, if five are forced positive by the pre-count clauses, or if six share one tested mask used by at least eight active state-0 triples. In the latter case flipping that live mask gives failure probability at most $1/(1+p/(qg^8))<.0032$. Use two extra specified active registrations as witnesses. The other two need not be in the query.

Use $L=2.24$ privately. Take the tangent of $f$ at $y_0=t^6$. With $\sigma=\log_2(y_0/(1-y_0))+6B(L)-1$, the constant part of (1) is now $1+\log_2(1-y_0)-6a$. We bound the remaining linear statistic
$$
\sigma y+\sum_i[\lambda\Pr(Z_i)-L\Pr(Z_i,M)].
$$
If $H=5$ a hit is certain and the statistic conditional on the tested mask pattern is at least $5\lambda mr$. If $H\le4$ it is nonnegative. If $H=6$, condition further on the exterior. With $j$ positive opposite masks counted with multiplicity the statistic is
$$
\phi(j)=mj(\lambda-L\nu^{j-1}q^{6-j})+\sigma\nu^j q^{6-j}.
$$
The seven values are increasing with increasing successive differences, checked in test_batch.py. Conditional on all tested masks on, the distinct opposite masks dominate independent bits of probability $r$ by sequential sampling, including any already fixed one. Repeated occurrences can only raise the expectation of this convex function compared with independent copies. Indeed for a multiplicity $d$ the chord between counts zero and $d$ majorizes the function at intermediate counts, with all other counts fixed.

Thus the expectation on $H=6$ is at least $A=\mathbb E\phi(\mathrm{Bin}(6,r))<.569$, also below $5\lambda mr$. Combining the cases gives margin at least
$$1+\log_2(1-y_0)-6a+A-.005 A>.0032-.005(.569)>0.$$
This argument needs neither a product law of the registrations nor identical mask marginals.

## 6. Scope of the transfer

The private subanswers and label selections are deterministic functions of the initial assignment and history, with ties fixed in advance. Use JOINT §6 for the reference comparisons in §§4–5, transferring only affine statistics. The actual-law rules in §§2–3 need no transfer. In every case entropy is charged on the refined history before the separate sparse inspections. For conflicts include the triples and relevant masks of any specified extra witnesses, including the third pair in §4. At most eight registrations with five positions each matter, hence at most eighty earlier potentially conflicting inspection coins per group. Only actually examined registrations have their triple bits recorded, never extra witnesses. Each registration is examined at most twice. Other unused positions of the large real query have no role in that private comparison. Thus the same sparse-inspection error remains $o(T)$.

This does not remove the need to check the rule afresh on every residual branch. A large pool can have correlated intermediate mask probabilities outside these sufficient conditions. Mixed contacts involving the new label, third members, and the supply of suitable openings remain open. Nothing here establishes a global lower bound at the conjectured endpoint.
