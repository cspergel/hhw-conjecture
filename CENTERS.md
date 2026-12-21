# Center-first tests and the surviving four-item components

Unreviewed extension and audit of [REVISITS](REVISITS.md), under exactly its first-failure assumptions. Keep its rules, but use $H=\lfloor d/4\rfloor$. Stop early at $R\ge H/2200$ as before. At a count stop, apply the residual experiment below. For the $M$ components (clauses xab and xy) let $C$ be the **expected number** processed center-first. The resulting necessary condition is
$$
R+\frac{(M-4C)_+}{60}\ \ge\ H/2200.
$$
In particular if at least a quarter are processed center-first in expectation, only the fallback term remains. This does not force the tester to choose centers. The statistic belongs to the auxiliary rolling minimax experiment, not an arbitrary original transcript.

## 1. A partial remedy for the entropy deficit

For the exact-count prior in REVISITS §5, retain the original law on each $M$ component, proportional to $4^{-i}$ at weight $i$. First assign the whole vector of y values by its uniform fixed type. Within each y class use a uniform permutation of the prescribed xab patterns. Conditional on y under the comparison law these are

* y zero forces x one, with independent wings of parameter .2.
* y one leaves an ordinary Bernoulli(.2) triple conditioned positive. Thus x misses with probability $36/61$ and, conditional on missing, ab is a positive pair with double probability $1/9$.

Keep xab marked even through arbitrary observations involving y alone. Unexamined xab patterns can be assigned in order of examination within their y class, as the class permutations are exchangeable. For ordinary marked triples use the deferred labels of [PACKETS](PACKETS.md). At a real query count as candidates the ordinary marked triples touched and those marked xab's touched at x but neither a nor b. A touch at a wing, including a simultaneous center touch, is ineligible.

With at least four candidates take only the private OR of one selected bit per candidate on four of them as in PACKETS §3, choosing x in the center case. Process only those four. Otherwise use the real query and process every touched marked triple or xab, ignoring y-only touches. Count a processed eligible x as center-first. At a real step expose any ineligible wing patterns first for analysis, without supplying them to the tester. A miss on a center forces y positive and leaves ab isolated, since no earlier retained restriction involved xab except the defining clauses. Contract that pair. Apply ordinary pair contractions as in PACKETS. With no goods left omit the at most three contractions, a bounded terminal loss.

**Payment.** Besides the original packet charges the experiment earns at least $.054C-o(n)-O(1)$ bits for $n$ residual items. To see this, let $k$ be the candidate count actually processed and $c$ the number of eligible centers therein. Set
$$
u=.585^{k-c}(36/61)^c,\quad w=.179(k-c)+c/9,\quad
B(v)=1-\log_2(1+2^{-v}),\quad f=1-H_2.
$$
Replace just the candidate patterns by their independent comparison laws conditional on the y vector and previously exposed data. The comparison miss probability $p$ is at most $u$ even with arbitrary padding. If a y value forces a queried x positive the miss probability is zero. Otherwise conditional on a miss the expected number of doubles on the contracted pairs is $w$ when each ordinary candidate is touched once.

For $k=1$ take the tangent at $1/(1+2^w)$, yielding $B(w)$, with $B(1/9)>.05448$. For $k=2,3$ use the tangent at $u$. Its slope plus $w$ is negative and
$$f(u)+wu\ge (k-c)B(.179)+.054c.$$
If an ordinary triple is touched twice or more on a real step use the tangent at $.4105u$ and omit all double credits. The same target is met by $f(.4105u)$. On a private step use the tangent for $f(p)-p$ at $u$, again meeting the target. At $k=0$ use nonnegativity. The finite comparisons are in [test_networks.py](test_networks.py).

For clarity, each tangent is fixed by the candidate counts and real query shape before observing any hidden data. Its affine statistic (including doubles when used) can therefore be averaged back to the actual observation history. All ranges are uniformly bounded. As in PACKETS §5, replacing the at most four slots costs at most a constant times the sum of their expected next-slot total variation errors. This applies separately to the ordinary sequence and the two conditional y classes. Their rounded type counts differ from the comparison counts by $O(1)$ per pattern. The sum of errors is $O(\sqrt n+1)$ by the without-replacement variance estimate. The y vector may be exposed for this calculation before the experiment. Revealing wing patterns on real steps also consumes slots, which can only reduce the available error budget. On private steps no unselected patterns need be exposed. At a terminal singleton ordinary unused marks are handled as in PACKETS, and unused xab marks claim no bonus. Replay of the labeled initial assignment recovers the y vector and each ordered sequence, so the type entropy is unchanged.

In isolation, $.054C$ pays the $.002417M$ deficit when $C/M\ge .045$. The larger quarter threshold above also pays for free-item imbalance and the stock estimate.

## 2. Audit and larger initialization

Before four-sets, substitution in the REVISITS move table gives **exactly**
$$T+j-2r=m+S+E.$$
Every E contributes one, every C-type creation or R contributes zero (here C-type means the creation rule in REVISITS, unrelated to the expectation above). Thus $m+S+E<r$ once started, by the same first-equality argument since $g\le2m+S+E$. At correction $G-H\le E+R$, whence $2m+S\le2H+P+R$. Each startup increment of $r$ costs at least $.270715$ in $\Delta$, and each correction increment of $G$ at least $.55$. While $\Delta>0$ in correction,
$$P+1.65(G-H)<1.187855H+R.$$
Therefore $r\le2.19H$ including a last step for sufficiently large $H$. The old $F\ge3d-90H$ estimate is unnecessary. The prospective component count $q=h+2L+A+M$ stays at most $H$ before balancing since only a free triple creation increases it. Thus
$$F\ge3d-3r-4H>H$$
by $g\le2r$, at most five items per prospective defective and $3d\ge12H$. In startup $Z\ge .4d-1-H$, and in correction $Z=\Delta+2F/15$ is large through the bounded final crossing. This justifies the larger initialization inductively, including feasibility of the earlier-row comparisons. During balancing $Z>10$ and $\Delta\le4$ imply $F>45$.

## 3. Absorbing the new term

Use $I=1$ only if there was neither positive-$\Delta$ correction nor a switch. If correction occurred its bounded overshoot suffices in the estimate for $X$ of REVISITS §4. With $D=E+R$, $J=L+A+M$, use the same
$$X=20+.271HI+.111J+1.23D,\qquad F\le7.5X.$$
In the penultimate excess bound of REVISITS §5 retain $.20E$ instead of $.10E$, possible since $.20+.086(1.23)+3(.0003948)<1/3$. Add $.054C$ to replace the penalty $.80(R+M/60)$ by $.80(R+(M-4C)_+/60)$, since $.80(4/60)<.054$.

Suppose the claimed necessary condition fails. When $I=1$ we need $.10(b+L+A)+.20E\ge .024H$. Otherwise $D<.121H$, $b+D<.241H$, and $J\le H$ because there were at most $H$ free triple creations and no new ones after startup. Hence $X<.531H$ for large $H$. All free misses **including startup** used at most $3X$ items by the $\Delta$ accounting, as there was no correction or switch. Counting every decrease from the initial free stock gives
$$3d+2\le7.5X+3X+3H+4(b+D)+2(J+D)<12H,$$
a contradiction. The remaining margin is at least $(.0003948-.80/2200)H-o(H)>0$ as before. This proves the proposed tradeoff. The unresolved possibility is a continuation with frequent fallback moves or strong preference for wings over centers.

## 4. Two fewer fallback patterns

The same theorem also holds with these E moves just before the fallback rule. In an A component with opposite wings a,c queried, require at least two of x,a,c defective. In an M component with y and a wing a queried, require at least two of x,y,a defective. Each condition certifies the old clauses and the real hit. Use the symmetric isolated triangle reduction of [THREE §4](THREE.md) to fix two defectives for two extra charges. Each move therefore costs three tests, removes two defectives, and frees respectively three or two bits. Each adds $1/3$ to $U$, increases $r$ by one in initialization and contributes one to $T+j-2r$. The changes of $\Delta$ are $\alpha-3$ and $\eta-8/3$, both between $-1.06$ and $-.55$. The larger decrement fits the existing $1.23D$ allowance since $1.06+.111<1.23$. The crossing argument uses cancellation of the full decrement. All other stock and count estimates persist.
