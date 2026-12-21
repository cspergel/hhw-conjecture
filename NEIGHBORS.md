# Keeping the constraints between neighboring triples

**Unreviewed research draft.** The proposed conclusion is $M(D,N)=N-1$ for sufficiently large $D$ and $D<N\le 2.939D$. It does not reach the conjectured ratio 3. Section 6 gives an explicit obstruction to reaching even 2.94 by simply varying two parameters of this argument. No priority claim is made.

Use [CHAINS](CHAINS.md) sections 1, 3 and 5 for the adversary, coupling and fixed-count stopping argument, the extra move of [PATHS](PATHS.md) section 1, the endpoint analysis in [TOUCH](TOUCH.md) section 3 and the weighted first-contact argument in [WEIGHTS](WEIGHTS.md) sections 1–2. Those steps also use the isolated pair lemma in [DRAFT](DRAFT.md) section 1. The orientation and directed matching of WEIGHTS section 4 are **not required** here.

## 1. Parameters and objective

Let $p=2019/10000$, $q=1-p$, $a=-\log_2 q$, $b=-\log_2 p$ and $\lambda=b-2$. Give cycles and paths with two free ends weight 1, a single pair attached at both ends weight 0 and other paths weight $w=14/25$. Let $W$ be their sum after contracting isolated pairs. An item is in at most two clauses.

As before, $W\le e/2$ for $e$ remaining clauses: a single pair with one attachment uses a triple slot, and three excesses of $w-1/2$ fit in one half. The invariants are

$$t\ge 2r+g_2/2+g_1+e+z,\quad g_2\le2r+e,\quad
 r+W\le g_2/2+2g_1+(81/25)z+4.$$

Here $r$ counts removed defectives, $g_i$ counts goods removed in negative tests of size $i$, $z$ counts bonuses and $t$ is charged depth. The maximum cost of exposing a path end is $w$ since $1-w\le w$. The largest bonus costs $1+4w$ in the third invariant. The reset starts with $r+W<g_2/2+1$ and increases it by at most $1+2w$. Other move bounds follow as in TOUCH.

For the first-contact proof change the upper bound on $(4-3p)/(4-2p)$ from 0.943 to 0.944. The same 0.59 and 0.27 absence bounds and all seven subquery comparisons hold at this tilt. Thus the charge of 0.035 bits per truly isolated triple still applies.

Let $E$ be the event that iid bits of parameter $p$ satisfy all positive clauses. With $I$ isolated triples, it suffices to prove

$$e+\log_2\Pr(E)+\lambda W+0.025 I\ge0.$$

Call the first three terms the score. An independent block of $h$ clauses has factor $2^h$ times its success probability. Splitting a shared bit into independent copies can only decrease the probability, by conditioning on all other bits.

## 2. Prepare independent paths

Write $F=2(1-q^2)$ and $G=8(3p^2-2p^3)$, the factors of a single pair and three consecutive pairs. Retain single pairs with both attachments, including loops, as actual links between triples. Keep single pairs with one attachment as arms. Assign each three-edge path with an attachment to one attached triple, splitting any other attachment. Detach all other paths of length at least two and open cycles. Split direct overlaps of triples except for the disjoint bare-triple matches specified below.

Length two, four and five detached factors have score at least 0.05 with weight $w$. By the positive recurrence of PATHS section 3 this covers lengths at least four. A detached three-edge path or opened three-cycle has weight one and nonnegative score. Reserve 0.025 per detached endpoint of a path that formerly touched a triple. A path of length three which has been kept as an arm instead is accounted for at its assigned vertex.

For each triple write

- $k$ for the number of slots occupied by single pairs,
- $d$ for the number of these slots occupied by double-attachment links (a loop counts twice),
- $j$ for the number of assigned three-edge arms.

Here $d$ is a local degree, distinct from the residual defective count. We have $0\le d\le k$ and $k+j\le3$. Call triples with $k+j=0$ bare.

## 3. Control adjacent failures without splitting links

First condition on all pair paths being hit. Distinct pair paths are independent after the prescribed splits. A slot of a single pair is zero with probability $q/(2-p)$. The retained end of a three-edge arm is zero with probability $q(4pF/G)$ by conditioning on the first two bits. Free slots are zero with probability $q$. Thus for a nonbare triple $v$ its failure event $B_v$ has probability at most

$$ f_v=\frac{q^3}{(2-p)^k}(4pF/G)^j.$$

Equality holds unless a loop makes failure impossible. Failure events at adjacent vertices are mutually exclusive because they cannot both miss a hit link. A vertex failure is independent of the **joint** events on all non-neighbours, since they involve disjoint independent variables or paths.

For a set $A$ of other nonbare vertices, write $x(v,A)$ for the conditional probability of failure at $v$ given success throughout $A$. Let $T$ be the set of its neighbours in $A$, ordered $u_1,\ldots,u_h$. By the two properties above and the chain rule,

$$
x(v,A)=\frac{\Pr(B_v)}
{\prod_{i=1}^{h}[1-x(u_i,(A\setminus T)\cup\{u_1,\ldots,u_{i-1}\})]}.
$$

All conditioning events are possible since the all-ones assignment suffices. Each recursive call at $u_i$ omits its neighbour $v$, so it sees at most $k(u_i)-1$ distinct neighbours. The size of the conditioning set strictly decreases.

Use descending order of $k$ when requiring triple successes. For a subsystem with every $k\ge K$, the recursive calls with a missing neighbour are bounded by $\rho_K$, using

$$
\rho_3=0.115,\qquad \rho_2=0.21,\qquad
\frac{q^3}{(2-p)^k(1-\rho_K)^{k-1}}<\rho_K \quad (K\le k\le3).
$$

This follows by induction since $4pF/G<1$.

When processing $k=1$, earlier leaves may appear deeper in the recursion. Use the universal missing-neighbour bound 0.29 instead. More precisely,

$$\frac{q^3}{(2-p)^k(1-0.29)^{k-1}}
<\begin{cases}0.29& k=1,\\0.23& k=2,3.\end{cases}$$

Thus a $k=1$ vertex linked to a higher-$k$ neighbour uses 0.23 for that first recursive call, regardless of earlier leaves. A link between two $k=1$ vertices is an independent two-vertex component treated directly.

## 4. Local payments

Set $s_0=0,s_1=0.23,s_2=0.21,s_3=0.115$. For nonbare triples other than the independent two-vertex exceptions, the following factor includes half the cost of each link, each arm factor and the conditional success lower bound:

$$ V=2 F^{k-d/2}G^j\left(1-\frac{f_v}{(1-s_k)^d}\right).$$

For every allowed $(k,d,j)$ with $k+j>0$ the parenthesis is positive and

$$\log_2 V+\lambda w(k-d+j)\ge 0.025(3-k).$$

For a two-vertex exception with $i,j$ long arms, the joint factor is

$$4FG^{i+j}\left(1-\frac{q^3}{2-p}[(4pF/G)^i+(4pF/G)^j]\right).$$

The log factor plus $\lambda w(i+j)$ is at least 0.100, matching the two required payments. The rational inequalities in [test_neighbors.py](test_neighbors.py) square the vertex factor for half-integer exponents and use integer powers for log comparisons.

Each bare triple needs at most 0.025 since $2(1-q^3)>2^{-0.025}$. A truly isolated one uses the first-contact credit. A bare triple with a detached path end can draw on the detached reserve or on one slot at the triple carrying the opposite three-edge arm. For direct overlaps take a maximal matching among all bare triples, retaining one shared bit per matched pair. Each such pair has log factor at least 0.15, enough for itself and at most four adjacent bare triples. Any still uncovered bare triple with a direct overlap uses a slot at a nonbare triple. The $3-k$ slots there suffice: a long arm can receive at most one request and each direct overlap uses a distinct remaining slot. Use only one payment per bare triple. This proves the mass bound.

## 5. Combination

Apply the same exact-count stop and depth inequality as in WEIGHTS. The bounds $0.32535<a<0.32536$ and $2.30828<b<2.30829$ imply

$$ (81/25)\lambda<1,\quad \lambda/2<1/2-a,\quad 2\lambda<1-a.$$

Consequently the counting stop has total depth at least $bD+a(N-D)-o(N)$. At $N=2.939D$ the margin exceeds $0.00013365D$ before the sublinear loss. It increases for smaller ratios. This would contradict individual testing for sufficiently large $D$, leaving the dense stop, which yields the claimed bound.

## 6. Adversarial test of the method

The following 27-item pattern blocks a parameter-only continuation to 2.94. It is a sequence of permitted moves in the abstract accounting system. It need not be an optimal testing strategy or a complete run from the initial population.

Take three central items and give each two positive triples sharing just that item, with twelve otherwise distinct items. Add four disjoint outer positive triples on twelve new items. Query a matching of twelve pairs, each linking one noncentral member of a central triple to one outer member. The positive cross-pair rule applies. Now test each central item individually. Each degree-two move fixes one defective and removes two central triples. The 25 queries leave four separate stars, each consisting of a triple and three attached single pairs. No goods have been charged.

For general $p$ in the small-tilt range $0<p<1/4$, each star's exact factor is

$$H=16[(1-q^2)^3-q^3p^3].$$

With a uniform exposed-end weight $w$, the star condition requires $\log_2 H+3w\lambda\ge0$. The three bonus moves produce twelve loose ends from links of zero weight, requiring $(1+4w)\lambda\le1$. Combining these gives the necessary condition

$$8(4p)^3 H^4\ge1.$$

At $p=0.2018$ this fails by rational arithmetic, and the left side increases with $p$ since the star hit event is increasing. For $p\ge0.2018$ in this range, $b+1.94a$ decreases with $p$ and is already below 2.94 at the split point. Hence no such tilt and weight meet both requirements for ratio 2.94. The obstruction specifically targets this score with no extra credit for stars. It is not an upper bound on the underlying testing problem.

## 7. What has been checked

Run the following with Python 3.10 or newer.

~~~sh
python -m unittest -v
python test_redteam.py
python test_neighbors.py
~~~

The red-team script independently computes exact minimax depths of 1,006 small exact-count families over up to seven items. For each fixed assignment $y$ outside the marks, let $A_y$ be the sum of square roots of the marked reference masses over its feasible completions. By Cauchy–Schwarz the largest squared sum in the weighted lemma over arbitrary outside laws is $\sum_y A_y^2$, attained by choosing probabilities proportional to $A_y^2$. This is rational because the marked strings for a fixed $y$ all have the same number of ones. The test checks both tilts and rejects an intentionally false one-bit-per-mark bound. It does not cover the large-subquery induction.

The local checks include the four-star sequence. They check occurrences and cost increments, not global reachability or optimality. Remaining review priorities include the first-contact induction, the shared-reference count stop and the neighbor recursion in section 3. No formal verification is claimed.
