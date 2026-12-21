# Reusing exterior items in two consecutive tests

Unreviewed research note. This strengthens the fresh-coordinate estimate in [AUDIT.md](AUDIT.md) for the opening of [Wu and Peng's three-probe example](https://github.com/zxcipo753/hu-hwang-wang-group-testing-bound-157-57/blob/8a584249f9492c7b6376982314318b81758edd27/main.tex). It gives a frequency bound under a specified reference law. It supplies no new minimax ratio.

## Statement

Set $p=(3-\sqrt5)/4$, $q=1-p$. Let $Q$ be independent Bernoulli($p$) bits conditioned on positive OR clauses. Designate disjoint isolated positive triples, each independent of its exterior under $Q$. Let $P\ll Q$ be any law and $D$ its relative entropy in bits from $Q$. Run a finite deterministic adaptive OR tree. Consider nonoverlapping blocks starting at the first touch of a designated triple, with the following two tests

1. Test $u_1\lor E$.
2. On a hit, immediately test $u_2\lor A$.

Here $u_1,u_2$ are distinct members of the triple. $E,A$ are ORs outside that triple, possibly overlapping or reused. Both pools are determined at block entry because the second test is specified on the hit branch. Count only blocks selected by the real entry history where the conditional first miss probability $x$ and the conditional second miss probability $y$ given a first hit lie in $[.46,.54]$ under $P$. The third probe and subsequent tree are unrestricted. No triple is counted twice.

Write $T$ for the expected number counted under $P$, and $J$ for the expected number with $E=A=1$. Both masks are evaluated on the assignment, even if the second test is skipped. A simultaneous hit always reaches the second test. Define

$$
n=\frac{q+q^2}{1+q+q^2},\quad h=q(1-n),\quad
c=\frac{p}{h+(n-h)p},\qquad
f(x,y)=c\big[n+(h-n)x/n-(1-x)y\big].
$$

**Claim.** If $T$ grows and $D=o(T)$, then

$$J\ \ge\ \mathbb E_P\sum_{\rm counted} f(x,y)-o(T).$$

On the entire square $[.46,.54]^2$ we have $f>0.04874$ by checking the four corners of this bilinear expression. In particular at $x=(2-p)/(4-p)+o(1)$ and $y=1/2+o(1)$ uniformly, $J/T\ge 0.0600180722\ldots-o(1)$. This is an expected count divided by an expected count. It is not a bound at every history. The extremizing mask table has zero simultaneous hits.

## Proof

**1. A linear inequality under the reference law.** Write $U$ for the first miss indicator, $V$ for a first hit followed by a second miss, and $W$ for both masks hitting. Suppose the triple retains its independent hit-conditioned law, and at least one coordinate of $E$ remains live in an exterior product law conditioned on increasing constraints after deleting zeros. Write $e,a,j$ for probabilities of $E,A,EA$ respectively. Then $j\ge pa$ by conditioning on $A=1$ and all bits except one live representative of $E$. Also

$$\mathbb E U=n(1-e),\qquad
\mathbb E V=n(e-j)+h(1-e-a+j).$$

Indeed $n$ is the chance $u_2=0$ and $h$ the chance $u_1=1,u_2=0$. Thus

$$F=W-c[n+(h-n)U/n-V]$$

has nonnegative reference expectation, since $j-c[ha+(n-h)j]\ge0$. Its range has length at most $1+c$ because $U,V$ are mutually exclusive and $0<h<n$. Under the actual law the expected sum of $F$ is $J-\mathbb E_P\sum f(x,y)$.

**2. Remove exceptional sizes using the real transcript.** Delete from each mask all items certified zero by earlier real misses. Drop a block if $E$ is empty or either surviving mask has at least four items. Under $Q$ an empty $E$ gives first miss probability $n>.54$. Four live items miss with probability at most $q^4<.46$ by successive conditioning. This holds also at the second test because the first hit only adds an increasing constraint. Every remaining real transcript under $Q$ is obtained by fixing zeros and imposing positive clauses.

With $g=\min(n-.54,.46-q^4)$, the expected number dropped is at most $D/K$, where $K=.46(2/\ln2)g^2$. Indeed the divergence of the corresponding answer is at least $2g^2/\ln2$ by Pinsker's inequality. A second test is reached with conditional probability at least .46. Charge just one answer per dropped block and sum by the chain rule on the real transcript.

**3. Sparse inspection.** Give each retained block an independent coin of success probability $\epsilon$. On success, inspect the two mask values just before the tests, unless either of the following conflicts occurs.

- Some member of the current triple belongs to an earlier inspected mask after deletion of then-known zeros.
- A fixed representative of the current live $E$ (say the least index) belongs to an earlier inspected mask.

Record inspected positions, including all live members of both pools. The real tree ignores these auxiliary observations. The conflict decision uses only the real history and past coins, never the auxiliary values. With no conflict the triple is untouched in the enlarged transcript. The representative has never been fixed zero. Earlier inspected ORs merely fix zeros or impose positive clauses. Thus step 1 applies under $Q$ given the enlarged past, even when $A$ has no remaining live item.

Let $S$ count inspections. Each inspection records at most six positions. Along any path they can conflict with at most six later distinct first-touch triples per inspection. For representative conflicts, count every retained block with a previously recorded live representative, before tossing its own coin. With conditional probability at least .46 under $P$ its first test misses, permanently deleting that representative. Each deletion can be charged once to a recorded position. This calculation conditions only on the real past and coins, since auxiliary answers never affect selection. Consequently the expected number of conflicts is at most

$$C\,\mathbb E S,\qquad C=6(1+1/.46),\qquad \mathbb E S\le\epsilon T.$$

The expected number of successful coins lost to conflicts is at most $C\epsilon^2 T$. This is where actual negative answers control arbitrary reuse.

**4. Transfer back.** In the enlarged transcript group each inspected pair of mask outcomes with the real answers of that block. Total expected conditional divergence over these groups is at most $D$ by the chain rule and data processing, since the coins have the same independent law under both measures. Pinsker and Cauchy–Schwarz give

$$\mathbb E_P\sum_{\rm inspected}F\ge -(1+c)\sqrt{(\ln2)D\epsilon T/2}.$$

Without conflict skipping, independent thinning multiplies the expected retained sum by $\epsilon$. Since $|F|\le1+c$, restore skipped successes, divide by $\epsilon$ and restore dropped blocks. This gives the finite bound

$$J\ge\mathbb E_P\sum_{\rm counted} f(x,y)
-(1+c)\left[\sqrt{(\ln2)DT/(2\epsilon)}+C\epsilon T+D/K\right].$$

For $0<D<T$ take $\epsilon=(D/T)^{1/3}$. For $D=0$ let $\epsilon$ decrease to zero. This proves the claim.

## Interpretation and limits

At the [CHAINS counting stop](CHAINS.md) the uniform exact-layer law has $D=O(N^{2/3}\log N)$ relative to the clause-conditioned product by the padding bound whenever its buffer hypotheses hold at this $p$. Thus a linear expected number of these blocks meets the divergence hypothesis. Conditioning directly on an exact count does not preserve increasing events. The proof uses that property only under $Q$.

On a double mask hit the two answers convey no information about the triple given the exterior. Under $Q$ the triple is still positive and unresolved. Under $P$ its count may be constrained. The estimate does not convert unresolved triples to additive tests. In particular it cannot be inserted without proof into a recursion that replaces spares or changes the exterior law. At the golden point the local reward gap is about 0.01718 per triple. Even multiplying the guaranteed frequency by 0.07058 gives only about 0.00424, and that multiplication itself would need a separate accounting argument. Arbitrary continuation patterns can also avoid the two-test hypothesis.

[Tests](test_reuse.py) check the local algebra, the numerical coefficient and the importance of the live-representative condition. The sparse inspection argument is a hand proof.
