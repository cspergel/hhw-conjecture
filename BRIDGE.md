# Rolling disjoint triples with an evolving network of links

Unreviewed asymptotic reduction, conditional on [ROOT](ROOT.md), [PACKETS](PACKETS.md), [NETWORKS](NETWORKS.md) and [WINGS](WINGS.md). This combines the rolling and terminal arguments for a particular class of networks. There is no assumption limiting the size or number of cycles of the link graph. The underlying triple vertices must be disjoint and the two-item links must form a matching **on items**, not necessarily on vertices.

As before let $N=3d+2$, suppose the optimal height is at most $3d-1$, with $M(d,3d)=3d-1$ and $M(l,3l+2)=3l$ for $1\le l<d$. Let $H=\lfloor d/80\rfloor$, for sufficiently large $d$. Each step uses an optimal first query on the current restricted family. A step need not be on the same original transcript as the previous step.

**Proposed conclusion.** Either the rules below reach $R\ge H/10$ or at the count stop
$$
1.4R+.0044(B-10C)_+
\ \ge\ .00038 H+.015v+.089q+.057J .
\tag{1}
$$
Here $R$ counts the remaining fallback moves, $B,C$ are the unpaid and center-paid statistics of WINGS on separate four-item components, $v$ counts surviving linked vertices, and $q,J$ count the two classes of vertex removals below. In particular, arbitrarily frequent queries joining distinct triple vertices, querying linked ports, or asking singletons on this network cannot by themselves account for the necessary losses. The argument does not rule out many fallback moves or unpaid padded tests.

## 1. Accounting

Use the A, M and four-set components of REVISITS, with the M tilt and cancellation counter of WINGS. Replace the old L component by an arbitrary network. Let $t=h+v$ count the disjoint triple vertices, with $h$ isolated. There are $l$ positive links, each between two positions in distinct vertices or between a vertex and one outside endpoint. Let $u$ count those outside endpoints. Write $F$ for truly free bits and put $P_*=F+u$. The outside endpoints are included in the bookkeeping only, never treated as free for a query.

Use $k,T$ for residual defective count and height charged. With $\mu=1.270715$, $\alpha=1845/949$ and $\eta$ from WINGS define
$$
U=T+2k+P_*/3+b/3-l-A/3-2M/3-N,\qquad
D=k-P_*/3-\mu t-4b/3-\alpha A-\eta M .
$$
Here $b$ counts positive four-sets. Initially $U=-4/3$, $D=-2/3$. $D$ is a control variable, not the actual count discrepancy.

A port is a triple position in a link. A private position is any other triple member. Use the following priority for occupied queries, apart from the correction override in §3. Each real step earns one. Fixing a bit removes it. Release positions with no remaining constraints.

1. For any queried port, fix it defective and delete its link and vertex. Alternatively, if no port was queried and two private positions in the same vertex are queried, require that pair positive and contract it, deleting the vertex. Count either by $q$.
2. If private positions of two distinct vertices are queried, require their pair positive, adding a link. Other queried positions are unrestricted. This is neutral in both variables.
3. For a singleton private query in a linked vertex, take a miss and voluntarily fix one of that vertex's ports defective. For a singleton on a dangling outside endpoint, take a miss, forcing the opposite port defective. Delete the vertex and the chosen link. Count either by $J$. A singleton in an isolated triple uses the old E miss and contraction.
4. Use the nonnetwork E moves of REVISITS and CENTERS, including both triangles. On an isolated triple with at least two free queried bits allow A creation. For exactly one isolated triple member with exactly one free bit and nothing else use the WINGS counter, counting cancellations by $K$. Never apply a two-item miss with additional padding.
5. Otherwise take a fallback $R$. Prefer a queried A, M or four-set and use its WINGS fallback. If there is a queried dangling outside endpoint, fixing it defective deletes its link. Otherwise fix a queried private position of a linked vertex defective and delete that vertex. These cases exhaust the remaining occupied queries: a lone touched isolated triple with only free padding was already handled. In particular an ordinary triple plus one free bit plus an occupied obstruction may use a fallback on the obstruction.

After removal a surviving link may have both ends outside vertices. Immediately contract each such isolated pair, counting these contractions by $c$. Link creation never uses a dangling endpoint. The component rules not explicitly changed here are exactly those in WINGS; $E$ counts its favorable moves other than ones now counted by $q,J$. Arbitrary choices within a rule may be deterministic.

Before cleanup the following increments hold.

| Move | Change in $U$ | Change in $D$ | Maximum increase in outside link endpoints |
|---|---:|---:|---:|
| $q$ | $2/3$ | $\mu-5/3$ | 2 |
| $J$ | $1/3$ | $\mu-4/3$ | 1 |
| Network $R$ deleting a vertex | $-1/3$ | $\mu-5/3$ | 2 |
| Network $R$ deleting only a link | $-1/3$ | $-2/3$ | −1 |
| Cleanup of a double-outside link | $-1/3$ | $-2/3$ | −2 |

For $J$ on a private singleton there are at most two ports initially and one is fixed. For the other $J$ case we lose the old dangling endpoint while exposing at most two more. Consequently
$$u+2c\le 2q+J+2R. \tag{2}$$
This will finance the reserve, including changes to the required count. In particular a link cannot be charged for two endpoints that were never exposed.

## 2. A certificate for initialization

Before four-sets appear, use the incidence graph between triple vertices and link clauses. An edge in this bipartite graph denotes their common bit. Let $\nu$ be a maximum matching size. For comparison fix each matched bit defective. Unmatched triples and unmatched links cannot intersect by maximality. Restrict each unmatched triple to a positive pair and contract all these and all unmatched links. For A or M fix its center. The prospective total removed defectives and extra charges are
$$ r=d-k+t+l-\nu+A+M,\qquad j=t+l-2\nu.$$

The value of $r$ never decreases in initialization. Indeed in a connected component of $a$ vertices and $b'$ links the matching covers $\min(a,b')$ incidences: assign the edges of a spanning tree to the nonroot vertices and, if an extra link exists, choose the root incident to that link and assign it there. This includes a single vertex and dangling links. Deleting both an incident vertex and a link thus reduces the maximum matching by at least one, even if the remainder splits. Deleting just one object cannot increase the matching. A cleanup deletes an unmatched outside pair and increases $d-k$ by one. Adding a link increases the matching by at most one. The other moves follow by substitution.

Write $m,S$ for the small free misses and correction singleton misses defined below. The identity
$$T+j-2r=m+S+E+K+q+J$$
follows from $j-2r=-2(d-k)-t-l-2A-2M$. The number of goods removed is at most $2m+S+E+2K+J$. Thus at first equality of the right hand side with $r>0$ there are $3r$ charges and at most $2r$ goods removed after the comparison. As long as $r<d$ the earlier row contradicts the budget. The right hand side grows by at most one per query. A first free miss with no stock at all already contradicts the $3d$ row. So the right hand side stays strictly below $r$ after starting.

## 3. Starting and steering the count

Stop at $R\ge H/10$ throughout. Let $G$ count free triple creations. Until $G+E=H$ require a triple hit on free queries of width at least three and take misses on smaller free queries (count $m$). While $D>0$ correct by taking a contracted free pair hit whenever the query contains two free bits, even with occupied padding (count $P$). Otherwise take a miss on a free singleton (count $S$) or use §1. This override prevents new A creation in correction.

For explicit room estimates, every triple vertex or A or M traces to a single free triple. No move duplicates a lineage. Hence up to correction exit
$$t+A+M\le G\le H,\quad q+J\le H,\quad l\le3H,\quad c\le H+R.$$
An E move that does not consume a lineage in correction must turn an A back into an isolated triple by the same-side pair rule. This can happen at most once per A present at entry. Thus $E\le3H$ cumulatively. Directly from the prospective comparison, or counting each new lineage once plus its later increases,
$$r\le G+P+E+R+l+c.$$
Indeed link creation and removal are already allowed by $l$ when dropping $-\nu$, a vertex removal spends its own lineage, and each E or R can add at most one extra defective beyond the lineage. It follows from §2 that $m+S\le 5H+P+2R$, and $m\le5H+2R$. While correcting,
$$0<D\le(2m+S-2P)/3+O(1)\le(10H+4R-P)/3+O(1).$$
All increments apart from the bounded cancellation counter and the indicated free moves are nonpositive. Thus $P\le11H$ and $r\le20H$ for large $H$, including the last step. These inequalities hold inductively up to any first equality or crossing. The comparisons have enough defectives and goods since $d\ge80H$, the active bits number at most $6H$ and at most $2r$ goods have been removed. Length is bounded by the available height.

After correction the same $U-D/2$ argument as in CENTERS gives
$$U\ge-O(1)+E/3-2R/3+2q/3+J/3-c/3.$$
In detail, $U-D/2$ respects the displayed increments since the network moves have nonpositive $D$ changes, the one-fresh counter has bounded total excursion, and free pair hits preserve the difference. Small free misses and free triple hits have nonnegative increments for the difference. The final crossing changes $D$ by a bounded amount, including at most two cleanup contractions. If correction was unnecessary use $U$ directly.

Use BALANCE's free rules from now on. Until $D\ge0$ take free misses up to width three and four-set hits above that. Then switch permanently to singleton cycles miss, miss, hit and pair cycles miss, contracted hit. On free triples start a separate counter at zero, taking a hit and adding $1-\mu$ when nonnegative, otherwise a miss and adding one. Use four-set hits on larger free queries. These counters advance only on their own free queries. Occupied queries still use §1. The $U$ bound persists by nonnegative partial sums and $D$ stays bounded above by 5.

Let $m_g$ be the actual Gibbs mean of the $v$ linked vertices with their $u$ outside endpoints. Stop when
$$Z_*=k-\mu h-m_g-4b/3-\alpha A-\eta M-F/5\le 20.$$
This begins well above 20 since $k\ge d-20H$, $F\le3d+2$ and at most $6H$ bits are constrained. The change is bounded: write the network mean including ordinary isolated vertices first under Gibbs and correct the isolated vertices individually. Only constantly many vertices change isolation. The coupling of CHAINS §3 bounds the mean shift per clause deletion or insertion by one. For changing vertex sets, add unused positions as independent bits first, delete obsolete clauses before adding new ones, then remove unused positions. Only constantly many bits or clauses change in each step, even when components split.

While $Z_*>20$ the actual defective count exceeds the minimum by more than twenty. Any local move can be imposed from a minimum assignment by turning on the selected positions or, for a miss, turning on their affected partners as needed. At most a bounded local set is needed (at most two triple vertices and incident links for a new link, one vertex for a cleanup batch, or the small components of WINGS). The prescribed local minimum increases by less than twenty. Also $k$ is at most half the live item count plus 5 by $D\le5$, giving ample goods. In particular the live count exceeds 30 and more than ten goods remain. The families are increasing before the count, so one can pad to the required count and there are multiple assignments. The rolling process must stop by the height budget.

## 4. Paying the reserve and count shift

Before imposing vertex successes, condition on all link successes. A port now has mean $5/9$, a private position mean $1/5$. A vertex incident to $i$ links has initial failure probability $y_i=(4/9)^i(.8)^{3-i}$. After any preceding vertex successes the insertion estimate of NETWORKS §2 bounds that probability by $y_i/.715^i$. To bound the mean use the exact derivative rather than summing per-clause coupling errors.

At variable odds $z$ the failure weights are $y_i(z)=(2+z)^{-i}(1+z)^{i-3}$. Write $P$ for the probability all vertices succeed conditional on the links. By inclusion-exclusion, $P$ is the independence polynomial on the genuine link graph at activities $-y_i(z)$: adjacent failures are impossible and any independent set of failures uses disjoint links. For a vertex $a$ of degree $i$ counting all its links, let $p_a$ be its failure probability conditional on every other vertex succeeding. Deleting the closed neighborhood in the polynomial gives
$$-\frac{y_i}{P}\frac{\partial P}{\partial y_a}=\frac{p_a}{1-p_a}.$$
Indeed the numerator before division by $P$ is exactly the probability that only $a$ fails. Here use a separate variable per vertex before specializing. Taking $z\,d/dz$ of the log partition sum at $z=1/4$ thus gives
$$
m_g=\frac59u+\sum_a\left[
\frac{5i}{9}+\frac{3-i}{5}+
\left(\frac{i}{9}+\frac{3-i}{5}\right)\frac{p_a}{1-p_a}
\right].
$$
The three bracket bounds after subtracting $\mu$ are less than .023, .230 and .502 respectively. Consequently
$$m_g-\mu v-u/3\le .502v+.223u.$$

Let $I=1$ only if neither correction nor a switch occurred. Following the free and occupied changes to $D$ as in WINGS gives at the count stop
$$
F\le 7.5 X,\quad
X=40+.271HI+.045A+1.11(E+R)+.396q+.063J+.667c+.502v+.223u .
$$
Indeed $2F/15=Z_*-D+(m_g-\mu v-u/3)$. The initial free triple cost is needed only without any crossing. The number of A creations is at most $A+E+R$, their cost below .045 each. The other nonnetwork losses are bounded by $1.06(E+R)$ and the bounded counter excursion.

Give the linked network an exact layer near its original Gibbs mean. The layer estimate of TREES §4 and the reserve-1/4 bound of NETWORKS show that this exterior contributes entropy at least
$$2k_g+u/3-l+.0719v-u/4-o(v)-O(1)$$
where $k_g$ is its assigned count. Round all populations as in WINGS, adjusting a largest one by a bounded amount since $Z_*=O(1)$. The network can absorb a bounded adjustment when large by the two-sided layer estimate. It can be drawn entirely as exterior before the WINGS experiment. Nothing about its internal assignments is supplied to the tester. This use of a larger reserve avoids imposing any separate packet policy on network bits.

Combine that entropy with the $U$ bound, WINGS §5, and the free-item loss below $.086X$. The resulting excess over $N$ is at least
$$
.0003948h+.11b+.223A-.00362M+.005(M-B)+.045C
+.0719v-u/4+E/3-2R/3+2q/3+J/3-c/3-.086X-o(H).
$$
A dangling endpoint costs $.25+.086(.223)$, more than half the cleanup cost $1/3+.086(.667)$. By (2) charge the endpoint price to at most $2q+J+2R$ units. The $q$ margin exceeds .09, the $J$ margin exceeds .058 and the $v$ margin exceeds .028.

At startup exit and thereafter the stock satisfies
$$H\le h+v+A+1.308M+q+J+2.308(E+R)+O(1).$$
Indeed the original $G$ lineages survive or are consumed by $q,J,E,R,K$, and $H-G$ was already counted in $E$. The bound for $K$ follows from WINGS. Therefore the excess is at least
$$
.0003948H+.027v+.089q+.057J+.10(b+A)+.20E
-1.4R-.0044(B-10C)_+-.024HI-o(H).
$$
If $I=1$ we can pay the last startup loss from $.10(b+A)+.20E$ alone. Otherwise assume for contradiction $b+A+2E<.24H$ on this no-crossing branch. Then $q+J\le H$, $v+A+M\le H$, $c\le H+R$, $u\le3H$, and $X<4H$ for large $H$. All free misses including startup used at most $3X$ bits, by the same $D$ accounting. In $P_*$ the only other decreases are free triple creation, four-set creation, A and M creation, cleanup and deleting a dangling endpoint. Thus
$$
3d+2\le 7.5X+u+3X+3H+4(b+E+R)+2(A+M+E+R)+c+R,
$$
which is less than $60H$ for large $H$, impossible. This proves (1) with room for the sublinear errors.

## 5. Scope and checks

[test_bridge.py](test_bridge.py) checks small incidence matchings by subset dynamic programming, endpoint exposures, the mean and entropy bounds by direct summation, and the final margins. The tests are not a proof for arbitrary networks.

The difficult residual cases include a private position of an already linked vertex with exterior padding, multiple outside endpoints, visits to A or M wings that the favorable rules do not capture, and single-member visits to four-sets before the refinements below. In particular this does not show that arbitrary high-degree hypergraphs can be handled by paying a reserve. The terminal unpaid M statistic of WINGS also remains.

## 6. Further reductions before using a fallback

The same conclusion holds with these additional rules, in the displayed order, immediately before an R move. These variants are optional. In particular a singleton query during balancing never needs an R move.

* With at least three truly free bits during startup take a free triple hit, counted in $G$. With at least four truly free bits during balancing take a four-set hit. Both restrictions leave every other queried position unrestricted. The correction override still applies.
* For exactly one private position of a vertex with exactly one incident link plus one truly free bit, if the WINGS cancellation counter is negative, take a miss and fix the sole port defective. The two goods and one defective removed decrease $t,l$ each by one and preserve $P_*$. Thus $U$ is unchanged, $D$ increases by $\mu-1$, and this counts as one cancellation $K$, increasing the counter by the same amount. No new endpoint is exposed. The prospective $r$ does not drop by the same matching argument and $T+j-2r$ increases by one. Nothing changes in the bounds on $K$ or the stock.
* For a singleton wing of A, miss and fix its center defective. This releases three free items, raises $U$ by $1/3$ and changes $D$ by $\alpha-2<0$. Count it by E. Before four-sets it adds one to $T+j-2r$, removes one good and does not change $r$.

For the following two cycles use separate counters starting **only at balancing entry**, also before R. Let $p,w$ be the respective numbers of moves. They are not counted by E or R.

* On a singleton noncenter in M, repeat four misses and one hit. On a miss fix x defective and release the other two positions. The changes are $1/3$ in $U$ and $\eta-5/3$ in $D$. On a hit apply the old R restriction. This costs at most $2/3$ in $U$ and drops $D$ by at least .55 and at most one. Thus $U$ gains at least $2p/15$ in aggregate. A complete cycle lowers $D$ and any partial excursion upwards is below .09.
* For a single four-set member with at most one free bit and no other queried items, or one member each of two four-sets with no padding, repeat three misses and two hits. A miss turns each touched four-set into an isolated triple, earning at least $1/3$ in $U$ and increasing $D$ by at most $4/3-\mu+1/3<.396$. A hit fixes one queried four-set member defective, loses $1/3$ in $U$ and lowers $D$ by $2/3$. Thus $U$ gains at least $w/15$ and full cycles lower $D$. The largest upward excursion is below 1.19.

For explicit bookkeeping, allow $D\le8$ and replace the constant 40 of $X$ by 50. The count stop is still feasible: each component mean in $D$ is at most half its size, and in fact every coefficient per item is at most $.424$. Thus for live size $n'$ and $Z_*>20$, $20<k\le .424n'+8$, so more than eight goods remain. A move removes at most two prescribed goods and can be realized with room to contract. The bound on $X$ grows by at most $p+.27w$ from downward excursions. The number of A creations is unaffected, and the cancellation bound can use $K\le .308(M+E+R+p)+1$. The stock inequality on the right gains at most $1.308p$ as a loss allowance; shrinking four-sets can only add lineages. The extra margins are therefore at least
$$
(2/15-.086-.0003948(1.308))p+(1/15-.086(.27))w>.046p+.043w
$$
whenever either count is nonzero.

In the no-crossing case additionally allow $.046p+.043w$ to pay the $.024H$ loss. If insufficient together with the earlier terms then $p,w<.56H$. The number of original or newly created triple lineages is at most $H+2w<2.12H$. Consequently $q+J,v+A+M\le2.12H$, $u\le6.36H$, $c\le2.12H+R$ and the enlarged $X$ is below $8H$ for large $H$. The free-stock estimate becomes
$$
3d+2\le10.5X+u+3H+4(b+E+R+2w)+2(A+M+E+R+p)+c+R+w .
$$
The last $w$ allows free goods removed with a four-set miss. The right side is below $120H$, still impossible. Hence (1) persists. This extension leaves, among others, private-position queries with padding when the cancellation test does not apply.
