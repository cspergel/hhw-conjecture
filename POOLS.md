# Large pooled queries and effective returns

Unreviewed amendment to [RETOUCH](RETOUCH.md). All statements concern the specified shared-item openings. None asserts that an optimal tree has these openings or sufficiently many useful returns.

## 1. The attack and its scope

Run the opening probes of RETOUCH §1 and then pool $u_1$ from every double-hit triple. Under the original first-contact rule the query uses up the first return of every such triple, although at most seven can be assigned. Thus $\mathbb E W\ge bT-7-o(T)$ even if the tree subsequently tests each of those positions individually. The penalty alone reduces the stated coefficient to at most $.0878795-.128b+o(1)$, about $.0543$. This makes the original estimate insufficient. It does not contradict its inequality. The example does not establish a tree of depth $N-2$.

The cap is a feature of the proof. The target for $k$ returns is $ka+s\sum_j\mathbb E Z_j$, where $s<0$. Bounding the entropy deficit by one does not imply $ka\le1$. For eight independent copies immediately after double hits, one queried first member per copy, $t=.4538349\ldots$ gives target $8(a+st)<.57$ and deficit $f(t^8)>.98$ under the limiting reference. This example is not a uniform eight-contact lemma.

Likewise the free-item requirement is per **retained pair**. In the original lossless singleton-return example $\mathbb E R\sim\nu T$, so $12\mathbb E R\sim7.129T$. Converting that to a fraction of $N$ requires $T/N$. The construction in RETOUCH §1 has $N$ of order $T^2$.

## 2. A refinement of a fixed tree

Keep the real opening blocks, real cut, actual law $P$ and reference $Q$ from RETOUCH. The tester never receives the extra answers below. The analysis follows an expanded transcript, denoted $Y^+$. At an ordinary query, one may privately evaluate the OR of a subset of the query.

- On a hit the original answer is positive. End this query and allocate its unit cost to that subanswer.
- On a miss allocate zero cost, delete those queried positions as zeros, and continue with the residual query. Repeat or evaluate the residual for unit cost, including an empty residual with known answer.

At every original node the sum of allocated costs on each path is exactly one. The expanded history determines the real history. The original continuation solves every refined cell. The cells still consist of positive clauses after deleting zeros, before imposing the count. A positive real clause implied by a private hit is redundant on the full reference support. The unexamined portion then creates no new clause.

Apply [RESERVOIR §1](RESERVOIR.md) to this refinement with prefix term $\mathbb E\ell-H(Y^+)$. This follows directly by conditioning its proof on the refined cells and adding the original prefix length. Equivalently the entropy paid includes $H(Y^+\mid Y)$, even if the list of private queries is adaptive. By the chain rule a private node with actual conditional miss probability $y$ contributes
$$g(y)=1-y-H_2(y),$$
and a normal unit-cost node contributes $f(y)=1-H_2(y)$. These are expected payments, not guaranteed pathwise credits. Divergence for all observations is still bounded by $D$ by data processing.

Leave both reserved opening probes intact. Their choices depend only on the real history. Their expected deficit cannot decrease under refinement by convexity of $f$. The original opening frequencies are unchanged. Keep the initial first-touch requirement in the **real** tree.

## 3. Removing the large-pool loss on eligible returns

A pending double-hit triple has not appeared in any subsequent **evaluated** pool. An occurrence in an unexamined portion after a private hit does not count. An eligible return includes $u_1$ or $u_2$ of a pending triple. A kept pair likewise remains isolated until actually examined.

At each nonreserved query use the following deterministic rules on its residual pool.

1. While at least four eligible pending triples occur, select four. Privately evaluate the OR of **all queried members of those four triples**, and no other items. Assign and retire the four regardless of the subanswer. Claim no new pairs for this step. A hit ends the original test. A miss continues it.
2. If the test is still running and at least three previously kept pairs occur, privately evaluate all queried members of three such pairs. Retire the three on either outcome. Repeat on a miss while possible.
3. Evaluate the residual for unit cost. Apply RETOUCH §§2–4 to the at most three remaining eligible triples. Count all other actually touched pending triples as unassigned, and discard actually touched previously kept pairs. Create new pairs on eligible misses exactly as in RETOUCH. Reserved probes do not earn any of these extra payments and any contacts in them are handled as losses.

Triple and pair components are disjoint. Each of the first two steps can be repeated only finitely often. In particular, each original query can leave at most two previously kept pairs as unpaid losses through step 3. There is no first-return cap on the number of eligible triples in an original pool. The triples skipped on a private hit remain pending, so the cut must still leave room for subsequent returns.

Let $W^+$ count unassigned double hits including those still pending at the cut. Let $R^+$ count retained pairs and $B^+$ count discarded pairs **other than** those retired by step 2. Let $F^+$ count other free items in the refined cell before imposing the exact count. Then the amended bound is
$$
L\ge H(P)+.0878795\,T-.128\,\mathbb E W^+
-\gamma\,\mathbb E B^+
-\frac{\gamma-v}{12}\mathbb E(12R^+-F^+)_+-o(T).
$$
Here $\gamma=G(1,12)$ as in RETOUCH. The estimate does not preserve a reservoir by assumption. It measures availability again after refinement.

### Four-triple payment

Use RETOUCH's $a,s,\nu$ and $Z_j$, choosing one queried member among $u_1,u_2$ per selected triple. Let $r$ denote the conditional reference miss probability of the private OR. Under the expanded past, including earlier analytical records if present, conditioning on the exterior leaves each selected triple either hit-conditioned or with both first members fixed one. Different triples factor given the exterior. Consequently, even when additional members of those triples are included,
$$
r\le \nu^3\,\mathbb E_Q Z_j
$$
for each chosen member, conditionally on that past. Indeed the other three chosen members must all be zero, each with conditional probability at most $\nu$.

Transfer this **linear** comparison by recording the chosen bits jointly with the private answer, just as in RETOUCH §3. The number of groups is at most the number of openings. Pinsker and the augmented chain rule give total expected absolute error $O(\sqrt{TD})=o(T)$. Average out the earlier analytical bit records before applying the nonlinear entropy function. The current expanded history, including earlier private ORs, remains in the conditioning throughout. Thus in aggregate it suffices to check
$$g(y)-4sy/\nu^3\ge4a.$$
The minimum over $[0,1]$ is
$$1-\log_2(1+2^{1+4s/\nu^3})>.529>4a,$$
using $\nu<.595$, $s<-.125$, $a<.128$. No pair saving is used, even on a miss. The negative slope is essential.

### Three-pair payment

Under the reference, three isolated positive pairs miss with probability at most $(q/(2-p))^3<.448^3$. This also covers a query containing both members of any of the three. On that interval $g$ is decreasing and $g(.448^3)>.473>3\gamma$. The number of groups is $O(T)$ in expectation. The public expanded chain rule and uniform continuity transfer this comparison with $o(T)$ total error. Thus these retired pairs have already earned their entire nominal pair credit. They are excluded from the cut payment.

### Combining the payments

For normal residuals use the original RETOUCH calculation at sizes one through three, including the pair term only for a single-member contact on every assigned triple. A private and an ordinary payment never use the same evaluated answer. In the auxiliary analysis recording both earlier probed bits at assigned returns, previously recorded bits lie outside any still pending triple. Therefore the two conditional reference marginals remain interchangeable. The summed choice of $Z_j$ over both kinds of assigned returns is at most $(\nu-x)T+o(T)$ in expectation, by the separate entry and return chain rules in RETOUCH §4. The first-miss count and double-hit count are unchanged. Using the reservoir bound on retained pairs alone and subtracting the stated losses proves the amendment.

## 4. A separate bound for rare, arbitrary large queries

A cruder refinement also handles queries containing only third members or many free items. Choose any nonreserved queries by their real past, with expected number $J$. For these queries inspect one live bit at a time until the first one or exhaustion. Previously known zero positions need no observation. Let $K$ be the total number of live bits inspected. A one ends its query, hence at most $J$ ones are seen in expectation. Under the reference each live bit has conditional one-probability at least $p$, by increasing constraints. For a bit $X$ with actual conditional law $P_i$ and reference $Q_i$, the entropy variational inequality gives
$$
D_2(P_i\Vert Q_i)+\mathbb E_{P_i}X\ge-\log_2\mathbb E_{Q_i}2^{-X}\ge-\log_2(1-p/2)=c.
$$
Summing by the enlarged chain rule gives $\mathbb E K\le(D+J)/c$. This is a separate option, charging no other credit to those queries. Their entropy cost is at most $\mathbb E K$ bits. Each inspected bit can touch at most one disjoint pending component, and a positive original query is redundant once a positive witness is fixed. Thus $J=o(T)$ such queries cause only $o(T)$ direct inspection costs and component losses. This says nothing about how the actual tree chooses its later queries in response. Free items and remaining returns are still assessed in the refined cells.

## 5. The proposed spoiler revisited

In the delayed example, insert the one giant query after the openings and still run the individual $u_1$ returns on all double hits before cutting. Use §4 for the giant query alone. It consumes $O(1+D)$ items in expectation, and the untouched double hits still have their ordinary returns. The $12B$ additional free positions in the example can be left outside these queries. Thus this insertion no longer causes a linear loss. If one cuts immediately after the giant pool, most triples are still pending and the new estimate need not be useful.

What remains open includes early cuts, repeated third-member-only tests, loss of free items, frequent small pair contacts, and whether suitable blocks occur in optimal trees. The amendment does not close the conjecture. See [test_pools.py](test_pools.py) for finite checks.
