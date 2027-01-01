# Forcing negative tests of exactly three remaining items

Unreviewed research draft. This strengthens [the bounded-width argument](CAPPED_MISSES.md). The asymptotic conjecture remains open.

**Claim.** In any correct tree of height at most $3d-S$ for exactly $d\ge1$ defectives among $3d$ items there is a feasible prefix with no negative test wider than three and with $m$ negative tests of width three, where

$$S\le m/2+O(\sqrt d\log(d+2)).$$

Width here deletes only goods in earlier negative tests. All the negatives occur on one actual path. Thus a linear saving requires at least $2S-o(d)$ such triple misses there. No record assumption is needed.

## Responses

Restrict the possible assignments as we go. After $L$ tests fix $i$ defectives and $z$ goods, leaving $G=2d-z$ goods to place. Keep $t$ positive rows (each requires at least one defective) of sizes two through four on unfixed labels. Each label occurs at most twice and $i+t\le d$. Start empty. Put

$$A=3i+2t-L,\qquad B=i+z-L,\qquad H=B-m/2.$$

Before each test stop if $G\le3$. Otherwise if $i+t=d$ and a pair row shares a label with another row, fix that label defective and erase both rows without a test (repair), then restart. If still at capacity with no such pair, stop.

Delete earlier missed goods from the query. Use the first applicable rule.

1. For an empty query or one meeting a fixed defective give the forced answer.
2. For a queried shared label fix it defective, erase its two rows and answer positive.
3. For a query meeting a pair row fix a queried pair member defective, erase its row and answer positive.
4. For two queried members of a common row replace that row by the positive pair on those members and answer positive.
5. At width at least four answer positive and add any four queried labels as a positive row.
6. At width two or three with $H\ge1$ answer positive. Choose two queried labels, delete them from earlier rows and add them as an isolated positive pair. Call this a controlled hit.
7. Otherwise miss, fixing all queried labels good and deleting them from rows. Increment $m$ only at width three.

In the last three rules each queried label is free or private to a row of size at least three, with at most one per row. Thus the row and degree bounds persist. Every change implies all previous answers. Capacity permits choosing one witness per row and filling to the required count arbitrarily, since misses leave at least one good. Before stopping there cannot be a leaf. With slack we can choose witnesses and still vary the extra defectives among more positions than needed.

| Move | Change in A | Change in B |
|---|---:|---:|
| Forced or replace by pair | -1 | -1 |
| Shared hit | -2 | 0 |
| Fix pair member | 0 | 0 |
| Add four or controlled hit | 1 | -1 |
| Miss of width w | -1 | w-1 |
| Repair | -1 | 1 |

Hence $A+B\le m$ and $H\le2$. Indeed a nonsingleton miss starts at $H\le1/2$ and raises it by at most $3/2$. A repair follows entry to capacity by adding a row, which just lowered $H$ by one.

At the goods stop fix $G-1$ more goods from a feasible completion. At most $2(G-1)$ rows become singletons. Fix their required defectives. With just one good left all larger rows are automatic. Finding the last good costs at least $d-i-2(G-1)$ tests since only singleton tests can distinguish its location. Thus $S\le B+3G-2\le m/2+9$.

## Capacity stop

Let $u,v$ count remaining fours and triples and put $\Phi=u+v/2$. Since $A-B=G$, we have $A\le G/2+m/2$. We also have

$$A\le\Phi+m/2.$$

Start just after the last controlled hit, or at the beginning. There $H\ge0$ so $A\le m_0/2$ for the then count $m_0$. Each subsequent increase of A creates a four. Pay its unit as follows, ending its accounting on replacement by a pair even if that pair remains.

* A shared hit pays for up to two erased rows. Replacement by a pair pays one.
* Each loss of a member through a miss supplies half a unit. A surviving four or triple gets respectively one or half from $\Phi$. An original four that reaches size two through losses is already paid, even if later removed by fixing a pair member.
* Repair pays one. If both rows are still being accounted for, one is a pair already paid by two losses.

No other operation removes members from these tracked rows. A miss costs one unit of A and supplies at most half its width, leaving a deficit of at most half per triple miss. This proves the inequality.

All remaining pairs are isolated. Each costs at least one test to project out, leaving its partner unrestricted and reducing the defective count by one. Here is the [isolated-pair argument](RECORD_PREFIX.md) with exterior positive rows. In an optimal tree stripped of forced tests every longest path must touch the pair. Otherwise both members are defective by symmetry. At depth zero exchange one with an exterior good, contradicting uniqueness. At positive depth the sibling at the final test is also a leaf avoiding the pair, hence also has both defective. Add to the first assignment an exterior defective present only in the sibling and remove a pair member. Earlier negatives avoid the added label, earlier positives avoid the pair, and exterior requirements persist. This gives a third candidate at the final split, impossible. At every first touch exactly one member is queried. Swap pair names locally throughout that subtree if necessary so that the same designated member is tested. Restrict it to defective and suppress the test. Every longest path disappears or shortens. This comparison iterates since G stays positive and one witness per remaining row still suffices.

After $t-u-v$ projections we have $h=u+v$ defectives on $n=h+G$ labels. By the count below the remaining depth is at least $h+\min(\Phi,G/2)-O(\sqrt n\log(n+2))$. Adding projections and elapsed tests and using $3d-L-t=A$ proves the claim.

## Counting on the exact layer

Let $a_j$ count satisfying sets of size j and $P(x)=\sum a_jx^j$. We show

$$\log_2 a_h\ge h+\min(\Phi,G/2)-O(\sqrt n\log(n+2)).$$

The empty system is immediate. For $x>0$ give each satisfying set weight $x^j$. We first prove that adding one nonempty positive row changes mean size by an amount in $[0,1]$ in any system of nonempty positive rows of maximum label degree two, including the added row.

Induct on the number of labels, starting vacuously at zero. In the system without the new row let $p$ be the probability of missing it. If zero there is no change. Otherwise write $p=\prod q_i$ by exposing its members good in sequence, using conditional probabilities. Each exposed label belongs to at most one old row. Given the previous exposures, the difference $\Delta_i$ of conditional mean sizes for defective versus good equals one minus the effect of adding at most one residual row on fewer labels. Both conditions are feasible, so induction gives $0\le\Delta_i\le1$. Differentiating log partition functions with respect to $\log x$ gives mean sizes. Hence the derivative of $\log q_i$ is $-(1-q_i)\Delta_i$. The derivative of $\log(1-p)$, the desired change, is

$$\frac p{1-p}\sum_i(1-q_i)\Delta_i\in[0,1]$$

since $1/p\ge1+\sum_i(1-q_i)$. This closes the induction. Now for any unforced label the same conditional difference lies in $[-1,1]$ by adding at most two residual rows successively. Its indicator has covariance with total size at most its variance. Summing gives $\operatorname{Var}(j)\le n/4$.

Every satisfying j-set above h has at least $j-h$ deletable labels by retaining one witness per row. Therefore $(j-h)a_j\le(n-j+1)a_{j-1}$. At $x=n^{-2}$ the expected positive excess above h is at most $nx=1/n$ by summation. If the mean is below h increase x until the mean reaches h. At $x=2$ the mean is at least $2n/3\ge h$ by positive association under independent bits conditioned on the increasing satisfaction event and $2n\ge4u+3v$. Here positive association follows by conditioning on the last independent bit and inducting, since both conditional expectations increase together.

For this choice of x, Chebyshev gives a j within $O(\sqrt n)$ of h carrying probability $\Omega(1/\sqrt n)$. Move to h by deletions as above or by adding arbitrary labels. Each step loses at most a factor n in counts by bounding reverse multiplicity, and at most $n^2$ in weight per set. Thus

$$\log_2 a_h\ge\log_2(P(x)/x^h)-O(\sqrt n\log(n+2)).$$

Put $q=1/(1+x)$. Positive association of the row events gives

$$P(x)/x^h\ge q^{-G}(1+q+q^2+q^3)^u(1+q+q^2)^v.$$

Its right side has increasing affine logarithm in G. At the minimum allowed $G=\Phi$ the factors per four and triple are respectively at least $3>2^{3/2}$ and $12/5>2^{5/4}$. For the latter square the inequality for $(1+q+q^2)/\sqrt q$. It suffices that $1-3.76q+3q^2+2q^3+q^4\ge0$. Up to 0.3 the quadratic part decreases to a positive value, and thereafter replacing the last three terms by $3.6q^2$ suffices by negative discriminant. At $G=2\Phi$ the factors are at least four and three by $q+1/q\ge2$. Interpolate and use monotonicity above this interval to obtain the claimed count.

## Remaining gap and checks

A direct extension paying two tests per disjoint positive triple at saturation fails. Three disjoint triples with exactly one defective each take only five tests. Label the locations a,b,c in {0,1,2}. First ask whether a or b is zero. On a miss resolve a and b with one test each and c with two. On a hit ask whether a is 1 or c is zero. The remaining singleton splits are in test_three_blocks. Repeating costs at most $5t/3+O(1)$ on t such blocks.

Even counting all candidates immediately after disjoint triple queries cannot suffice by itself. For s hits and m misses the count is the degree d coefficient of $((1+x)^3-1)^s(1+x)^{3d-3s-3m}$. At $x=2^{1/3}-1$ positivity gives elapsed tests plus rounded log count at most $(1-\log_2 x)d+1$, strictly below $3d$ by a linear amount for large d. This limits that lower bound only. A further argument must exploit more than this count.

Run `python -B -m unittest test_triple_misses`. The tests sample response paths, check small weighted systems on four labels, verify numerical inequalities and distinguish all 27 block assignments. They do not certify the general proof.
