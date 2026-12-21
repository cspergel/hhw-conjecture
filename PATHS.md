# Extending an exposed pair and charging whole paths

**Unreviewed draft.** Proposed asymptotic result: individual testing is minimax for $D<N\le 2.901D$ for sufficiently large $D$. Here $D$ is the known defective count and $N$ the original population. This argument depends on [CHAINS.md](CHAINS.md), especially its coupling and stopping lemmas, and on the isolated-pair reduction in [DRAFT.md](DRAFT.md). No independent verification, novelty or resolution at 3 is claimed.

## 1. A single move change

Keep the rules, notation and cleanup of CHAINS, section 1. Regard items as vertices and pair clauses as edges of a multigraph. Ignore vertices with no pair edge. Each component is a path or cycle because item degree in **all** clauses is at most two. Two parallel edges count as a cycle. Each path endpoint is free if it belongs to no triple and attached otherwise. The two attachments may be to the same triple.

Insert the following move **after rule 4 and before rule 5**. If a query consists of the free end of a one-edge path with one attachment, together with a completely unused item, answer positive and add the query as a pair. This extends the path by one, even if the cap would have fired. It prevents a negative pair test on that end from forcing the attached item defective and simultaneously disrupting its triple.

Use the following component weights, with sum $W$.

| Component | Weight |
|---|---:|
| One edge with two attachments | 0 |
| Path with two free ends | 1 |
| All others, including cycles | 3/5 |

A single edge with two free ends occurs only before cleanup. Contracting it exchanges weight one for one removed defective and leaves $R=r+W$ unchanged. After cleanup, $W\le 3e/5$ since every weight-one path then contains at least two clauses.

## 2. Accounting

Write $r$ for removed defectives, $g_i$ for goods from negative queries of size $i$, $e$ for remaining clauses and $z$ for bonus moves, as in CHAINS. We claim

$$
t\ge 2r+g_2/2+g_1+e+z,\qquad g_2\le 2r+e,\qquad
R\le 3g_2/5+2g_1+17z/5+4.
$$

The first two invariants are unchanged since the extension pays one test for one clause. Here is the full weight check for the third.

- Exposing a path endpoint by deleting a triple increases weight by at most $3/5$. Attaching a previously free end never increases it.
- Adding a positive triple can only attach ends. Joining two free ends by a new pair merges two paths or closes a cycle. If merging two paths with one free end each, the new weight is at most $3/5$ against $6/5$ before. If at least one path has both ends free, the previous weight is at least one. A cycle closure replaces one by $3/5$. The special extension leaves the weight unchanged.
- Rule 1 fixes one item and deletes its two clauses. For two triples, at most four endpoints become free, costing at most $12/5$ in addition to the defective. For a pair and triple, the deleted pair is terminal in its path. The remaining path, if any, can increase weight by at most $2/5$ because a path of length at least two initially weighs at least $3/5$. Deleting the triple exposes at most two more ends. For two pairs, the edges are adjacent. Removing them creates at most two paths, with total weight at most two. In all cases $\Delta R\le 17/5$. Rule 3 contracts a pair and exposes at most one other end, within the same bonus allowance.
- At the cap $2r+e<g_2+2$, hence $R<3g_2/5+6/5$. Fixing a degree-one item in a triple exposes at most two ends. Fixing a degree-one item in a pair deletes a terminal edge. Contracting a new isolated pair costs one unit of $R$. Thus $\Delta R\le 11/5$, within the additive constant.
- For a negative answer at most one queried item belongs to a clause. Shortening a triple to a pair creates at most one new path or cycle, possibly by joining old paths. Thus $\Delta R\le1$, including any cleanup. If a pair shortens, its other item is forced defective. On a path of length at least two this deletes the first two edges. A path with both ends free already weighs one. With one free end the remaining path, if any, still has an attached far end and weighs at most $3/5$. Thus $\Delta R\le1$. On a one-edge path with one attachment only a singleton query can take this negative branch. We lose $3/5$, remove one defective and expose at most two further ends. This gives $\Delta R\le8/5$, paid by the singleton allowance.

These changes affect only a bounded number of clauses. The fact that some paths can be long does not change the mean bound in CHAINS, section 3.

## 3. Probability bound on paths

Take independent Bernoulli bits with $p=209/1000$, $q=1-p$. Put $a=-\log_2 q$, $b=-\log_2 p$, $\lambda=b-2$. For the event $E$ of hitting every clause we claim

$$ e+\log_2\Pr(E)\ge -\lambda W. $$

As in CHAINS, splitting a shared bit into independent copies in its two clauses can only decrease the probability. Call the probability multiplied by two per clause the factor.

Detach all paths of length at least two from triples by splitting, and split one shared bit in each cycle to open it. For a path of $k$ edges with independent input bits its factor $F_k$ obeys

$$F_2=4(p+qp^2),\quad F_3=8(3p^2-2p^3),\quad
F_k=2pF_{k-1}+4pqF_{k-2}\quad(k\ge4).$$

Condition on the first vertex. If absent, the second vertex must be present, satisfying the first two clauses. Both initial factors exceed $(4p)^{3/5}$ and the recurrence coefficients sum to more than one. Thus every such component pays for itself using its weight, since $4p=2^{-\lambda}<1$.

## 4. The remaining single edges and triples

Split direct triple-to-triple overlaps. For every single edge with two attachments draw an edge between the corresponding triples in an auxiliary multigraph, including loops. A single edge with one attachment is assigned to that triple in advance. At a triple let $l$ count these latter assignments. Orient multigraph edges toward the triple to which the pair is assigned. Write $j$ for total assignments including $l$.

First orient with indegrees at most half the degree rounded up, by Euler tours after pairing odd vertices with temporary edges. Since the multigraph degree is at most $3-l$, every triple with $j=3$ has $l\ge2$.

While there is a directed path from a vertex with $j=0$ to a vertex with $j\ge2$, reverse a simple such path. It replaces the zero by one and decreases the final load by one. Thus it terminates, creates no new load three, and preserves the condition on load three.

Let $S$ consist of vertices from which some vertex of load at least two is reachable, allowing paths of length zero. No member of $S$ has load zero, and no directed edge enters $S$. Consequently

$$
\sum_{v\in S} (j_v-l_v)
\le \tfrac12\sum_{v\in S}(3-l_v).
$$

Indeed the left side counts internal edges, each consuming two incidences. This choice of $S$ is important because vertices of load zero cannot pay the linear estimate below.

Split each assigned pair from its other attachment if present, retaining just one adjacency even for loops. Every resulting block is a triple with $j$ distinct attached pairs. Its factor is

$$A_j=2^{1+j}[(1-q^2)^j-q^3 p^j].$$

For the possibilities $j=1,2,3$, $0\le l\le j$, with $l\ge2$ if $j=3$ (seven possibilities in total), the required estimate is

$$\log_2 A_j+(3/5)\lambda l\ \ge\ (19/100)(3/2-j+l/2).$$

This is checked by the integer comparison $A_j^{200}/(4p)^{120l}\ge 2^{19(3-2j+l)}$ in [test_paths.py](test_paths.py). The right sides sum to a nonnegative number on $S$. Outside $S$, $j$ is zero or one and $A_j>1$. Multiplying factors proves the probability bound.

## 5. Conclusion and limitations

Use the same dense stop and count buffer as CHAINS, section 5. The initial mean $pN$ is below $D$ by a linear amount. In particular, no independence of whole paths after conditioning is assumed. The coupling controls variance and bounded edits directly. At the counting stop the remaining depth $L$ satisfies

$$
t+L\ge bD+a(N-D)+(1/2-a)g_2+(1-a)g_1+z-\lambda R-o(N).
$$

We have $0.3382<a<0.3383$ and $2.2584<b<2.2585$. Thus $1/2-a>3\lambda/5$, $1-a>2\lambda$ and $1>17\lambda/5$. The weight invariant leaves at least $bD+a(N-D)-o(N)$. The linear margin at $N=2.901D$ exceeds $0.0003182D$ before the sublinear loss. It increases as the ratio decreases. The counting stop therefore contradicts the individual upper bound for large $D$, and the dense stop supplies $N-1$.

The draft does not resolve the endpoint 3. An unrestricted collection of disjoint positive triples has factor $(2(1-q^3))^e$ and zero path weight. The current uniform probability estimate requires $p\ge1-2^{-1/3}$. Changing only the numerical tilt cannot reach 3. At the other end of the allowable range the cost inequalities impose further restrictions.

Run **python -m unittest -v** and **python test_paths.py**. The small-state checks do not certify the general mathematical argument.
