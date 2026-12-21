# A common price for first and second returns

Unreviewed extension of [GROUPS](GROUPS.md). A single price for the event that both probed members are zero covers all nine nonempty mixtures of first and second returns through size three, subject to the live-mask condition below. This includes the independent three-pair example that defeated the old prices. Four independent second returns defeat the direct calculation. Section 7 repairs arbitrary pure second-return pools by a refinement of the observations.

## 1. Statement and scope

Use the hypotheses and rolling minimax process of GROUPS §1. In particular the two opening masks are different original singleton items, the openings use fresh isolated positive triples, the conditional miss rates approach $x=(2-p)/(4-p)$ and $1/2$ uniformly, and $D(P\Vert Q)=o(T)$ for the expected number $T$ of openings. The reference is Bernoulli with $p=(3-\sqrt5)/4$ conditioned on positive clauses before the exact count. Use $q=1-p$.

After two hits register the triple in state 0. An allowed nonopening query touches $k$ registrations in state 0 and $j$ in state 1, with $1\le k+j\le3$. For each state-0 triple test one of the two originally probed members, without the third. For each state-1 pair test the remaining originally probed member, without the third. Arbitrary additional items outside the registrations may be included. A hit closes all touched registrations. A miss moves the first returns to state 1 and closes the second returns.

Require the opening masks of each state-0 triple and the remaining mask of each state-1 pair to be live, meaning not fixed zero by a negative query. Any contact failing the rules retires the touched registrations as exceptions. In particular count dead opposite masks explicitly. The earlier GROUPS argument may still apply to some such contacts, but its state prices cannot be interchanged with these mid-process.

Let $N_0,N_1$ count exceptions by state. Set
$$
f(y)=1-H_2(y),\quad B(t)=1-\log_2(1+2^{-t})=\min_y[f(y)+ty],
\quad a=.22146,\quad \lambda=1.215,\quad b=B(\lambda).
$$

**Claim.** The starting minimum height satisfies
$$L\ge H(P)+.0880436\,T-a\,\mathbb E N_0-b\,\mathbb E N_1-o(T).$$

This is a local improvement in permitted group types. There is no proof here of small exception counts or frequent qualifying openings in arbitrary optimal trees.

## 2. Where the payment comes from

Write $Z_i$ for the indicator that both originally probed members of registration $i$ are zero. Use values $a-\lambda Z_i$ and $b-\lambda Z_i$ in states 0 and 1. A miss on a first return carries the same negative term into the second stage. Thus the two stages are coupled even when the later query regroups the pairs adaptively.

Let $M$ be the query miss and $y$ its probability. A single query pays the expected drop in the sum of the values if
$$
f(y)+kb y+
\lambda\sum_{i\ {\rm first}}\Pr(Z_i=1,M^c)
+\lambda\sum_{i\ {\rm second}}\Pr(Z_i=1)
\ \ge\ ka+jb. \tag{1}
$$
Call the sum of the last two terms on the left $G$. There is just one entropy deficit per real query. The proof first establishes bounds on $G$ under the conditional reference, then transfers affine inequalities in event probabilities as explained in §6.

## 3. The conditional mask law

Define
$$
\nu=(q+q^2)/(1+q+q^2),\quad m=q^2/(1+q+q^2),\quad
g=1-\nu,\quad w=q/(2-p).
$$
For a first return call the mask on the tested member $I$ and the opposite mask $O$. Integrating out the triple gives exterior likelihood factors $1,g,g,p^2/(1-q^3)$ for mask patterns $11,10,01,00$. For a second return write $D$ for its surviving mask. Its likelihood ratio for one versus zero is $2-p$, by integrating out the positive pair. Given all exterior positions the registered components factor. The remaining exterior constraints are increasing after deletion of zeros.

Flipping a live mask from zero to one preserves the constraints. Each appearance on a first return multiplies its odds by at least $1/g$, since $p^2/(1-q^3)<g^2$. Each second appearance multiplies by $2-p$. Hence the conditional probability of a first mask being one is at least $r=p/(p+qg)$, even after fixing all other exterior positions on a feasible branch. A mask used by $d$ second returns has lower bound
$$S_d=\frac{p(2-p)^d}{q+p(2-p)^d}.$$
Forced ones satisfy these bounds as well.

Let $C$ be the event that every $I$ and every $D$ is one, and $z=\Pr(C)$. Put
$$
t=q-(q-\nu)r,\qquad Y=t^k w^j,\qquad
K=k\lambda m r(1-t^{k-1}w^j)
$$
with $K=0$ for $k=0$. We use
$$ y\le Yz,\qquad G\ge (K+j\lambda w)z. \tag{2}$$

Indeed a miss requires $C$. Under $C$, each first member misses with probability $q$ if its opposite mask is zero and $\nu$ otherwise. The bound $t$ still holds sequentially after other members miss. A previous miss sharing that opposite mask multiplies its existing likelihood ratio by $\nu/q$, leaving net factor at least $\nu/(qg)>1$ per such appearance. The current triple still contributes $1/g$. A second member misses with probability $w$ under $C$. Ignoring padding gives the first inequality. For a first registration, conditional on $C$, the chance of $Z_i$ is at least $mr$. Given $Z_i$ its opposite mask is forced positive and the chance all other queried members miss is at most $t^{k-1}w^j$ by the same reasoning. This proves the first part of $G$ in (2). Each second registration contributes $\lambda w\Pr(D=1)$, which also counts events outside $C$.

## 4. Pure groups

**First returns only.** For $k=1$ use $B(b)>a$. For $k=2$ use $G\ge Ky/Y$ and $B(2b+K/Y)>2a$. Three first returns need more care.

- If any $O$ is also an $I$ in the group, it is one on $C$. Replace $K$ by $K(2+1/r)/3$ in (2) and use the same scalar minimization.
- Otherwise if the three $I$ coincide, their common probability is at least $p/(p+qg^3)$. Use $B(3b)+Kp/(p+qg^3)>3a$.
- Otherwise there are at least two distinct $I$ positions. Off $C$, the conditional probability that at least one $I$ is one is at least $2r/(1+r)$. Compare the all-zero pattern with the two disjoint single flips, both still off $C$. Given such a pattern, choose a registration with $I=1$. Its opposite mask is outside the $I$ set, so $Z_i$ has probability at least $mr$. The query necessarily hits off $C$. Thus for $d=\lambda mr\,2r/(1+r)$, $G\ge d+(K-d)y/Y$, using $K>d$.

**Second returns only.** Group equal masks, with multiplicities $d_1,\ldots,d_s$ summing to $j$. Their indicators dominate independent bits with probabilities $S_{d_i}$ by sequential sampling with common uniforms. The function $\sum_i d_i X_i-\prod_i X_i$ is increasing on binary vectors. Therefore
$$G\ge d+\lambda w y/Y,\qquad
d=\lambda w\left(\sum_i d_i S_{d_i}-\prod_i S_{d_i}\right).$$
Use $d+B(\lambda w/Y)\ge jb$ for all partitions through three. The singleton gives equality.

## 5. Mixed groups

For $(1,1)$ use (2) directly. Two other cases use the following elementary observation. If $G\ge Ky/Y+j\lambda w\max(s,y/Y)$, put $y_*=Ys$. Whenever
$$
f'(y_*)+kb+K/Y\le0\le f'(y_*)+kb+(K+j\lambda w)/Y,
$$
the minimum is at $y_*$. Equivalently a convex combination of the two affine lower bounds on $G$ cancels the slope of $f(y)+kby$ there.

**One first and two second returns.** If the second masks coincide, apply the observation with $s=S_2$. Otherwise let $z'$ be the probability both second masks are one. The two single flips off their joint zero give a lower bound $2S_1(1-z')/(1+S_1)$ on the probability exactly one is one. Consequently with $d=2\lambda w S_1/(1+S_1)$,
$$G\ge d+(K+2\lambda w-d)y/Y,$$
since $z'\ge z\ge y/Y$.

**Two first and one second return.** If the second mask occurs among the first masks (including opposite ones), apply the observation with $s=p(2-p)/(p(2-p)+qg)$. Otherwise condition on the second mask being zero. Both first triples have both masks one with individual probability at least $r^2$ by successive conditioning. The query hits, so these events contribute at least $d=2\lambda mr^2$ conditionally. Writing $z'$ for the second mask probability gives $G\ge Kz+\lambda w z'+d(1-z')\ge d+(K+\lambda w-d)y/Y$.

## 6. Transfer and scope

Use the sparse group inspections in [GROUPS §5](GROUPS.md). Each registration occurs at most twice and yields at most two original mask positions. In particular, mixed groups still have at most nine triple positions to inspect. A prior record conflicting with a later mask is controlled by its opening miss probability. A mask used while it is itself a live member of another registration retires that registration at the opening. Previously projected spares cannot be live masks here. The changed requirement that every relevant mask is live ensures the flips in §3 are legitimate whenever an inspection is conflict-free.

All bounds transferred above are **affine lower bounds for $G$ in terms of $y$**, selected by public group type and mask identities. In §5 use the fixed convex combination specified by the slope test. Transfer these bounded comparisons before taking the scalar entropy minimum at the public probability. This avoids applying Jensen in the wrong direction. A simpler conflict count works as well. Condition on the entire realized process without the inspection coins. Every current group has at most fifteen relevant positions counting its original triples and their masks. A position can have been a recorded triple position at at most two prior groups, since original triples are disjoint and each occurs at most twice. Thus at most 30 earlier coin tosses can conflict with this inspection. The current toss and each prior toss are independent conditional on that process. The expected number of skipped successful inspections is at most $60\epsilon^2 T$. This bound needs no per-history lower bound on deletion probabilities. The summed transfer error is $o(T)$ as in GROUPS. The initial value, terminal estimate and exception accounting are unchanged from GROUPS §§1–2 because the initial price $\lambda$ is unchanged. No continuation uses a free-item reservoir.

[The checks](test_joint.py) give the scalar margins. The smallest positive margin is about .00000629 for one first return. In the former three-independent-pair counterexample, the surplus is now about .013878 bits. For four independent second returns, however, $u=w S_1$ gives
$$f(u^4)+4\lambda u-4b<-.286.$$
This is a counterexample to that local payment only. The following refinement changes the analysis of larger pools.


## 7. Arbitrarily many second returns in a query

**Extension.** In §1 replace the size bound for pure second returns by any finite size. Use the same coefficient, with contacts and exceptions measured on the refined paths below. This does not extend the opening or live-mask hypotheses. In particular later contacts involving first returns must still be accounted for.

### Private groups of three

Use the fixed rolling process, including its original block choices, without revealing extra answers to the tester. On a nonopening query with more than three second returns and no other registered contacts, select three by the current refined history. Privately inspect the OR of their three queried members. Close those three. A hit settles the real query positively, so do not count the unexamined positions as contacts. A miss deletes those bits, and the analysis continues on the residual query. Repeat until a private hit or at most three second returns remain. On the latter branch use the ordinary rule including all padding. The same procedure can take a group of three second returns out of a mixed query with at least three such returns. Apply the original size and exception rules to the residual if reached. Do not split selected opening probes.

Allocate the real unit cost to the first private hit, or to the residual evaluation if reached. This gives a private contribution $f(y)-y$, because a private miss is allocated zero cost but the full binary entropy of the subanswer must still be paid. Counting $f(y)$ alone would be wrong.

For three second returns with mask multiplicities $(3)$ or $(2,1)$ the bound in §4 already suffices: replace $B(\lambda/w^2)$ by $B(\lambda/w^2-1)$. The margins are above .14 and .073 respectively. For three different remaining masks that substitution would give a **negative** margin. A sharper estimate is needed.

### Sharper bound for three different remaining masks

Put $s=S_1$. The reference marginal of the three masks is the product of three Bernoulli($s$) bits multiplied by a nonnegative increasing function and renormalized. Indeed the three disjoint return pairs supply the same odds factor $2-p$ separately. All remaining exterior constraints are increasing after fixing known zeros. Integrating out all other coordinates preserves monotonicity. This argument also applies with earlier conflict-free inspection records.

Let $K_0$ count positive masks. Relative to the binomial $(3,s)$ law its probability ratios are nondecreasing by count: couple uniform subsets of successive sizes by prefixes of a random permutation, and average the increasing weight. Thus its law is a mixture of the original binomial law and its upper-tail conditionings. Explicitly, write the nonnegative count weight as its value at zero plus the sum of its nonnegative successive differences times upper-tail indicators, then normalize.

For $d=3/2$ the statistic $K_0-d\mathbf1_{\{K_0=3\}}$ has binomial mean $3s-ds^3<1$ and is at least one at every positive count. Its mean under the mixture is therefore at least $3s-ds^3$. With $z=\Pr(K_0=3)$ and $y\le w^3 z$ this gives the affine comparison
$$G\ge \lambda w(3s-ds^3)+\lambda d y/w^2.$$
Consequently
$$f(y)-y+G-3b\ \ge\
\lambda w(3s-ds^3)+B(\lambda d/w^2-1)-3b>.01115.$$
This is a bound on a single private group's expected payment, not a new test in the protocol.

### Why the refinement can be repeated

As in [TERMINAL §6](TERMINAL.md), the expanded history determines the real one. On a private hit the full positive clause is redundant even before imposing the count. Unexamined positions are not coupled by the query. On a miss only the three examined bits are fixed zero until the residual is evaluated. The untouched registrations therefore retain the conditional form used in §§2–5. A real opening touching one of them still retires it as an exception. Any real query whose contacts cease to meet the live-mask or size rules must likewise use the exception accounting.

The entropy chain rule is applied to the refined histories with the costs just described. At a real first-miss contraction the pair was fresh and remains isolated in the refinement. The real minimax height reduction is unchanged, while the entropy drop is bounded by orientation counting in the refined law. The initial joint-zero bound and opening frequencies concern the original process and are unchanged. Expected opening deficits cannot decrease under refinement. At a terminal singleton the residual assignment is still determined, so TERMINAL §2 applies to the refined pending groups.

For the affine transfer, condition on the realized refined process without the separate sparse inspection coins. The conflict count in §6 still applies: each original registration is actually examined at most twice, no matter how many pools skip it. The private subanswers are deterministic functions of the initial assignment and do not increase the divergence budget. These observations prove the extension. A particular large query need not close every registration; later queries must follow the refined statuses, not the raw pool memberships.
