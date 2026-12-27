# A bounded-degree triple adversary for adaptive group testing

**Unreviewed proof attempt, December 2026.** Target: for sufficiently large $D$ and $D<N\le 11D/4$, individual testing is minimax. This is a partial target. The conjectured endpoint is $3D$. No claim of priority or independent validation is made.

## 1. What a reduction means

A state consists of $n$ remaining items, $d$ remaining defectives and a list of triples each required to contain a defective. Triples may repeat. Let $L$ be the minimum worst-case depth of a binary OR test tree distinguishing all feasible assignments. A reduction of cost $c$ means $L_{\rm old}\ge c+L_{\rm new}$. The accumulated cost can include inequalities between different decision trees. It need not be the length of a literal transcript.

We take the first test of an optimal tree, choose one possible outcome and may restrict the resulting family further. Fixing an item removes it and makes queries involving it either constant or equivalent to queries on the other items.

**Isolated pair lemma.** Suppose a pair $\{x,y\}$ is required positive and all other constraints concern only the outside items and are upward closed there, before imposing the exact total. Fixing $x$ defective and leaving $y$ free gives a reduction of cost one provided the reduced family is nonempty and at least one good item remains.

Proof. Take an optimal tree with no redundant tests. Every longest path must touch the pair. Otherwise its terminal assignment must contain both members by interchangeability. Its sibling is a leaf at the same depth, also containing both. Choose an outside defective in the sibling absent at the first leaf. Add it to the first assignment while deleting $x$. This preserves every earlier positive requirement and every earlier negative test, since the added item was present in the sibling. The parent would have at least three candidates, impossible. A zero-depth tree is also impossible here if the unique candidate has both members and an outside good can be exchanged for one of them. At the first touch, swap pair labels locally throughout that subtree if necessary so the test contains $x$. With $x$ fixed defective, skip that test. Every formerly longest path has lost a test, as required. This adapts Hu–Hwang–Wang, Lemma 3.

## 2. Adversary and accounting

Start at $(N,D)$ with no triples. Write $r=D-d$, $g=N-D-(n-d)$, $e$ for the number of triples, $g_1$ for good items from singleton queries, $g_2=g-g_1$, and $t$ for accumulated cost. Count bonus moves by $z$, initially zero. Item degree counts triple occurrences. Apply the first applicable rule.

1. If the query touches an item of degree two, fix it defective and delete its two triples. Count one test and increment $z$.
2. If the query has at least three items, answer positive and require any three queried items to form a positive triple. Count one test.
3. If a two-item query lies inside one triple, answer positive. Replace that triple by the queried positive pair. Both items had degree one, so the pair is isolated. Contract it by the lemma. Count two tests total and increment $z$.
4. If a two-item query has $g_2=2r$, answer positive. If a member belongs to a triple, fix that member defective and delete its triple, counting one test. Otherwise contract the positive pair, counting two tests total.
5. Otherwise answer negative, count one test and remove the queried items. Increment $g_1$ or $g_2$ by the query size. At most two distinct triples shrink to pairs. While a pair shares an item with another constraint, fix that shared item defective and delete both constraints at zero extra cost. Contract any remaining isolated pairs at cost one each.

A negative query inside a single triple would force a singleton and violate the accounting below. Rule 3 is essential. Degrees remain at most two. Each step changes a bounded number of items and triples. Feasibility before stopping is justified in section 4.

The invariants are

$$
g_2\le 2r,\qquad r\le g+z+1,\qquad
t\ge 2r+g/2+g_1/2+e+z.
$$

For the first, rule 5 only adds two to the even counter if it has room. For the second, rules 1 and 3 pay with a bonus, rule 5 removes at most one defective per removed good, and rule 4 starts with $g\ge 2r$. For the last, a positive triple costs one. A degree-two hit earns one test and clears two triples. Rule 3 earns two and clears one. Rule 4 earns either one and clears one or two and clears none. In rule 5 the query pays for the good items, each shared resolution clears two constraints, and each isolated contraction earns one extra test and clears one constraint.

## 3. Build a counting distribution

Form the simple intersection graph of triples. Its maximum degree is three. Take any maximal matching with $m$ pairs and $u$ unmatched vertices. Unmatched vertices form an independent set. On the matched pairs form a conflict graph. Two pairs conflict if joined directly by an edge or adjacent to a common unmatched vertex. Take any maximal independent set of $s$ pairs in this graph. Then

$$m\le 5s+2u.$$

Each selected pair has at most four direct neighbours outside it. Each unmatched vertex adjacent to a selected pair can account for at most two other pairs. Maximality accounts for every pair.

For each unselected matched pair, fix a common item defective. These items are distinct and belong to no retained triple. For each selected pair keep its two triples together with every adjacent unmatched triple. Remaining unmatched triples stand alone. These blocks are disjoint in item support, and each contains at most six triples. All other nonfixed items are free. The distribution starts with independent bits of probability $1/4$ and conditions on the fixes and all retained triples being hit. Call this event $E$, and the conditional expected total number of defectives $\mu$.

For a single triple the probability of a hit is $37/64$. For two intersecting triples the joint probability is at least $403/1024$, by inclusion-exclusion with union size at most five. Increasing events of independent bits are positively associated (Harris inequality). Each fixed item has probability $1/4$ and accounts for two triples. Thus

$$e+\log_2 \Pr(E)\ge 0.65s+0.209u.$$

To bound the mean, within each block inspect items until finding a first defective in each unsatisfied triple. On every successful transcript all uninspected bits remain independent with their original distribution. Each discovered defective contributes excess $3/4$, and each discovered good contributes negative excess. There are at most as many discovered defectives as triples. Consequently

$$\mu-n/4\le (3/4)(m+s+u)\le 4.5s+2.25u.$$

## 4. Stop with an exact-count buffer

Use $B=N^{2/3}$. Stop first if $n-d\le 2$, otherwise when $d-\mu\le 2B$. Initially $\mu=N/4$ and $D-N/4\ge 5N/44$, so for sufficiently large $N$ the second condition is initially false.

The following locality detail matters. Keep the old matching except for pairs destroyed by an edit, then greedily match free adjacent vertices. Each new match uses a newly freed vertex or a newly inserted adjacency, so only constantly many pairs change. The conflict graph has bounded degree and changes in only constantly many vertices and edges, since conflicts depend on distance at most two. Remove destroyed selections and one endpoint of each new conflict among surviving selections, then greedily add undominated vertices. Only vertices locally affected by these edits could have lost domination. Preserve the choice of common item on unchanged fixed pairs. Thus only constantly many bounded blocks, fixed items and free bits change, so $|\Delta\mu|=O(1)$ uniformly, independent of $N$.

Before stopping, a configuration satisfying all triples exists of size at most $\mu<d-2B$. It can be padded to size $d$ in multiple ways. For a proposed step, discard the removed items from this small witness. Every surviving constraint is still satisfied except possibly a newly designated triple, or a former triple whose pair has been contracted. Contracted constraints are deleted, and one added defective suffices for a new triple. Thus the new state has a witness smaller than its required count for large $N$. There is room to pad since the step removes at most two goods. Lifting back through the reductions verifies feasibility of the chosen branch and each intermediate contraction. A nontrivial tree has a first test. Progress is finite since each step removes an item or increases the bounded triple count at fixed population.

At the dense stop at least one good remains. Every assignment of one or two goods satisfies all triples. With one good, singleton queries are needed in the worst case. With two goods the same $n-1$ lower bound holds for $n\ge 4$ by the classical dense bound. For $n=3$ it follows from three possible assignments. The initial case $n=2,d=1$ also has depth one. The buffer prevents reaching $d=0$. Now $t\ge 2r+g_2/2+g_1\ge r+g$ suffices.

At the other stop, the bounded edit estimate gives $B\le d-\mu\le 2B$ for large $N$. Under the conditional law the count $K$ is a sum of independent bounded block counts and free bits, so its variance is $O(N)$. Chebyshev gives conditional mass at least $1/2$ in $|K-\mu|\le B/2$. Some integer $j$ there has conditional probability at least $1/(2(N+1))$. In particular $0\le d-j\le 3B$.

Write $a=\log_2(4/3)$. Each size-$j$ assignment has original probability $2^{-2j-a(n-j)}$. Thus the log count of successful assignments of size $j$ is at least

$$2j+a(n-j)+\log_2\Pr(E)-\log_2(2(N+1)).$$

Pad each to $d$ by adding arbitrary good positions as defectives. This preserves $E$ by monotonicity. Any image has at most $\binom d{d-j}\le N^{3B}$ preimages. The log loss is $O(N^{2/3}\log N)=o(N)$. The binary leaf bound therefore gives

$$L\ge 2d+a(n-d)+\log_2\Pr(E)-o(N).$$

This is the fixed-count step. Using the unconditional probability of $E$ alone without a buffer would not establish it.

## 5. Combine

Set $\delta=D-N/4$. At the counting stop,

$$
\begin{aligned}
\delta &= 3r/4-g/4+(d-\mu)+(\mu-n/4)\\
&\le g/2+3z/4+4.5s+2.25u+o(N).
\end{aligned}
$$

Combining the accounting and leaf bounds,

$$
\begin{aligned}
t+L &\ge 2D+a(N-D)+(1/2-a)g+z+0.65s+0.209u-o(N)\\
&\ge 2D+a(N-D)+0.09\delta-o(N).
\end{aligned}
$$

Indeed $0.415<a<0.416$, and the coefficient comparisons hold term by term. At $N=11D/4$ the last expression exceeds $N$ by at least $0.004375D-o(N)$, and the margin increases for smaller $N$ at fixed $D$. An optimal tree costs at most $N-1$, so the counting stop would be impossible for sufficiently large $D$. The dense stop gives $N-1$. This closes the proposed asymptotic argument subject to audit of the preceding lemmas. No explicit finite threshold is supplied.

## Sources and scope

- M. C. Hu, F. K. Hwang and J. K. Wang, [A Boundary Problem for Group Testing](https://doi.org/10.1137/0602011), 1981. See Lemmas 3 and 4 for the pair argument and descent.
- L. Riccio and C. J. Colbourn, [Sharper Bounds in Adaptive Group Testing](https://doi.org/10.11650/twjm/1500407300), 2000. Theorem 2.7 addresses fixed ratios below about 2.70951.
- M.-G. Leu, [A Note on the Hu–Hwang–Wang Conjecture for Group Testing](https://doi.org/10.1017/S1446181108000175), 2008. Theorem 3.4 gives a boundary equivalence.

Finite tests in this repository do not verify the unbounded argument. The surplus estimate at $N=3D$ is insufficient for the conjecture.
