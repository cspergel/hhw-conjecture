# Which revisits are forced?

Unreviewed proof draft, conditional on the reductions in [ROOT](ROOT.md) and the packet bound in [PACKETS](PACKETS.md). As in [BALANCE](BALANCE.md), consider a first failure giving $N=3d+2$, height at most $3d-1$, $M(d,3d)=3d-1$ and $M(l,3l+2)=3l$ for $1\le l<d$. Take $d$ sufficiently large. This is a rolling sequence of optimal first queries, allowing reoptimization after each reduction.

**Claim.** Put $H=\lfloor d/50\rfloor$. The rules below force
$$R+M/60\ \ge\ H/2200.$$
Here $R$ counts fallback moves in §2, and $M$ counts **surviving** four-item components with a triple and a pair sharing a center. Neither a first cross-query between isolated triples nor a visit to the center of any linked component counts as a fallback. Even an arbitrary number of one-fresh-item links that subsequently clear through their centers is allowed. The tradeoff leaves both fallback queries and unresolved links open.

## 1. Components

Keep free items ($F$), positive triples ($h$), positive four-sets ($b$) and the following disjoint components. A string denotes the OR of its letters required positive. Different components have disjoint alphabets.

| Count | Clauses | Centers | Partition sum at 1/4 | Mean |
|---|---|---|---:|---:|
| $L$ | xab, ycd, xy | x,y | 2425/4096 | 1254/485 |
| $A$ | xab, xcd | x | 949/1024 | 1845/949 |
| $M$ | xab, xy | x | 161/256 | 12/7 |

The sum is over feasible local assignments of weight $4^{-i}$ for $i$ ones. Normalize these weights for the mean. Write $\lambda,\alpha,\eta$ for the three means, $\mu=1.270715$, $k$ for remaining defectives and $T$ for accumulated height charges. Define
$$
U=T+2k+F/3-N+b/3-L-A/3-2M/3,
$$
$$
\Delta=k-F/3-\mu h-4b/3-\lambda L-\alpha A-\eta M,\qquad Z=\Delta+2F/15.
$$
Start at $U=-4/3$, $\Delta=-2/3$. For queries on free items only use the BALANCE table, with four-set creation now neutral in $U$.

## 2. Queries touching components

Use the first applicable rule, breaking ties in any fixed way. When requiring a hit on a subset, leave surplus queried items unrestricted. Contract isolated positive pairs as in [DRAFT §1](DRAFT.md), charging one extra and returning a free spare. Every real query earns one.

* **E.** If a center is queried, fix it defective. In $L$ this leaves the other triple. Release all unconstrained items.
* **E.** If two queried items belong to one ordinary triple or four-set, or are two wings on the same side (ab or cd) of a listed component, require that pair positive and contract it. In $L$ this leaves $M$, in $A$ an ordinary triple, and in $M$ also contract the now isolated xy.
* **E.** For a query consisting solely of one ordinary triple member, take a miss and contract the remaining pair.
* **C.** If two distinct ordinary triples are touched, require their two queried members to form a positive pair, creating $L$. Otherwise if an ordinary triple member and at least two free items are queried require that member and two free items positive as a pool, creating $A$. With just one free item create $M$ by requiring the pair positive.
* **R.** Otherwise pick a touched component other than an ordinary triple. Such a component exists by the previous rules. In a four-set fix a queried member defective. In $L$ fix a queried wing and the opposite center defective, freeing the other four items. In $A$ fix a queried wing defective, keeping the other triple. In $M$ fix a queried y defective if present, retaining xab. Otherwise fix a queried wing defective and contract xy.

Let $E,R$ also count those moves. The following local bounds follow by substitution. The bracket in the last column bounds the change of $\Delta$.

| Class | Minimum change of $U$ | Change of $\Delta$ |
|---|---:|---:|
| C | 0 | $[-.111,0]$ |
| E | 1/3 | $[-1,0]$ |
| R | −2/3 | $[-1,0]$ |

For instance creating $L$ changes $\Delta$ by $2\mu-\lambda$ and $U$ by zero. A subsequent center hit changes $\Delta$ by $\lambda-\mu-5/3$ and $U$ by $2/3$. See [test_revisits.py](test_revisits.py) for exact rational checks of all rows.

## 3. Getting started

Stop at any time if $R\ge H/2200$. Before creating four-sets define
$$r=d-k+h+2L+A+M,\qquad j=h+L.$$
These are the total removed defectives and extra pair charges if we finish by restricting each ordinary triple to a positive pair, fixing one center of each listed component defective and restricting the surviving triple in each $L$ to a positive pair, then contracting all these pairs. Use this only as a comparison.

First, until $r=H$, take triple hits on free queries of size at least three, otherwise misses. Write $m$ for these misses. Then while $\Delta>0$ take pair hits with contraction on free queries of size at least two, otherwise singleton misses. Write $P,S$ for the latter phase's pair hits and singleton misses. In both phases apply §2 whenever possible. Put $G=r-P$.

For each §2 move $r$ increases by zero or one. Whenever it increases, $\Delta$ drops by at least $.55$. Also $T+j-2r$ increases by at least the number of goods removed in that move. Indeed the only such removal is the singleton miss on an ordinary triple, earning two charges and losing one prospective contraction. For the other rows substitute the component changes, as in the test. Thus if $s$ counts these occupied singleton misses,
$$T+j\ge2r+m+S+s,\qquad g\le2m+S+s$$
for total removed goods $g$. At first equality $m+S+s=r>0$ the comparison gives $3r$ charges and $g\le2r$, contradicting the earlier row at $d-r$. A first free miss with $r=0$ contradicts $M(d,3d)=3d-1$. Hence $m\le H$ and $m+S+s<r$ once started.

During correction, while $\Delta>0$,
$$
0<\Delta\le(2m+S-2P)/3-.55(G-H)
\le(H+G-P)/3-.55(G-H).
$$
Consequently $G\le6H$, $P\le4H$ even allowing the last step. These estimates apply inductively up to the first stop or contradiction. There are ample goods and defectives since $r\le10H$, $g\le2r$ at the comparison and each live component uses at most six items per prospective defective. In particular $F\ge3d-90H$ and $Z\ge .4d-1-r>10$ since each component mean minus one fifth its size is at most its prospective defective count. If the phases continued indefinitely $T$ would exceed the budget.

At exit
$$U\ge-4/3+E/3-2R/3.$$
Without correction this is immediate. Otherwise track $U-\Delta/2$ from the start. The initial value is $-1$, free triple hits and small misses have nonnegative increments, and pair hits during correction preserve it. All §2 moves contribute at least their table lower bounds. The last crossing has $\Delta\ge-1$ (possibly below $-2/3$). For a crossing by a §2 move its entire $-\delta\Delta/2$ increment cancels the overshoot loss, and a pair crossing loses at most $1/3$. This proves the estimate.

## 4. Balancing

Keep §2 and the $R$ threshold. Stop also at $Z\le10$. Until $\Delta\ge0$ answer free queries of size at most three by misses, larger ones by four-set hits. At that first crossing switch permanently to the free cycles of BALANCE. Singletons repeat miss, miss, hit. Pairs repeat miss, contracted hit. Triples use a counter starting at zero, taking a hit and adding $1-\mu$ when nonnegative, otherwise missing and adding one. Larger queries create four-sets. Counters advance only on their own free moves.

The $U$ bound persists by nonnegative partial sums. Always $\Delta\le4$ by the bounded cycle excursions and the nonpositive §2 increments. While $Z>10$, $k$ exceeds the sum of the component means plus $F/5$ by more than ten. This leaves room to impose any specified local restriction above, even when two components are involved. There are also ample goods, since $k\le F/3+\mu h+4b/3+\lambda L+\alpha A+\eta M+4$, and every component mean is at most half its size. More explicitly, writing $n$ for remaining items gives $n/2>10$ from $Z>10$, so $n-k\ge n/2-4>6$. Each component supports every count from its minimum to its size, and the restrictions used have feasible local minima increased by at most four. The families are nontrivial by these count margins. Each step earns depth and changes $Z$ by a bounded amount. Thus if the $R$ threshold is avoided we reach $Z=O(1)$.

Write $J=L+A+M$, $D=E+R$, and $I=1$ if the switch never occurred, zero otherwise. The number of C moves so far is at most $J+D$ since each lost component requires a counted move. Consequently at this stop
$$ F\le7.5X,\qquad X=20+.271HI+.111J+1.23D.$$
Indeed $2F/15=Z-\Delta$. After switching count just the bounded cycle loss and §2 losses. Without a switch the initial free triple hits number at most $H$, and if correction occurred its final overshoot was at most one. All subsequent free moves before a switch have nonnegative change in $\Delta$.

The stock at the stop satisfies
$$H\le h+2L+A+M+3D.$$
At $r=H$, the already removed defectives number at most twice the number of E and R moves. Thereafter the displayed component sum can decrease by at most two per E or R move, and C moves preserve it.

## 5. Exact count and payoff

Set $n$ equal to the residual item count. Since $Z=O(1)$, use the independent populations of PACKETS §§6–7, adding the three finite types of §1. Choose free count near $F/5$. For each listed population round its pattern multiplicities to the normalized weights, randomly permuting the resulting multiset. The entropy per component is asymptotically twice its mean plus the log base two of its partition sum, by multinomial counting. Adjust a largest population by a bounded count to reach $k$ exactly, using consecutive admissible counts with positive mass. Bounded populations can be fixed at bounded cost. Draw all outside data before the deferred triple packets. The unrestricted full-family reductions of PACKETS still apply. The error is $o(n)+O(1)$, uniformly since there are finitely many populations. For bounded $n$ use the trivial lower bound with bounded error.

After adding $T$, subtracting $N$, and using the $U$ estimate, the height excess is at least
$$
-4/3+E/3-2R/3+.0003948h+.11b+.243L+.223A-.002417M
-(1/3-\log_2(5/4))F-o(n)-O(1).
$$
The negative sign for $M$ is essential. The local entropy optimum for $H_{\rm Shannon}-2\,\mathbb E i$ equals $\log_2(161/256)$ by nonnegative relative entropy, so simply changing its distribution cannot close this loss.

Since $7.5(1/3-\log_2(5/4))<.086$, substituting $X$ bounds the excess below by
$$
.0003948(h+2L+A+M+3D)+.10(b+L+A+E)
-.80(R+M/60)-.024HI-o(n)-O(1).
$$
For example the required allowance on $M$ is $.002417+.086(.111)+.0003948<.80/60$.

Suppose $R+M/60<H/2200$. When $I=1$, at least $.5H$ of $b+L+A+E$ must be present. Otherwise $J<.53H$, $D<.51H$, and $X<H$ for large $H$. From balancing entry, free misses have removed at most $3X$ items by the same $\Delta$ accounting. Four-set creations used at most $4(b+D)$ free items and C moves at most $2(J+D)$. Hence
$$3d-90H\le F+3X+4(b+D)+2(J+D),$$
impossible since the left side is at least $60H$ and the right side below $17H$. Thus the $.024HI$ term is covered in either case. Finally $n\le3d+2=O(H)$, and the remaining leading margin is at least $(.0003948-.80/2200)H>0$. This contradicts the budget.

## 6. Review and limits

Separate re-derivations of the two predecessor arguments found no fatal error under their stated hypotheses. For PACKETS the entropy potential uses the height of the full restricted family and the entropy of the current projected assignment given the observation history. In comparisons outside the actual packet support evaluate the same fixed OR on the comparison bits. The recomputed isolated-triple excess is about .0003948681352. For BALANCE the initial small-miss exclusion uses the $3d$ row, and a four-set return transfers the lost four-set allowance to the cumulative return allowance. These reviews do not independently certify this extension.

The remaining moves include queries on wings of existing linked components, single members of four-sets, and the possibility of many surviving $M$ components. A pair connecting two previously unlinked ordinary triples is handled only at creation and through the listed follow-ups. Nothing here assumes arbitrary chains of links have positive surplus.
