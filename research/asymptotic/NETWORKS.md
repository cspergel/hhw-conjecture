# Large networks of positive triples

Unreviewed terminal estimate. This is a separate result from [CENTERS](../../CENTERS.md). It does not show a rolling adversary can maintain the required shape or pay every reserve below.

Use $t$ positive triples and $l$ mutually disjoint positive pairs called links. Each bit occurs in at most two clauses. A link either joins private positions in two distinct triples or joins one triple position to an outside endpoint (dangling). Let $u$ count dangling links. Other overlaps are allowed directly between triples. There are no other bits and every triple meets another clause. Parallel links are allowed. Put
$$Z=\sum_{\text{feasible }x}4^{-|x|},\qquad
S_b=t+l-n/3+\log_2 Z+bu$$
for $n$ distinct bits. The reserve $bu$ must be supplied by the preceding argument.

**Bounds.** $S_{1/4}\ge .0719t$ for all these networks, including $u=0$ where no reserve is needed. At $b=1/6$ the following sharper description holds. Form the graph of triples incident to links, with only the genuine two-triple links as edges. Every connected component of $v\ge2$ vertices contributes at least
$$.0208v+.0715(2e-2v)$$
where $e$ is its edge count. In particular all components containing a cycle, and all trees of size at least seven, have positive lower bounds. The only possible deficits in this accounting are trees of at most six vertices, including a single triple with three dangling links. Section 4 narrows this to seven shapes on at most five vertices, with every position linked. Contributions include any attached link-free leaves specified below.

## 1. Separating direct overlaps

Write $Z=1.25^n\Pr(\text{all clauses hit})$ for independent bits of parameter .2. Splitting a shared bit into independent copies cannot increase this probability. Conditional on all other bits, requiring the bit in both clauses has probability .2 before splitting and .04 after. The other cases are unchanged. Restoring it also earns $1/3-\log_2(1.25)>0$ in the size term.

Classify triples by number $d$ of incident links, counting dangling links. In the induced direct-overlap graph on degree-zero triples, cover the nonisolated vertices by an inclusion-minimal edge cover. Each selected edge has a leaf endpoint, so these are disjoint stars. Attach each remaining degree-zero triple by one overlap to a linked center. Split all direct overlaps except one shared bit for each selected attachment. A pure star with $j=1,2,3$ leaves has success probability $.488^j-.512(.36)^j$ by subtracting the event that its center fails. Its contribution
$$3(j+1)\log_2(1.25)+j(1/3-\log_2(1.25))+\log_2(.488^j-.512(.36)^j)$$
exceeds $.11(j+1)$.

## 2. Linked centers

Condition on all links and attached leaves being hit. These events involve disjoint sets of bits. A center with $d$ links, $j\le3-d$ leaves and $a$ dangling links now has failure probability
$$y_{d,j}=.8^{3-d}(4/9)^d(.36/.488)^j.$$
Its contribution before requiring center successes, including those leaves, is
$$
B=3\log_2(1.25)+(d/2)\log_2(.72)
+j(2\log_2(1.25)+1/3+\log_2(.488))
+a(\tfrac12\log_2(.72)+\log_2(1.25)-1/3+b).
$$
Each genuine link contributes half its log factor at either end. A dangling link needs its other half and one extra bit.

Insert center successes in decreasing order of $d$, uniformly at random within each degree. For previously inserted set $P$ of degrees at least $m$, a new center with $r$ distinct neighbors in $P$ has conditional failure probability at most $y_{d,j}/c_m^r$, with
$$c_1=.715,\qquad c_2=.8,\qquad c_3=.885.$$
Indeed remove those neighbors. The remaining events are independent of the new center. Reinsert the neighbors sequentially in the denominator of the conditional probability. Each neighbor of degree $i$ has at most $i-1$ earlier neighbors since the new center is absent. Induction on the conditioning set size gives success at least $c_m$ using $y_{i,0}/c_m^{i-1}\le1-c_m$ for $i\ge m$. This does not require independence of the removed neighbors.

Put $g(c,r)=\log_2(1-y_{d,j}/c^r)$. Add the following lower bounds to $B$.

* For $d=3$ average $g(.885,r)$ over $0\le r\le3-a$. The position among the center and its distinct neighbors is uniform. Fewer distinct neighbors only improves this decreasing average.
* For $d=2$ use $g(.8,2-a)$.
* For $d=1$ with a dangling link use $g(1,0)$. With a degree-one neighbor average $g(.715,r)$ over $r=0,1$. For a higher-degree neighbor use $g(.778,1)$ since its conditional failure on reinsertion is at most $\max(y_{2,0}/.715,y_{3,0}/.715^2)<.222$.

The log product is unchanged by insertion order, justifying averaging these lower bounds. [test_networks.py](test_networks.py) evaluates every $(d,j,a)$ case. At reserve 1/4 the smallest bound per triple including leaves is above .07195 (degree two with one leaf and no dangling link). At reserve 1/6 the degree-three bounds for genuine degree $s=d-a$ from zero through three are respectively about −.122789, −.050164, .021584 and .092343. For every $s\ge1$ and every allowed leaf count, the bound per center including leaves exceeds $.0208+.0715(s-2)$. Sum using $\sum s=2e$. At $s=0$ only $d=3$ can fail.

**Small examples.** For a path of $v$ fully linked degree-three centers with $v+2$ dangling links, the conditional success probability obeys $p_0=1,p_1=1-64/729,p_v=p_{v-1}-(64/729)p_{v-2}$. Adjacent failures are impossible and the last failure is independent of the first $v-2$ centers. At reserve 1/6 the exact excesses for sizes one through six round to −.12279, −.09560, −.06984, −.04424, −.01865, +.00693. A failure of this counting bound does not give an upper bound on testing height.

## 3. Exact counts

Let $X$ be the number of ones under the normalized weights of the **original** network, with mean $m$. At $k=\lceil m\rceil$ or a bounded number above it within support, the exact layer has log size at least
$$2k+\log_2 Z-O(n^{2/3}\log(n+1)).$$
Indeed $\Pr(X\le\lceil m\rceil)\ge1/(n+1)$ by the mean and nonnegativity. The conditional coupling of [CHAINS §3](CHAINS.md) bounds the Doob increments for exposing the bits by one. Thus the tail below $m-n^{2/3}$ has probability at most $\exp(-n^{1/3}/2)$ by Azuma. Some layer $i$ in the intervening window has inverse-polynomial mass and at least $Z4^i/\mathrm{poly}(n)$ assignments. Add $k-i$ ones arbitrarily, preserving every positive clause. Multiplicity is at most $\binom n{k-i}$, proving the bound. In particular the terminal height at this count plus the stated reserve is at least $2k+n/3-t-l+S_b-o(n)$.

This argument does not justify moving the target count below the mean or using a mean calculated after splitting. Disjoint ordinary triples can be treated separately by PACKETS when their count is appropriately aligned. The unresolved work is to control networks created by arbitrary adaptive queries, including chains of intersecting pair constraints and the cost of loose endpoints.

## 4. Reducing the exceptions at reserve 1/6

Use the same degree order and first consider a tree with $v\ge2$. The linear estimate of §2 gives $.0208v-.143$. If a center has $d<3$ and genuine degree one, its contribution including leaves is above $.072$, replacing the linear estimate $-.0507$. Even $v=2$ is then positive. If a center has $d=2$ and genuine degree two, it contributes above $.0827$ instead of $.0208$, sufficient for $v\ge4$. The only smaller case still needing this improvement is a three-vertex path with degree-three ends and degree-two middle. When inserting the middle the preceding set consists of degree-three centers, so use $.885$ instead of $.8$ in its denominator. Its contribution exceeds $.16$, which suffices.

It remains to examine trees where $d=3$ everywhere. At six vertices, the maximum degree is three. The possible shapes are the path, one branching vertex with arm lengths $(1,1,3)$ or $(1,2,2)$, or two adjacent branching vertices each with two leaves. This follows by summing degrees. Conditional on the links being hit, the probability all centers succeed is exactly
$$\sum_{I\text{ independent}}(-64/729)^{|I|}.$$
This is inclusion-exclusion since adjacent failures are impossible and nonadjacent failures use disjoint links. For all four shapes the resulting surplus exceeds $.00352$, checked by summing the 64 subset terms in rational arithmetic before taking logarithms.

Thus the outstanding shapes for this reserve are the paths on one through five vertices, the four-vertex star, and the five-vertex tree with arm lengths $(1,1,2)$. Each has every unused port filled by a dangling link. This list concerns the stated terminal estimate only. It says nothing about how many copies a tester can produce.
