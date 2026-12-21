# Charging pairs and triples at different times

Unreviewed research note. The common cut in [CUT](CUT.md) can be avoided if the statistics are measured along a sequence of minimax reductions. A reduction can replace the remaining tree. Consequently this is not a statement about the frequency of blocks in an arbitrary fixed original tree.

## 1. Process and bound

Use the initial family, $P,Q,D,p,q$ of CUT, and $v=p/(2-p)$. At each state take the first query of a minimum-height tree. On a true answer condition the two laws. Remove known zeros. All simplifications of positive clauses must be valid before imposing the exact count. In particular the reference conditional law is a product conditioned on positive clauses.

Consider three-probe blocks as in CUT §2. Use consecutive actual queries down the indicated branches, choosing optimal subtrees consistently within each block. Select blocks by public entry history, using distinct untouched original triples. Do not use a block if any of its scheduled queries touches an already activated triple. As before the expected number $T$ tends to infinity, $D=o(T)$, and the conditional miss probabilities are uniformly $x+o(1),1/2+o(1),1/2+o(1)$ under the evolving $P$, with $x=(2-p)/(4-p)$. No new activations or reductions intervene inside a block.

Use these rules outside blocks.

- Contract a first-miss pair immediately. For a double hit, keep the triple pending. For a hit-miss-hit, keep the two surviving positions pending. If both relevant exterior masks are publicly certified positive before the pending positions are used again, activate the isolated triple or contract the isolated pair, respectively. Require the certification to hold on the reference support, and check actual isolation in the clauses. A known positive subpool of each mask suffices. If the positions are used first, abandon the claim. At termination take any available certifications first.
- Count as $U$ the number of true second- and third-row events of CUT's table that fail to activate or contract, including undisclosed events at termination. This count is for analysis only. Never select actions by latent mask values. A pending exterior OR involving a pair being projected need not survive projection. Abandon the claim if certification becomes unavailable. Do not count any original triple twice.
- An activated triple persists until its first contact. At that contact use §2 below. All pair contractions here use original positions, never an earlier spare. They fix one defective and keep one new spare indicating a double. Push both laws forward. The reference spare is independent with parameter $v$. Use the minimum-height tree of the projected family thereafter.
- Stop at a singleton family, also stopping if a restriction produces a singleton. At such a terminal state leave any immediately due pairs and activated triples for the terminal estimate. If a block can terminate early, count it only when the prescribed continuation exists on the specified branches, checked at entry.

Other true queries, including queries during a wait for disclosure, may be arbitrary optimal first queries disjoint from activated triples. Each action is specified by the public history. Private splits in §2 also enter this history. The process is finite since ordinary queries and contractions decrease optimal height and each private split spends seven activated marks.

**Conditional bound.** With $L$ the original minimum height,

$$L\ \ge\ H(P)+0.054918\,T-v\,\mathbb E U-o(T).$$

If block masks never use projected spares the coefficient can be replaced by $0.057358$. No simultaneous disclosure time is needed. The remaining loss is for failure of local certification, not for returning to a certified component before some later common cut.

## 2. Paying for a first contact

Track height minus entropy. A true query with actual miss probability $y$ pays $1-H_2(y)$ in this difference, by averaging over children. A pair contraction pays the true conditional probability of a double by the isolated pair lemma and the orientation entropy bound in CUT. These inequalities telescope for the projected laws. The entry tests of counted blocks alone supply $(1-H_2(x))T-o(T)$.

When a query touches $k$ activated triples, proceed as follows.

**One to seven.** Use the actual query and retire those marks. On a miss contract the pairs left by the $s$ single-position contacts. If all contacts are single, the reference miss probability $y_0$ is at most $.595^k$. Otherwise it is at most $.266(.595)^{k-1}$. A full triple in the query would be redundant. Under the reference each newly created pair has double probability $v$ conditional on a miss. The reference comparison is

$$1-H_2(y_0)+svy_0\ge .0518 k.$$

For $s=k$ minimize on the stated interval at the smaller of the cap and $1/(1+2^{kv})$. Otherwise drop the pair term and evaluate at the cap.

**More than seven.** Privately split on the queried members of just seven activated triples. Retire those seven, leaving all other marks intact. On a private hit the original answer is known, so the restricted height is at most the old height minus one. On a private miss use the old tree with no saving. The reference miss probability is at most $.595^7$, giving $1-y_0-H_2(y_0)>.0518\cdot7$. No private test is charged. This is the subquery argument from [WEIGHTS](WEIGHTS.md).

**Transfer.** The sum of expected conditional answer divergences is at most $D$ by data processing and the chain rule. Every history can be generated from the initial assignment, with projection computed deterministically. There are at most $T$ contact groups in expectation. Thus the summed absolute probability errors are $O(\sqrt{TD})$ by Pinsker and Cauchy–Schwarz. Uniform continuity of binary entropy, splitting at any fixed error tolerance and then letting it decrease, gives total loss $o(T)$.

For the double terms, in a separate analytical transcript record each contracted pair's double bit on contraction. Never use these observations to choose actions. Previously recorded bits are values of exterior spares or deleted constants. At each new contraction the isolated pair remains independent of those observations under the reference. Indeed projections never consume earlier spares, and conditioning on their values only restricts the exterior. Hence the conditional reference probability of each recorded double is $v$. The same chain-rule estimate over at most $T$ contractions in expectation replaces the sum of true double indicators by $v$ times the expected number of contractions up to $o(T)$. This step includes the first- and third-row contractions as well as those due to activated contacts.

At a terminal singleton, any still-due isolated pair is double by interchangeability. Each such pair and each remaining activated triple costs at least one bit of conditional divergence, since their reference probabilities of the specified atoms are below one half and the components factor. The expected terminal divergence is at most $D$ by data processing applied to the public history together with the residual assignment. Thus simply dropping those credits loses $o(T)$. All uses of the divergence budget here are separate upper estimates on errors, each sublinear.

Consequently each activated triple contributes at least $.0518$ in aggregate up to $o(T)$, while each directly contracted pair contributes $v$. These payments can occur in different subtrees and at different heights.

## 3. Frequencies with evolving masks

Use $n,h,m,b,e_0$ from CUT §3. Put $\rho=v$ in general, or $\rho=p$ when the block masks exclude spares. Set

$$j_\rho=\frac{\rho[ne_0+h(1-e_0)-b]}{h+(n-h)\rho},\qquad
z_\rho=\frac{(q-1/2)b-(qn-m)(e_0-j_\rho)}{m+q h(1-\rho)/\rho}.$$

The linear comparisons in CUT §3 use the parameter floor only for $j\ge\rho a$ and $r\le(1-\rho)z/\rho$. A surviving original bit still has base parameter $p$. The untouched triple therefore uses the original $n,h,m$ even when masks use spares.

For completeness, the sparse transfer needs three adjustments to [REUSE](REUSE.md).

1. Drop masks with at least eight live positions since $(1-v)^8<.46$, counting $C$ after removing $A$ on the second miss. Drop empty first masks. The same divergence argument costs $O(D)$ blocks.
2. On a successful inspection reveal **all individual bits** of the effective pools and triple, not just their ORs. Record at most 24 positions. If a projection consumes a recorded position, record its spare as well. This adds at most one descendant per position, since spares are never projected. Before each inspection, observations on previously consumed originals constrain at most their own spare. To see this, condition on a public history. Each contracted pair was isolated on its contraction branch, its orientations have no effect on the subsequent public process, and it is disjoint from the other contracted pairs. Given the spare, the old observed bits therefore only reweight that spare. Earlier observations on unprojected coordinates simply fix those bits. Conditional on all recorded spares, unrecorded live representatives retain the lower parameter floor under increasing constraints. The current untouched triple still factors if none of its coordinates was recorded.
3. Skip an inspection on a triple conflict or a conflict with the chosen representative outside $A$ in the noncontained case. All public splits are OR answers or projections. Each recorded live position used as a representative is permanently deleted with conditional probability at least .46 at the first probe of such a block. The conflict count is therefore at most $48(1+1/.46)$ times the expected number of inspections. This accounting uses public histories and coins only. The augmented divergence is still bounded by $D$, so thinning and restoration give the same $o(T)$ error as before.

Thus the first row gives $vx$ per block in aggregate. The second and third together give at least the smaller of $.0518e_0$ and $.0518j_\rho+vnz_\rho$ before certification failures, by the two pool classes of CUT. Each failure costs at most $v$. Adding the entry deficit proves the displayed bounds. See [test_rolling.py](test_rolling.py) for scalar checks.

## 4. Corollary for triples already isolated at entry

Suppose instead an initial family has $I$ isolated positive triples and no blocks are to be counted. Let $P_*$ be any law on its exact layer and $Q_*$ any reference factoring into the specified hit-conditioned triples and an arbitrary independent exterior, with full support on feasible atoms. Activate all $I$ triples immediately. Use §2 without §3. Nothing in the first-contact proof needs a parameter floor on the exterior. In particular, recorded spare bits from retired triples cannot change the reference marginal of an untouched mark. Other queries are simply processed by conditioning.

For a collection of such starting states with externally given probabilities let $\mathbb E I=O(T)$ and $\mathbb E D(P_*\Vert Q_*)=o(T)$ as $T$ tends to infinity. Then their minimum heights satisfy

$\mathbb E L_*\ge\mathbb E H(P_*)+.0518\,\mathbb E I-o(T).$

Indeed take the state index with the same law on both sides, so joint divergence is the average conditional divergence. The expected number of contact groups, retired pairs and terminal marks is bounded in each case by $\mathbb E I$. The transfer and singleton estimates of §2 apply to the whole collection at once. This avoids assuming small divergence separately in each state. Unlike §1, this corollary uses no hypothesis on the availability of three-probe blocks in the continuation.

## Scope

The reductions may change which blocks occur and whether later masks are balanced. No lower bound on $T$ for all optimal strategies has been established. In particular the method does not transfer frequencies from a fixed tree through a contraction. Neither does it force certification before retouch. The block inequalities cannot be added to a separate common-cut bonus for the same components. Section 4 can replace the triple coefficient at a cut when applied to the residual family.
