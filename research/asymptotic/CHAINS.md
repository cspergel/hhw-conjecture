# Keeping cross-pairs and controlling long chains

**Unreviewed research draft.** Proposed result: $M(D,N)=N-1$ for sufficiently large $D$ and $D<N\le 2.836D$. This is an asymptotic partial result if correct. It does not settle $N=3D$. No novelty or independent verification is claimed.

The previous [2.801 draft](../../SHARP.md) answers a query on two private members of distinct triples negatively when its cap permits. Instead answer positively and keep the resulting two-item constraint. The following replaces the previous accounting, block decomposition and concentration argument. It uses the isolated pair lemma in [DRAFT.md, section 1](DRAFT.md), adapted from Hu, Hwang and Wang, [Lemma 3](https://doi.org/10.1137/0602011).

## 1. States and moves

A clause is a set required to contain a defective. We keep a list of pairs and triples with item degrees at most two, counting multiplicity. An isolated pair has both items of degree one. Immediately contract every isolated pair using the lemma, charging one extra test and removing one defective and its clause. Such contractions do not affect other clauses. A loose pair has exactly one degree-one item. Write $e$ for the total number of clauses and $l$ for the number of loose pairs, measured after cleanup.

Let $r,g$ be defectives and goods removed, $g=g_1+g_2$ according to whether the negative query had size one or two. Let $t$ denote charged depth and $z$ the number of bonus moves, all initially zero. As in the earlier draft, a charge of $c$ means the old optimal depth is at least $c$ plus the reduced optimal depth. At each state take a first query from an optimal tree with redundant queries removed. Charge one for the query and follow the first applicable rule.

1. If any queried item has degree two, fix it defective, delete its two clauses, and count a bonus.
2. For a query of size at least three, require any three queried items to be a new triple.
3. If both items of a pair query belong to one triple, replace that triple by the positive queried pair and count a bonus. The new pair is isolated and contracts.
4. If both items of a pair query have degree one in distinct clauses, add the positive query as a pair. Both degrees become two. This includes joining two loose ends.
5. For any remaining pair query with $2r+e-g_2<2$, use the cap move. If an item belongs to a clause, fix it defective and delete that clause. Otherwise add the positive pair and contract it.
6. Otherwise answer negative. Remove the goods and shorten any affected clause. At most one queried item belongs to a clause. A shortened triple becomes a pair. A shortened pair forces its other item defective, so remove that item and its two incident clauses. This costs no additional test. Indeed the original pair was loose and its queried item had degree one.

Always do the isolated-pair cleanup just described. In rule 3 deletion of the old triple can also expose a different isolated pair. The queried pair could not have been an existing clause in rules 3 or 4. Throughout, the exact defective count is imposed in addition to the positive clauses. Feasibility is checked below.

## 2. Three invariants

$$
t\ge 2r+g_2/2+g_1+e+z,\qquad
g_2\le2r+e,\qquad
r+l/2\le 3g_2/4+3g_1/2+3z+4.
$$

For the first, adding a clause earns one and a degree-two hit clears two clauses and earns a bonus. Rule 3 replaces one clause by another and earns a bonus. Fixing a degree-one item in the cap move clears one clause. A negative query pays for its goods. Its possible forced defective clears two clauses. Each isolated contraction costs one and removes one defective and one clause. For the second, $2r+e$ never decreases, and a negative pair requires two units of slack.

For the third, put $R=r+l/2$. An exposed endpoint on a surviving pair increases $R$ by at most $1/2$, including when a loose pair becomes isolated and contracts. If both ends are newly exposed, charge half to each.

- In rule 1 removal of the two clauses exposes at most four other endpoints, so $\Delta R\le3$. In rule 3 the contraction and at most one further exposed endpoint cost at most $3/2$.
- Rules 2 and 4 cannot increase $R$.
- Just before rule 5, $R\le r+e/2<g_2/2+1$. The cap move increases $R$ by at most two, so the stated bound holds afresh.
- In rule 6 a shortened triple increases $R$ by at most one, even when the resulting pair contracts. If a loose pair shortens, removing it reduces $l$ by one. The forced defective adds one to $r$, and at most two other endpoints are exposed in the other deleted clause. Thus $\Delta R\le 1-1/2+2/2=3/2$. This fits either negative query.

## 3. A concentration lemma without component-size assumptions

Take independent bits with probability $p$ of being defective and condition on all clauses being hit. In this section clauses may also be singletons. Assume no empty clause, and each bit occurs in at most two clauses.

**Claim.** Adding one clause while preserving the degree bound admits a coupling in which the new total number of ones minus the old total belongs to $\{0,1\}$.

Induct on the number of bits. Pick a bit in the added clause. Its probability of being one cannot go down, since setting it to one guarantees that extra clause, whereas setting it to zero can only impose a restriction. Couple these two Bernoulli marginals by a common uniform draw.

- If both bits are one, the residual laws coincide. If both are zero, the additional clause shortens, and induction applies. This case has zero probability if that clause was a singleton.
- In the mismatch, the new bit is one and the old bit zero. At most one old clause contained this bit. Thus the old residual problem has at most one extra clause relative to the new residual problem, namely the shortened old clause. The new clause is already satisfied. By induction the old residual total exceeds the new residual total by zero or one. The current bit contributes one in the opposite direction.

Only positive-probability branches are needed. This proves the claim. In particular, the conditional mean changes by at most one per added or deleted clause.

**Why degree two matters.** Take clauses $\{0,1\},\{0,2\}$ and add $\{0\}$. With bit zero absent the total is two. With it present the conditional mean is $1+2p$. For $0<p<1/2$ adding the singleton strictly decreases the mean, contradicting the claimed coupling if degree three were permitted.

Reveal bits one by one in any fixed order. In a conditional state, changing the next bit from zero to one removes at most two residual clauses. By the claim this changes the expected residual total by an amount in $[-2,0]$. Including the revealed bit, the two conditional expectations differ by at most one. Orthogonality of the successive conditional-expectation increments gives variance at most $n$ on $n$ bits. This also covers chains and cycles of unbounded length.

Each adversary step changes the conditional mean by a bounded constant. Delete the affected old clauses, discard removed items (now free), then insert new clauses. Only boundedly many clauses are changed and intermediate degrees are at most two.

## 4. Probability of all positive clauses

Set $p=111/500$, $q=1-p$, $a=-\log_2 q$, $b=-\log_2 p$, $\lambda=b-2$. Let $E$ be the event all clauses are hit before imposing the count. We claim

$$ e+\log_2\Pr(E)\ge -\lambda l/2. $$

Partition clauses into blocks as follows. Draw a graph on the pair clauses with adjacency for a shared item. Its maximum degree is two. Every component with at least two vertices splits along a path or cycle into consecutive groups of size two or three, since every integer at least two is a sum of twos and threes.

Any remaining pair shares no item with another pair. It must touch a triple, by cleanup. Assign a loose such pair to its only triple neighbour. Pairs having both endpoints attached to triples define a multigraph on triples with loops allowed. Orient these edges so each vertex receives at most half its degree rounded up, counting loops twice in the degree. This follows by pairing odd vertices with temporary edges, orienting Euler tours and deleting the temporary edges. Assign each pair to the receiving triple. Group every triple with all pairs assigned to it. A triple receiving three pairs must have at least two loose pairs assigned, since with zero or one loose pair the maximum is two.

Splitting a shared bit into independent copies for two clauses can only decrease the joint success probability. Conditional on other bits, when both clauses require that bit the factor falls from $p$ to $p^2$. This permits splitting across blocks and retaining only one shared bit per chosen adjacency within each block. The retained links are distinct because no bit occurs more than twice.

- Two consecutive pairs give a factor $4(p+qp^2)>1$ after multiplying by two per clause.
- Three consecutive pairs give $8(3p^2-2p^3)>1$ by conditioning on the two internal bits.
- A triple with $j$ assigned pairs gives the factor $2^{1+j}[(1-q^2)^j-q^3p^j]$. The first term requires the pairs hit. The subtracted event has the triple absent and all private partner bits present. For $j=0,1,2$ the factor is at least one. For $j=3$ it is at least $4p=2^{-\lambda}$, paid for by the two loose pairs.

Multiply these factors to obtain the claim. The comparisons are rational and checked in [test_chains.py](test_chains.py).

## 5. Stopping with exactly the required number of defectives

Use $n=N-r-g$, $d=D-r$, and let $\mu$ be the conditional expected number of ones given $E$. Put $B=N^{2/3}$. Stop if at most two goods remain or $d-\mu\le 2B$. Initially $\mu=pN$ and $D-pN$ exceeds $2B$ for large $N$ in the proposed range.

**Lemma 5.1 (uniform step bound and feasibility).** For sufficiently large $N$, each prescribed move from a nonstopped state has a feasible exact-count successor, including all intermediate reductions. The change in $d-\mu$ has magnitude at most 31. This includes the path extension in [PATHS.md](../../PATHS.md).

**Proof.** Before cleanup a move deletes at most two old clauses, removes at most two goods and one defective, and inserts at most one clause, counting shortening as replacement. Each newly isolated old pair touches a vertex of a deleted clause, since no old pair was isolated. At most six such vertices exist and each supports at most one surviving isolated pair. At most one additional contraction uses the inserted clause. Cleanup never exposes another pair because contracted pairs share no vertices with other clauses. Hence at most ten items and ten old clauses disappear, and at most one new clause survives. Deleting changed clauses first, then dropping free bits and inserting the surviving new clause, gives $|\Delta\mu|\le10+10+1$ by section 3. Since $|\Delta d|\le10$ the bound follows.

Induct from the initial empty list. At any nonstopped state a hitting set of size at most $\mu<d-2B$ exists by averaging. Padding gives at least two distinct assignments since $n-d>2$. Apply the proposed edits formally. Discard removed vertices from this hitting set and add one member of the sole new surviving clause if needed. Every unchanged clause remains hit. This costs at most one extra vertex, while $d$ fell by at most ten. Thus for $2B>11$ padding to the new count is possible. At least one good remains because at most two were removed.

Lift that assignment in reverse order. Each contraction restores one fixed defective, satisfying its pair. Restore forced defectives and queried goods with their prescribed labels. A shortened positive clause implies the former clause, a deleted clause is covered by its fixed defective or the positive subpair, and every designated positive subquery implies the full hit. Thus all intermediate reduced families and the chosen answer are feasible, with a good still present at each contraction. This proves the induction step. Every move decreases population or increases the bounded clause count at fixed population, so the process terminates.

**Dense stop.** The buffer and bounded edits ensure $n$ is large at a newly reached dense stop. A starting dense state also has large $n$. If $e=0$, the classical one- or two-good lower bound is $n-1$ for large $n$ (Hu–Hwang–Wang, Theorem 1). Otherwise the accounting gives $t\ge r+g+e/2$. With one good, every position is allowed and $n-1$ tests are required. With two goods, fix one good and require all its pair neighbours defective. At most two neighbours are removed. The remaining single good can be anywhere else, costing at least $n-4$ further tests. This suffices for $e\ge6$. For $1\le e<6$ fix a good outside all clauses instead, costing at least $n-2$ remaining tests. Rounding the charged depth up gives the result in each case.

**Counting stop.** Section 3 ensures $B\le d-\mu\le2B$ for sufficiently large $N$ at the first crossing. Chebyshev gives conditional probability at least $1/2$ to counts within $B/2$ of $\mu$. Some integer $j$ there has conditional mass at least $1/[2(N+1)]$. Its assignments each had probability $p^j q^{n-j}$ before conditioning. Add $d-j\le3B$ ones to each such assignment to obtain a feasible exact count. Every image has at most $N^{3B}$ preimages. Thus the log of the resulting family size, and hence residual depth $L$, is at least

$$ bd+a(n-d)+\log_2\Pr(E)-O(N^{2/3}\log N). $$

## 6. Combine

The cost invariants and probability bound give

$$
\begin{aligned}
t+L &\ge bD+a(N-D)+(1/2-a)g_2+(1-a)g_1+z-\lambda(r+l/2)-o(N)\\
&\ge bD+a(N-D)-o(N).
\end{aligned}
$$

Indeed $0.3621<a<0.363$ and $2.1713<b<2.172$, so $1/2-a>3\lambda/4$, $1-a>3\lambda/2$ and $1>3\lambda$. At $N=2.836D$, subtracting $N$ leaves a margin of at least

$$ (2.1713+1.836\cdot0.3621-2.836)D-o(D)=0.0001156D-o(D). $$

For smaller ratios the margin increases. Hence the counting stop would contradict the trivial upper bound for sufficiently large $D$. The dense stop supplies $N-1$. This concludes the candidate argument.

## Audit scope

Run **python -m unittest -v** and **python test_chains.py**. Local enumeration checks the accounting increments and degrees indirectly through the move construction. It checks neither global feasibility nor the asymptotic conclusion. The probability and mean checks on five vertices are independent finite tests of the general inequalities. The claims most worth challenging are the two-direction coupling, the charge when a loose pair is shortened and the simultaneous orientation bound.

Even if the draft is correct, at $N=3D$ the final coefficient is only $b+2a\approx2.896$. Reaching three requires a further argument.
