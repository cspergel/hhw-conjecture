# Three attacks starting at the exact-count problem

Unreviewed research notes. Part I is a necessary form for a first counterexample. Part II is an upper bound explaining a trap on the positive path. Part III returns to the conditional entropy argument. The three parts do not constitute a proof of Hu–Hwang–Wang.

## I. A first counterexample has a restricted opening

Use $M(d,n)$ for the minimax number of adaptive OR tests with exactly $d$ defectives among $n$ items. Use [Leu, A note on the Hu–Hwang–Wang conjecture for group testing](https://doi.org/10.1017/S1446181108000175), especially Lemmas 2.2–2.8 and Theorem 3.4. The reduction to the $3d+2$ problem is from that paper.

Suppose $d+1$ is the first failing defective count. The endpoint suffices by Leu's Lemma 2.3 and $d\ge2$ by the one-defective bound and Theorem 3.4. Write $N=3d+2$. Then
$$M(d,3d)=M(d,3d+1)=M(d,N)=3d-1.$$
Indeed Leu's equivalence rules out $3d$ for the last term and the first term supplies the lower bound. For every $1\le r<d$ we also have $M(r,3r+2)=3r$ and $M(r,3r+1)=3r-1$ by minimality, Theorem 3.4 and Lemma 2.4.

A first pool of size at most two fails on a miss. Shrink any larger first pool to a triple $C$. On a hit the old positive subtree works by restriction. On a miss the remaining $3d-1$ items cost at most $3d-2$ tests. This normalization preserves the budget.

Restrict the hit to a positive pair within $C$. The isolated-pair identity gives $1+M(d-1,3d+1)\le3d-2$. Consequently we also require
$$
M(d-1,3d-1)=M(d-1,3d)=M(d-1,3d+1)=3d-3 .
$$
This second plateau alone is not a contradiction. For example $M(1,5)=M(1,6)=M(1,7)=3$.

### A certificate bound on any feasible prefix

After $t$ real tests suppose $g$ distinct goods have been deleted by misses. Choose $r$ pairwise disjoint certificates on the remaining items, each a singleton fixed defective or a pair required positive. Let $j$ count the pairs. Require every positive pool to contain at least one entire certificate. Suppose $1\le r<d$ and $N-g-r>d-r$. Then
$$
t+j+M(d-r,N-g-r)\le 3d-1.
$$
Indeed restrict to this family. All earlier answers hold automatically. Delete the fixed singletons. The remaining pairs are isolated and contract successively by [DRAFT §1](DRAFT.md), preserving a free member per pair. The residual good count is positive and the defective count suffices. Hence
$$
t+j\le
\begin{cases}
3r-1 & g\le2r,\\
3r & g=2r+1,\\
g+r-2 & g\ge2r+2 .
\end{cases}
$$
This bound acts on a real prefix of the reduced problem before any rolling replacements.

### Just three second-query shapes

On the hit of $C$, a second pool meeting $C$ in two or more items fails on a hit. Use the common positive pair with $t=2,r=j=1,g=0$. If it meets $C$ in at most one item and has size at most two, a miss leaves a positive pair restriction in $C$ with $g\le2$, again impossible.

If the intersection has size one, shrink to that item and two outside items. The new miss leaves the other two members of $C$ as a positive pair, costing exactly $1+M(d-1,3d-2)=3d-3$ by the pair identity and the earlier $3r+1$ formula. If disjoint and larger than four, shrink to four and solve the miss by individual testing. Every smaller positive subfamily uses the old positive subtree. Thus the normalized possibilities (size, intersection) are
$$ (3,1),\qquad (3,0),\qquad (4,0). $$
After two overlapping hits, the next query avoids their common item and has size at least three. Otherwise certify both hits by that singleton, then take either a hit through it or a miss on at most two other items. Both violate the prefix bound. The same restriction excludes one item common to the first three hits.

More generally at depth $t$ with $g$ deleted goods a next pool can be capped at $t+3-g$ when this number is positive. After a miss individual testing costs at most $3d-2-t$ in the nonterminal case. This supplies a finite menu at each fixed depth, without bounding the depth needed for a contradiction.

## II. Why following disjoint hits to the end fails

At the original boundary $n=3D$, suppose $m$ disjoint triple queries all hit, and put $s=D-m$. The remaining problem can actually be solved in
$$
5\lfloor m/3\rfloor+2(m\bmod3)
+10s+8s\left\lceil\log_2\max(1,\lceil 2m/(4s)\rceil)\right\rceil
$$
tests for $s>0$. For $s=0$ keep only the first two terms. This is **additional** depth on that branch.

Three triples each containing exactly one defective can be solved in five tests. Label them $A,B,C$ with subscripts $0,1,2$. Ask $A_0\lor B_0$. On a miss solve the two binary choices and the ternary choice separately. On a hit ask $A_1\lor C_0$.

- On a second miss, $C$ is binary. Test $B_0$, then $A_0$ if positive or $B_1$ otherwise, and resolve $C$.
- On a second hit test $A_0$. If positive then $C_0$ is forced and only $B$ remains. Otherwise $B_0$ is forced. Ask $C_0$, then $A_1$ if positive or $C_1$ otherwise.

Five is optimal by counting 27 assignments. This explicitly rules out charging two more tests per isolated one-defective triple without accounting for cross-triple queries.

Use that strategy on batches of three as a guessing rule even with extra defectives, producing one guess per triple. At most $s$ batches contain any triple with an extra defective. Among all $2m$ unguessed positions at most $4s$ are defective, since at most $3s$ triples are in affected batches and there are at most $s$ extras. Split into at most $4s$ pools of the width in the formula, test them and recursively test both halves of each positive nonsingleton pool. Each level adds at most $8s$ tests. An unguessed defective flags its batch and every affected batch is flagged. Recheck up to $3s$ guesses and the $3s$ outside items individually. This proves the bound. For $s=o(D)$ total depth including the prefix is at most $(8/3+o(1))D$ on this branch. Other branches may still be hard.

See [test_spare.py](test_spare.py) for the constructive strategy.

## III. Removing the prescribed opening rates

Use the process, divergence, live-mask and exception hypotheses of [LOCAL](LOCAL.md) except for the two near-balance assumptions. Retain the same structured probes on fresh isolated triples with distinct live original singleton masks selected at entry. The number of openings has expectation $T$. Let $x$ denote each actual conditional first miss probability and $y$ the conditional second miss probability after a hit. Use the real entry history, without private disclosures.

Set $f=1-H_2$, $B(t)=1-\log_2(1+2^{-t})$, $v=p/(2-p)$, $h=q(1-\nu)$, $c=p/[h+p(\nu-h)]$, $\lambda=1.215$ and
$$
a'=.22146-.00495/6-.00038/2,\quad
A=a'+B(\lambda mc-a'),\quad
s=v+\lambda m/\nu-A.
$$
The resulting height lower bound is
$$
H(P)+\mathbb E\sum_{\rm openings} F_*(x)-E-o(T),
\quad
F_*(x)=\begin{cases}
f(x)-\lambda m & x<.1,\\
f(x)+A-\lambda m+sx & x\ge.1.
\end{cases}
$$
Here $E$ counts the same ordinary exception prices as LOCAL. This is a variable coefficient. Uniformly it can be smaller than the desired threshold.

**Derivation.** Deduct the two local transfer shortfalls per registration at entry, retaining the original state prices thereafter. Each registration can incur each stage cost at most once. This replaces the registration constant by $a'$ in the initial total without using the number of double hits per opening. The remaining LOCAL comparisons and terminal bound use no prescribed opening rates.

On entries $x\ge.1$, use the aggregate joint-zero bound of [DISTINCT §§2–3](DISTINCT.md). Its conflict argument only needs the first miss lower bound on these entries. The first-miss isolated-pair charges have aggregate mean $vx$ up to the divergence error. Including both opening entropy deficits gives, in the aggregate,
$$
f(x)+vx+(1-x)[f(y)+a'(1-y)]
-\lambda m[1-x/\nu-c(1-x)y].
$$
Minimizing over $y$ gives the displayed expression. On entries $x<.1$, discard all positive credits except the first deficit. The negative joint-zero term is bounded in magnitude in aggregate by $\lambda m$ per such entry plus $o(T)$ by privately recording the two fresh bits on these entries alone. Under the original reference these bits are both zero with probability $m$ regardless of earlier records on other triples. The chain rule and Pinsker give the stated error. These opening estimates use the original process, separately from the omission copies.

The minimum on the high entries is $.0792098\ldots$ at $x=.4213448\ldots$. By convexity the contribution clears $\omega=-\log_2(2(1-q^3))$ for $x\le .36795$ or $x\ge .47536$, regardless of the second rate. In particular an untouched free first mask has reference $x=\nu q$ and gives $.0894986\ldots$. A mask from another untouched isolated positive triple has $x=\nu^2$ and gives $.0933140\ldots$. For these designated fresh cases the sum of absolute first-rate deviations from the reference is $o(T)$ by the ordinary chain rule on the real first answers. The strict margins and continuity away from .1 suffice. The second example consumes another triple, so its contribution cannot automatically be counted twice.

[Scalar checks](test_root.py) verify the optimization and the interval cutoffs. This still does not force an arbitrary optimal strategy to use the specified probes or keep exceptions small.

## IV. Paying both triples in a limited contact model

Here is a separate rolling bound for the two-triple example, independent of the LOCAL state prices. Start with isolated positive triples under the above reference and $D=o(T)$. Select an expected $T$ real opening queries each consisting of one center from each of two fresh such triples, with no padding. On a real miss contract both isolated remaining pairs. On a hit register the linked pair of triples. At the first contact with a registered component, allow exactly one center, with no other member of that component. Allow multiple such contacts together, with arbitrary exterior padding. Retire any components touched in another way as exceptions at price $b_0$ each. On a real miss at an allowed contact, the other center is forced positive and the two noncenter members of the queried triple form an isolated positive pair. Contract it immediately. Use optimal real queries with the rolling replacements as in TERMINAL.

Put $j=\nu/(1+\nu)$ and $b_0=f(j)+vj$. Then with $N$ the exception count the bound is
$$
L\ge H(P)+[f(\nu^2)+2v\nu^2+(1-\nu^2)b_0]T-b_0\mathbb E N-o(T).
$$
The bracket is $.19392448\ldots>2\omega$. Each registration has constant value $b_0$. The first miss probability under the reference is $\nu^2$. Given the opening hit, either center misses with probability $j$, and untouched registrations remain independent. For a single contact with padding the miss rate is at most $j$, and $f(y)+vy$ decreases through $j$. This includes the contraction credit only on a real miss.

For multiple contacts privately inspect groups of two as long as more than two remain. On a hit close only the inspected registrations. On a miss close them without contracting and continue with the residual. The contribution per private group is at least $f(j^2)-j^2>2b_0$, allowing for zero cost on a private miss. On the last two ordinary contacts $f(j^2)>2b_0$ suffices without contraction credit. If a final single contact misses, the whole real query missed and its isolated pair really is available. Earlier private misses in that query concerned disjoint components. Count contacts on these refined paths.

All comparisons use the original reference with the deterministic refined observations. On a settled hit the unexamined positions enter no new clause. Each private or final evaluation consumes at least one registration, so there are $O(T)$ such evaluations in expectation. Chain-rule divergence and Pinsker transfer their probabilities with summed absolute error $o(T)$, and uniform continuity transfers the entropy deficits. To transfer the double-pair terms one may additionally record the doubles at contraction. They concern disjoint, already retired components and do not affect fresh or pending ones. The constant-value terminal loss is $o(T)$ since a pending linked component has a fixed nondegenerate independent reference law at termination. The original minimax contractions occur only on real misses. There is no bound here on how often noncenter contacts occur first.
