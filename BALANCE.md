# Forcing returns to previously hit groups

Unreviewed application of [PACKETS](PACKETS.md) in the reduced first-counterexample problem of [ROOT](ROOT.md). Use $N=3d+2$ and putative height $3d-1$, with the earlier rows satisfying $M(l,3l+2)=3l$ for $1\le l<d$. The argument is for sufficiently large $d$.

**Result.** In the minimax reduction process below a hypothetical optimal strategy of the stated height must incur at least $\lfloor d/100\rfloor/5000$ returns along the reductions. A return here means a query on any still retained triple or four-set, counted once regardless of how many are touched. Queries only on free items may have any size. This is a necessary condition on a rolling sequence of optimal queries. The sequence can change trees after a restriction or contraction, so it need not be one path of the initial tree.

## 1. State

Write $F,h,b$ for counts of free items, isolated positive triples and isolated positive four-sets. Let $k$ be the residual defective count, $T$ the accumulated depth charge and $\mu=1.270715$. Track
$$
W=T+2k+F/3-N,\qquad
\Delta=k-F/3-\mu h-4b/3,\qquad
Y=\Delta+F/3.
$$
Initially $W=-4/3$, $\Delta=-2/3$, $Y=d$. Take the first query from an optimal tree on the current family. Every query earns one charge. On a free hit of width at least $j$ we may require just $j$ of its members positive as a pool, leaving any surplus free. For $j=2$ immediately contract the positive pair, earning another charge and returning one spare to the free pool. A singleton hit fixes a defective. Misses fix all queried items good.

| Move | Change of $W$ | Change of $\Delta$ |
|---|---:|---:|
| Miss of size $i$ | $1-i/3$ | $i/3$ |
| Singleton hit | $-4/3$ | $-2/3$ |
| Pair hit and contraction | $-1/3$ | $-2/3$ |
| Triple hit | $0$ | $1-\mu$ |
| Four-set hit | $-1/3$ | $0$ |

For a return at any time, choose one queried member of a retained group of size $j=3$ or $4$, fix it defective and release its $j-1$ partners as free. Other groups stay intact. This costs at most $1/3$ in $W$ and decreases $\Delta$ by at most $2/3$, by direct substitution. Count such moves by $R$. Write $G=h+b+R$ for all groups ever created.

## 2. Initialization

Put $H=\lfloor d/100\rfloor$. Stop successfully at any time once $R\ge H/5000$. On other paths apply the return rule throughout, including during initialization. Until $G=H$, require a positive triple on free queries of size at least three and a miss on smaller free queries. If the number $m$ of small misses reaches the current $G>0$, restrict all remaining triples to pairs and contract. Then $T+h=3G$ and $g\le2G$ goods have been removed. The earlier row on $d-G$ defectives with at least $3(d-G)+2$ items gives a total charge of at least $3d$, impossible. A first small miss with $G=0$ already contradicts $M(d,3d)=3d-1$.

At $G=H$, if $\Delta>0$, take a pair hit on any free query of size at least two, otherwise a singleton miss. Continue until $\Delta\le0$ or the return threshold. If there have been $P$ such pair hits and $S$ singleton misses, $m+S$ must stay below $H+P$. At first equality, contracting the $H-R$ remaining triples after restriction gives $T+h=3(H+P)$ and the number of goods removed is at most $2(H+P)$, again a contradiction. This argument only needs the first $O(H)$ moves: while strict inequality persists,
$$
\Delta=-2/3-(\mu-1)H+(g+S-2P)/3+(\mu-5/3)R
\le -2/3-(\mu-1)H+H-P/3
$$
where $g\le2m$ is the initial good count. Thus correction terminates within $O(H)$ moves. All these restrictions have ample free goods and defectives since $P\le3H$, $S\le4H$, $k\ge d-4H$, and $F\ge3d-12H$.

At the end $W\ge-4/3-R/3$. If correction was unnecessary this follows from the move table. Otherwise $W-\Delta/2=-1+(\mu-1)(H-R)/2+m-g/2$ at correction entry. Pair hits preserve this difference, singleton misses increase it, and each return decreases it by $(\mu-1)/2$. Thus it stays at least $-1$ and the last crossing has $\Delta\ge-2/3$. In either case $\Delta\ge-2/3-(\mu-1)H-2R/3$.

## 3. Balancing and stopping

Keep the same return threshold. Otherwise proceed until $Y\le0$. When both apply use the return alternative. Always use the return move if the query touches a retained group.

While $\Delta<0$ initially, answer free queries of size at most three by misses and larger ones by four-set hits. At the first $\Delta\ge0$ switch permanently to the following rules. Each cycle advances only on the corresponding free query size.

- Singletons repeat miss, miss, hit.
- Pairs repeat miss, hit with contraction.
- For triples start $\tau=0$. On $\tau\ge0$ take a triple hit and add $1-\mu$ to $\tau$, otherwise miss and add one.
- At size four or greater require a four-set hit.

The singleton and pair cycles have nonnegative partial sums for both $W$ and $\Delta$, with bounded partial sums. The triple counter stays in $[1-\mu,1)$ and is the triple contribution to $\Delta$. Thus at all times $W\ge-4/3-R/3-b/3$, and after the switch $\Delta\ge1-\mu-2R/3$. Before the switch $\Delta\ge-2/3-(\mu-1)H-2R/3$. In both phases $\Delta$ is bounded above by a constant. The bound on $W$ includes the initialization cost, with returns counted cumulatively.

Feasibility follows from $h+b\ge(1-1/5000)H$ before the return threshold. While $Y>0$ there are linearly many spare defectives relative to $h+b$, and the upper bound on $\Delta$ gives ample goods. Every move changes $Y$ by a bounded amount. The residual family cannot be singleton in this range by symmetry and the available counts. Every reduction earns at least one test, so a stop must occur.

Suppose the count stop $Y\le0$ occurs first. Then $Y=O(1)$ and after the switch $F\le 3(\mu-1)+2R$. If the switch never occurred, $F\le 2+3(\mu-1)H+2R$ and $b\ge .70d$ for sufficiently large $d$. Indeed the free misses in this phase have removed at most $2+3(\mu-1)H+2R$ items, since each removed item increases $\Delta$ by $1/3$. The only other decreases in $F$ come from creating four-sets. Thus
$4(b+R)\ge3d-12H-4-6(\mu-1)H-4R.$
In either case $F/3\le R(2/3)+.01b+O(1)$.

Fix the residual free items good. By PACKETS §7 the accumulated and remaining height together are at least
$$
N-4/3-R/3-F/3+.0003948h+.11b-o(G)
\ \ge\ N+.0003948(G-R)-R-o(G).
$$
Here $.01b$ is absorbed by the $.11b$ surplus and constants by the error term. Since $R<H/5000\le G/5000$ and $G\to\infty$, this exceeds the putative budget, a contradiction.

The remaining case is substantial. The tester may revisit occupied groups frequently. This proof charges a whole group for such a move, even if a more careful analysis might preserve most of its value.
