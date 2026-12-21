# Two second-query shapes and an arbitrary-depth replay bound

Unreviewed continuation of [THREE](THREE.md). We remove one of the three normalized second queries and reduce the 27 third-query types to 14. We also give a bound for retaining multiple positive queries and an obstruction to closing the proof by counting alone.

Throughout, $d+1$ is a hypothetical first failing count, $N=3d+2$ and the reduced budget is $3d-1$, as in [ROOT](ROOT.md) using [Leu's equivalence](https://doi.org/10.1017/S1446181108000175). $H_m(k,n)$ denotes the height with $k$ defectives and $m$ specified disjoint positive triples. Write $H=H_1$. All the algorithms in §1 are upper bounds, used to make negative branches affordable.

## 1. An exterior pair recursion

The ordinary pair strategy gives
$$M(k,n)\le\lfloor(n+3k)/2\rfloor-1\quad(n\ge3k,\ k\ge1).$$
For $k=1$ use binary search, with $\lceil\log_2 n\rceil\le\lfloor(n+3)/2\rfloor-1$ for $n\ge3$. At offset zero test individually. Otherwise test a pair. A miss costs one plus the smaller problem on $n-2$ (individuals at offset $-1$), a hit costs two plus $M(k-1,n-1)$ by resolving the positive pair. Substitution gives the bound.

**One triple.** For $k\ge3$ and $n\ge3k-1$,
$$H(k,n)\le\lfloor(n+3k)/2\rfloor-2.$$
For even offset $n-3k$ test one triple member. A hit costs $1+M(k-1,n-1)$ and a miss costs $2+M(k-1,n-2)$. Apply the preceding bound.

For odd offset, test a pair outside the triple. A miss costs $1+H(k,n-2)$ or at most $n-2$ by individuals at the bottom offset $-1$ (one test plus $n-3$). A hit costs at most $2+H(k-1,n-1)$ by resolving this pair. Both recursive calls preserve odd offset and reduce $n$. The needed base is $k=2$, odd $n\ge7$. For $n\ge9$, testing one triple member costs at most $\max(1+\lceil\log_2(n-1)\rceil,2+\lceil\log_2(n-2)\rceil)$, which fits at nine and increases by at most one per two added items.

For $H(2,7)$ label the triple $abc$ and outside items $xyzw$. Ask $ax$. A miss leaves the positive pair $bc$ on five items and costs three further tests. On a hit ask $bc$. A miss forces $a$ and leaves one of $xyzw$. A hit gives exactly one of $ax$ and one of $bc$. Both cost two further tests. Thus four tests suffice, matching the count of 15 possibilities.

**Multiple disjoint triples.** For $k\ge m+2$, $m\ge1$, $n\ge3k-m$,
$$H_m(k,n)\le\lfloor(n+3k-m-3)/2\rfloor.$$
Resolve $m-1$ triples by testing one member of each, resolving a remaining positive pair on a miss. If there are $j$ such misses the cost is at most
$$m-1+j+H(k-m+1,n-m+1-j).$$
Fixing the first tested member on a hit leaves its two partners free. Resolving a positive pair costs one more and leaves at most one free item, and smaller universes embed by fixing extra goods. The offset of the last problem is at least $-1$. The displayed bound follows at the largest $j=m-1$. In particular $H_m(k,3k-m)\le3k-m-2$.

## 2. The reduced opening

After the first triple hits, **shrink the disjoint four-set to a triple**. Keep the old positive subtree by restriction. A miss costs $H(d,3d-1)\le3d-3$, exactly affordable. This removes the entire disjoint four-set row of THREE.

We may assume $d\ge4$. For $d=3$ the remaining budget after two hits is six tests. Overlapping triples have $165-112+20=73$ candidates. Disjoint triples have 63, so the next split requires 31 or 32 misses. For query size $s$ meeting the two triples in $i,j$ positions the miss count is
$$\binom{11-s}3-\binom{8-s+i}3-\binom{8-s+j}3+\binom{5-s+i+j}3.$$
None of the seven types in THREE gives 31 or 32.

In the disjoint case a third query touching neither earlier pool can be capped at four. Its miss costs $H_2(d,3d-2)\le3d-4$. A query touching one pool only can be capped at three. Its miss leaves a positive pair and triple costing $1+H(d-1,3d-2)\le3d-4$. The two-sided case retains the cap from THREE. In each shrink remove only outside items. After two hits the menu is now

| Earlier triples | Third intersections up to exchange | Sizes |
|---|---|---|
| Overlap in one | (0,0), (1,0), (1,1) | 3,4,5 |
| Disjoint | (0,0) | 3,4 |
| Disjoint | (1,0) | 3 |
| Disjoint | (1,1) | 2,3 |

The shared member is excluded by THREE. These are necessary types, not 14 independent finite decision problems.

## 3. Replaying positive requirements at arbitrary depth

At a prefix with $t$ queries and $g$ distinct goods removed, choose $r$ disjoint singleton or pair certificates including $j$ pairs, $1\le r<d$, $g\le2r$. Allow $m$ additional required-positive pools disjoint from these certificates. Every earlier positive query must contain a whole certificate or a whole retained pool. Put $k=d-r$. After fixing the singletons and contracting the pairs at least $3k+2$ items remain. Restrict to a core of exactly that size preserving all retained pools, assuming such a core exists.

Suppose the retained pools can be ordered so that testing them from the unconstrained core and taking the **first miss** at any step can be completed in at most $3k-1$ total tests, including that step. Since $M(k,3k+2)=3k$, the all-hit continuation needs at least $3k-m$ tests. Therefore
$$\boxed{t+j\le3r+m-1.}$$
For the nontrivial use take $m<3k$. If the all-hit branch were infeasible the proposed prefix would already solve the core too cheaply. The original conditional family must be nonempty after restrictions for the contraction argument, which follows from this same feasibility.

A sufficient schedule for $k\ge4$ starts with up to three disjoint pools of sizes $3,3,4$ in that order. Later pools may overlap and must have size at least $i+2$ at step $i$. Miss one uses individuals. Miss two uses $H(k,3k-1)$ and miss three uses $H_2(k,3k-2)$. Later misses use individuals. In particular after three disjoint hits of sizes $3,3,4$, a fourth hit cannot repeat two items of any earlier pool when $d-1\ge4$. Use that pair as certificate, retaining a triple in each other pool. A schedule with a fourth pool of size five is not justified by the same argument, since the third retained four-set cannot be treated as a known positive triple on the fourth miss.

## 4. First occurrence of a long plateau

For an earlier row $k\ge2$ suppose $M(k,3k+h)=3k$ with $h\ge5$, but $M(k-1,3(k-1)+h)>3(k-1)$. The first pool has size at least $h-1$ by its miss, and can be shrunk to $h-1$ since the new miss has offset one. The next pool after a hit cannot meet it twice. A common positive pair would cost $1+M(k-1,3k+h-1)>3k-2$ after both hits. A second miss of size at most $h-2$ would leave at least three members in the first pool and at least $3k+2$ live items, so costs at least $3k-1$ by THREE. Thus the second pool also has size at least $h-1$.

Counting two-hit assignments and minimizing overlap gives the necessary condition
$$\binom{3k+h}{k}-2\binom{3k+1}{k}+\binom{3k+2-h}{k}\le 2^{3k-2},$$
where an insufficient last universe gives zero. This excludes first occurrences for $h=6$ through $k=7$ (the one-defective base uses binary search). It is not a universal contradiction.

## 5. A sharp counting barrier

Consider the prefix testing $d$ disjoint triples in $3d+2$ items. For $d\ge24$, every feasible history through depth $d$ passes the numerical counting check
$$\log_2|\mathcal F|+b h\le3d-1-t,\qquad b=\log_2(64/61),$$
where $h$ is the number of hits and $t$ the number of tests. This is a statement about the limitations of the check, not a claim that every branch can actually be solved in the remaining budget.

At depth $d$ the candidate count is the coefficient of $z^d$ in
$$((1+z)^3-1)^h(1+z)^2.$$
At $z=1/4$ the weighted count $2^{bh}|\mathcal F|$ is exactly $4^d(25/16)$ times the probability that $h$ independent triple counts and two independent Bernoulli$(1/5)$ bits sum to $d$. The triple counts have probabilities $(48,12,1)/61$ on $(1,2,3)$. Feasibility gives $h\ge8$. The maximum atom for eight such counts is less than $8/25$ by polynomial multiplication. Further convolution cannot increase it. Thus the weighted count is at most $4^d/2$. Propagate backwards since a parent's weighted count is at most the sum of the children's. Already determined branches can be formally padded with the remaining answers.

Conversely take $d=75u,h=61u$ with both outside bits zero. Assign $48u,12u,u$ triples respectively one, two, three defectives. Their multinomial term gives $\log_2|\mathcal F|\ge2d-bh-O(\log d)$ by Stirling's formula. Any larger constant bonus would therefore rule out such a path for large $u$, **if** a valid lower bound supplied that bonus. The earlier .035-bit square-root estimate cannot do it alone, since the square of the sum of square-root masses on a layer is at most its cardinality.

[Checks](test_replay.py) cover the seven-item algorithm, recurrence arithmetic, small row and counting barrier. The remaining gap is to control optimized continuations on constrained families, not just their numbers of candidates.

## 6. A policy that respects the size cap

The preceding disjoint-triple example need not respect every normalization. For a separate barrier start with $t=g=0$. While $t<d$, ask a fresh triple if $t-g\ge0$, a fresh pair at $-1$, and finish individually at $-2$. This respects the size cap $t+3-g$. The individual finish fits because at $t-g=-2$ the remaining budget is $N-g-1$. At most one pair miss occurs, since it ends the prefix. This policy deliberately leaves the general depth-$d$ continuation unsolved.

Let $e$ count hits and $m_2,m_3$ the two kinds of misses. Consider any disjoint certificates consisting of $j$ contracted pairs, $c$ fixed defectives and $\ell$ retained positive triples, covering the hits as in §3. Disjoint fresh queries require $e\le j+c+\ell$. Set $q=2^{-1/3},p=1-q,\beta=-\log_2 p$ just for this count. Under that product law each retained triple hits with probability one half. The logarithm of the residual candidate count is at most
$$
(\beta+2/3)d+2/3-g/3-\beta(j+c)-\ell.
$$
Indeed every remaining assignment has $d-j-c$ defectives and $2d+2-g$ goods. Subtract the available $3d-1-t-j$ tests. Since $t=e+m_2+m_3$ and $g=2m_2+3m_3$, the difference is at most
$$
-(7/3-\beta)d+5/3+m_2/3-(\beta-2)j-(\beta-1)c<0
$$
for $d\ge36$. Thus even after these restrictions the ordinary count cannot contradict the budget through this prefix.

The basic numerical ROOT and THREE bounds also hold. With $r$ covering certificates, $e\le r$ and $m=m_2+m_3$ satisfies $2m+1\le g\le3m$ when $m>0$ (the initial miss must be a triple). Hence $m\le r-1$ for $g\le2r$, $m\le r$ for $g=2r+1$, and $m\le r-2$ for $g\le2r-2$ when $r\ge2$. For $g\ge2r+2$ we have $g-t\ge 2g/3-r\ge2$ by integrality. Substitution gives the claimed inequalities. The §3 replay inequality also holds since $e\le r+\ell$ and $m\le r-1$ in its range. This is a limitation of these tests, not a proof that an optimal tree follows the policy.
