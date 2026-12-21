# Wing-first tests with and without padding

Unreviewed extension of [CENTERS](CENTERS.md) under the same first-failure assumptions. This changes the rolling strategy and the comparison law. It addresses the four-item component $M$ with clauses xab, xy. Call x the center, a and b wings, and y the pendant. Fresh means the component has not yet been processed in the residual experiment. Padding means other queried bits outside the indicated fresh components.

**Proposed tradeoff.** Use $H=\lfloor d/4\rfloor$. Either the fallback count $R$ reaches $H/2200$, or at the count stop
$$R+.0055(B-10C)_+\ge H/2200.$$
Here $B$ is the expected number of M components left unpaid by the rules below and $C$ the expected number paid on a fresh center test. An unpadded query on fresh components always pays. In particular the alternatives no longer charge every wing-first strategy. They still allow frequent fallback queries, and sparse padded contacts whose payments are not recovered. All expectations refer to the auxiliary experiment after the count stop, not to all transcripts in an original tree.

## 1. A counter for one fresh item

Keep CENTERS including its triangle rules. Use $z=.235$ for M only. Its comparison assignment law is $P_z(x)\propto z^{|x|}$ on the legal patterns, with normalizer $Z=z+5z^2+4z^3+z^4$. Use $\eta=zZ'/Z=1.6873464\ldots$ as its mean throughout. Then $H(P_z)-2\eta+2/3>-.00362$. This slightly increases the raw entropy loss but makes the two-component payments below possible.

Modify the ordinary triple plus one free creation rule. If other occupied components would pad this move, use the usual fallback on such a component instead (earlier priority rules still apply). For exactly one ordinary triple member and one free item use a counter $\tau$ starting at zero. Set $c=\mu-1$, $e=\eta-\mu-1/3$.

* On $\tau\ge0$ create M as before, adding $-e$ to $\tau$.
* Otherwise miss and contract the surviving pair, adding $c$ to $\tau$. Count these cancellations by $K$. This removes two goods and one defective for two charges, leaving $F$ unchanged.

Both moves preserve $U$ and their total contribution to $\Delta$ is $\tau\in[-e,c)$. If $D=E+R$, then $K\le .308(M+D)+1$ since $e/c<.308$ and each disappeared M costs an E or R move. Creation of M from another component is not a counter move.

In CENTERS §2 use $T+j-2r=m+S+E+K$. A cancellation leaves $r$ unchanged and increases this difference by one. The goods bound is now $2m+S+E+2K$, still at most $2r$ at first equality. All estimates there for $P,G,r,F$ continue to hold with a bounded additive error from $\tau$. In particular the correction bound becomes $P+1.65(G-H)<1.187855H+R+O(1)$. The $U-\Delta/2$ argument likewise loses at most a constant since the counter contribution is bounded. Every noncounter return still has nonpositive $\Delta$ increment, at least $-1.06$, and drops it by at least .55 when it increases $r$. Balancing can use $\Delta$ itself for the crossing test, allowing one extra unit for counter excursions. The same count stop remains feasible.

With $I$ as in CENTERS §3 the estimates now read
$$
F\le7.5X,\quad X=20+.271HI+.045(A+L)+1.11D,
$$
$$
H\le h+2L+A+1.308M+3.308D+O(1).
$$
Indeed only A and L creation costs remain outside the bounded counter, each at most .045 and at most $A+L+D$ such creations. The stock loses at most one more per cancellation. For the no-correction, no-switch check, if $.10(b+L+A)+.20E<.024H$ and $R<H/2200$, then $D<.121H$, $b+D<.241H$, $A+L+M\le H$, $X<.46H$ for large $H$. The same global free-item bound of CENTERS gives a contradiction since cancellations have net free change zero.

## 2. The residual experiment

Use the optimal-query, restriction, and reoptimization rules of PACKETS. Initially all ordinary triples and all M components are fresh. The following cases are in priority order. The numbers $i,j,c',r'$ count respectively fresh ordinary triples, fresh noncenter M contacts (no x), fresh M contacts including x, and previously marked returns including x. A return mark is explained in §4. Count each group once. Put $q=i+j+c'+r'$.

Payments are **additional to** ordinary triple entropy and the baseline M entropy. Targets are $B_0=1-\log_2(1+2^{-.179})<.086726$ per ordinary triple, .05 per fresh center and .005 per other paid M. A processed group is never paid twice.

* At $q\ge6$, use the private OR of one bit each from six candidates, preferring x within each center contact. Only these six are processed. A miss earns no test. A hit earns one. If all six are ordinary, the same estimate holds using $.585^6$.
* With $q<6$ and only ordinary candidates use PACKETS (private four if at least four). At zero candidates take the real query without claiming any gain.
* For $q<6$ with M involvement, except when $q=j\le2$, use the real query. Take ordinary packets with deferred first labels and ordinary $P_z$ patterns for fresh M. Consume every candidate. If each ordinary triple was touched once, contract the ordinary surviving pairs on a miss. No M contraction is needed here.
* For $q=j\le2$ use §3.

For the mixed estimates let $f=1-H_2$ and
$$u=.585^i\,P_z(a=0)^j\,P_z(x=0)^{c'}(2+z)^{-r'}.$$
This bounds comparison miss probability including arbitrary padding. Indeed a wing has the largest marginal miss among noncenters ($<.731$), and §4 bounds marked returns. For real mixed steps with one bit per ordinary triple the tangent at $u$ works because
$$ f'(u)+.179i<0,\qquad
 f(u)+.179iu\ge .086726i+.005(j+r')+.05c'.$$
If any ordinary triple is touched at least twice, use $f(.4105u)$ without contraction. For private six use $f(u)-u$. All bounds hold even for a simultaneous center and wing. [test_wings.py](test_wings.py) checks the finite tuples using rational log enclosures. One tight case is one ordinary triple with one fresh wing, where the additional payment beyond .086726 is about .005023.

## 3. One or two fresh noncenters with no other candidates

If two components are queried and at least one contributes multiple bits, the ordinary product law suffices even with padding. The miss bound is $P_z(a=b=0)P_z(a=0)$ and $f$ pays .010. If a single component contributes all three noncenters, its miss is at most $P_z(a=b=y=0)<.416$ and $f$ pays .005. If just one bit is queried without padding, its exact miss gives the same payment by a tangent there.

**Two components contributing one bit each.** For wing-wing use the following rule only without padding. For wing-pendant or pendant-pendant padding is allowed. Let $t$ respectively be .628, .394, .289. Start with two independent $P_z$ counts, preserving their sum $s$ only. Given $s$, let $p_s$ be the fraction of legal patterns missing both selected bits. Give local misses weight $t$ and local hits weight $1-t$ relative to the uniform conditional law, then normalize. Use the real answer.

The entropy debit relative to the baseline is the conditional divergence of the changed pattern distribution. This holds because the baseline log mass depends only on $s$, whose law is unchanged. Bound the public answer entropy above by binary cross-entropy with miss parameter $t$. With no padding, subtracting the divergence from the test payment gives exactly
$$\mathbb E_s\log_2[2(tp_s+(1-t)(1-p_s))]>.010.$$
For $t<1/2$ extra padding can only lower the cross-entropy since it decreases misses. Hence the two payments are still covered.

**One component contributing ab or ay (or by), without padding.** Let $Q_i$ be the $P_z$ weight histogram, and $p=Q_1+Q_2/5$. At total one take a miss, at two miss with probability $1/5$, otherwise hit. A miss fixes x and leaves one free bit. On an ab hit require both ab and xy positive and contract twice. On an ay hit require the triangle xya to contain at least two defectives and contract twice as in CENTERS. Given a hit and total $i$, distribute $i-2$ ones uniformly in the two projected free bits. Use canonical orientations for the removed positions, so the projected bits plus the answer recover the generated pattern. The payment after changing pattern entropy and counting both contractions is
$$
 f(p)+2(1-p)+H(Q)+Q_2H_2(1/5)+Q_3-H(P_z)>.005 .
$$
The bounded no-goods exception at a terminal step is harmless. No move here is applied on the strength of an answer that might have come only from padding.

## 4. Unpaid cases and second chances

The remaining cases have padding and involve one fresh M contributing a wing, the pendant, ab, ay or by, or two fresh M components contributing one wing each. Use ordinary $P_z$ patterns and the real answer, claiming zero additional payment. If no y was used in such a component, expose both wings for analysis but leave xy hidden and mark the component. Otherwise it is unpaid.

Until the next examination of x or y in a marked component, arbitrary observations of the wings do not change the conditional law of xy given both wings. If both wings are zero, x is forced. Otherwise xy is a positive pair and the probability x misses is $1/(2+z)$. Thus a return involving x earns .005 by §2, even if y is queried with x. A processed y without x simply expires the mark, earning nothing. On a private step only selected positions are examined. When a real step has other candidates, y-only expirations serve as ordinary padding. A mark that expires without payment or is still pending at termination is counted as unpaid. Fresh M components never processed are counted unpaid as well.

## 5. Exact counts and final balance

Round independent population totals to the indicated means as in REVISITS §5, adjusting a largest population by a bounded number. For ordinary triples use the fixed packet type of PACKETS. For M use independent hidden totals with law $Q_i$ above under the comparison, conditioning on a rounded histogram of those totals for the exact experiment. In the two-component rule the two totals need not be individually recoverable. Their sum is recoverable and conserved. All other population data can be drawn as exterior. The M and ordinary conditioning events together cost $O(\log(n+1))$ divergence by multinomial counting, where $n$ is the residual size. If a population is bounded, round within support with bounded cost.

Use the exposure and height argument of [TREES §4](TREES.md). Data processing bounds divergence on replay records even when individual latent totals cannot be reconstructed. The exposure record consists of assigned bits, never the latent counts. On a two-component step this is a joint pattern, and on a marked step it initially consists just of the wings. Complete hidden bits at expiration or termination. Earlier records determine all mode choices. An unbounded number of y-only expirations can be exposed separately as padding before the candidate comparison on a real step. Their reference and comparison kernels agree. Conditional on past exposed records, the remaining fresh variables under the comparison are independent and the marked xy laws are as in §4.

For precision, take as reference factors the original independent $P_z$ masses, the ordered ordinary packet probabilities in the assigned order, and the unchanged exterior law. Their negative log sum has expectation equal to the baseline entropies up to bounded rounding error. For M this follows from conservation of total ones, for ordinary triples from their fixed type. The entropy change from any special kernel is the expected log reference-to-comparison ratio, less the record divergence. For the pure projected mode, canonical orientations mean there is no extra conditional orientation loss. On ordinary triple contractions the PACKETS orientation bound still applies. Affine supporting tangents and the binary cross-entropy bound are taken at public histories before averaging hidden data. Every nontrivial statistic involves only a bounded number of processed slots, so the same conditional divergence sum and Pinsker bound give $o(n)+O(1)$ total loss. Unused ordinary marks at a singleton must be all ones and cost only $O(\log(n+1))$ in expectation by the terminal divergence argument.

The additional M payment is at least $.005(M-B)+.045C$ in expectation. For the ledger it suffices to use $.0044(M-B)+.045C$. With the new $X$ and stock bound, the analogue of CENTERS §3 before absorbing the no-switch term is at least
$$
.0003948(h+2L+A+1.308M+3.308D)+.10(b+L+A)+.20E
-.80R-.0044(B-10C)_+-.024HI-o(H).
$$
Indeed $.00362+1.308(.0003948)<.0044$, and $.045>.044$. The $D$ term is covered since $.20+.086(1.11)+3.308(.0003948)<1/3$. The no-switch estimate of §1 and the same final contradiction as in CENTERS prove the tradeoff.

This is a separate rolling result from the network theorem. It does not assume a universal bound on the posterior of old padding bits. The narrower unpaid cases still require an argument, and the modified fallback explicitly includes some padded triple-plus-free queries.
