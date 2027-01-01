# Disjoint pools forced by a long positive history

Unreviewed research draft. This uses the exact-weight splitting comparison in [Linear triples](LINEAR_TRIPLES.md). A longest-path argument counts intersections of the actual residual pools. The result is conditional on the history type and does not settle the asymptotic conjecture.

## Two tests for a proposed strategy

Consider any feasible prefix for d defectives on 3d labels in a tree of height at most 3d. Let z be the number of distinct items removed by w negative answers. Suppose $z\le .30d$ and $w\ge z/3$. Delete all z goods from the positive pools. For sufficiently large d the following hold.

* At $\lfloor .77d\rfloor$ positive answers, if at most $d/4000$ residual pools have size below three, more than $.50d$ pairwise disjoint residual pools of **exactly** three items can be selected.
* At $\lfloor .88d\rfloor$ positive answers, if all residual pools have size at least three, more than $.54d$ pairwise disjoint residual pools can be selected. Their sizes may exceed three.

The counts are of the original pools after deleting known goods, before shortening them in the proof. The first threshold tolerates short interruptions. The second handles arbitrary large pools. Neither implies the tree reaches such a prefix.

## A product bound for the intersection graph

Take r rows of size at least three. Let their intersection graph have independence number I. We will restrict and then split rows to construct a family with no more words at each weight, using at most 3r slots. In the split system independent Bernoulli bits of parameter $p=1-q$ hit all r rows with probability at least

$$A^I a^{r-I},\qquad A=1-q^3,\qquad a=\frac{1-q^2+\sqrt{(1-q^2)^2+4pq^2}}2.$$

Throughout $0<q<1$. The construction is independent of q.

First remove groups of three rows sharing one label until there are none, charging three cover vertices per group. Every remaining label lies in at most two rows, so different edges of the simple intersection graph have distinct witnessing labels. Repeatedly take an endpoint of a longest simple path in the remaining graph. If isolated, remove it for free. Otherwise its neighbors all lie on the path. If only the next vertex is a neighbor, remove that edge's two vertices and charge the second. Otherwise the farthest neighbor closes a cycle of length l at least three. Remove this cycle and charge all its vertices except the first. Every uncharged vertex has all its then-neighbors charged, so the charge is at least $r-I$.

Retain the center in each initial group and a witnessing label per selected edge or cycle link. Fill each row arbitrarily to three from its own labels. Split all remaining coincidences, keeping only the designated incidences common within blocks. A single split partitions occurrences of one label between it and a previously unused one. Given all other bits and total one on these two labels, if both groups need a witness the old system permits one placement and the new system none. Otherwise the counts agree. Totals zero and two do not change. Thus splitting cannot increase an exact-layer count. The whole procedure works whenever there are enough slots for the final split, including any separate rows treated below.

The split blocks are independent. An isolated triple has factor A. Two triples sharing one label have $B=1-2q^3+q^5$. A common-center group has $D=1-3q^3+3q^5-q^7$. A cycle has factor $\operatorname{tr}(T^l)$ with

$$T=\begin{pmatrix}qp&p\\q&p\end{pmatrix}.$$

The states are the bits on consecutive links. The next bit contributes its probability, and two consecutive zeros require the private bit to be one.

The eigenvalues are $a,-b$ with $ab=pq^2$, $a-b=1-q^2$ and $(1-a)(1+b)=q^3$. Thus $a-A=b(1-a)>0$ and $a^2/p=1+(1+q)(a-p)\ge1+b$. Now

* $B-A^2=pq^5=ab(1-a)(1+b)\ge A(a-A)$.
* $D-a^3=pq^6-b^3\ge0$ since $a^3\ge p^2$.
* $b^2/[a^2(1-a)]=p^2q(1+b)/a^4\le1$. Hence $b^l\le a^{l-1}b(1-a)$ for $l\ge3$, giving $\operatorname{tr}(T^l)\ge A a^{l-1}$.

This pays factor a per charged vertex and A per other vertex, proving the bound.

## Reduction to numerical inequalities

Write $x=p/q$, $y=1+x$, $F=1-q^4$. The weight enumerator P of the restricted split system equals $y^{3d-z}$ times its product hit probability. Assume the claimed conclusion fails.

In the second case apply the graph bound to all positive rows. This gives, up to bounded rounding factors,

$$P(x)\ge y^{3d-z} A^{.54d} a^{.34d}.$$

In the first case shorten short rows to singletons and split these off. Let s be their count. If there are more than $.27d$ wide rows, shorten only $\lfloor .27d\rfloor$ of them to fours, splitting those off too. Shorten all other nonsingleton rows to independent triples in this case. Otherwise split off every wide row as a four and apply the graph bound to the actual size-three rows. In both cases there are at most $.50d+O(1)$ factors A, with all other nonsingleton factors a or F. Since $a,F\ge A\ge p$, a lower bound is the smaller of

$$y^{3d-z} A^{.50d} R^{.26975d} p^{.00025d},\qquad R=a\ \text{or}\ F,$$

up to bounded rounding factors. Indeed one can lower some factors to A to reach the stated quota and lower some others to p for any unused short-row allowance. At worst the two quotas differ by bounded rounding from what is available. The slot counts are at most $2.58d+O(1)$ and $2.64d+O(1)$ respectively for the first and second cases, leaving linearly many unused labels out of at least $2.70d$.

## Extracting weight d

Choose x so the split system conditioned on hits has mean d. This is possible by continuity since one witness per row suffices at a weight strictly below d and the full set satisfies. At this choice $.04\le x\le 1$ for large d. In fact positive association gives $p\le d/(3d-z)\le1/2$. For t rows, a satisfying j-set above t has at least $j-t$ deletable elements by retaining one witness per row. Double counting gives $(j-t)[x^j]P\le(3d-z-j+1)[x^{j-1}]P$, hence $d-t\le3dx$.

The total variance is $O(d)$. Bounded blocks contribute this by independence. For a cycle its log partition function is

$$2l\ln y+l\ln a+\ln(1+(-b/a)^l).$$

Its second derivative in $\ln x$ equals its weight variance. On the indicated compact interval all first and second derivatives of the base functions are bounded and $b/a\le\theta<1$. Thus the correction has second derivative $O(l^2\theta^{l-2})$, and the total is $O(l)$. By Chebyshev the weight outside the unused slots lies within $O(\sqrt d)$ of its mean with probability at least half. The independent unused bits have a binomial chance $\Omega(1/\sqrt d)$ of making up the difference to d by Stirling. Hence the remaining depth is at least $\log_2(P(x)/x^d)-O(\log d)$.

## Exact certificate

For $(u,v,s,R)=(.54,.34,0,a)$ or $(.50,.26975,.00025,R)$ with R either a or F, put $t_0=u+v+s$. The six checks in test_branch_packing prove

$$2^{t_0+w_0-3}y^{3-3w_0}A^u R^v p^s/x>1$$

with a uniform margin for $w_0=0,.10$. Log interpolation covers $w_0=z/(3d)$ and the actual negative test count is at least $w_0d$. Adding elapsed tests therefore forces depth above 3d by a linear margin, a contradiction.

For reproducibility the logarithm of the displayed expression is convex in $\ln x$. Group $y^3A,y^4F,yp$ with the respective factors. Each is a polynomial with nonnegative coefficients. For a group using a instead of F use $y^2a$, the limit of $\operatorname{tr}((y^2T)^l)^{1/l}$, whose log is convex by log-sum-exp since $y^2T$ has polynomial entries with nonnegative coefficients. Remaining powers of y are nonnegative. The test brackets a minimum by comparing three consecutive grid points, then uses monotonicity of the numerator and the largest denominator throughout that bracket. Square roots are enclosed by integer arithmetic and rational powers are cleared.

Run `python -B -m unittest test_branch_packing` for checks. No general proof is formally certified.
