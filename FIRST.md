# Four and five first returns

Unreviewed extension of [JOINT](JOINT.md). Keep its prices, opening assumptions, live masks and exception rules. Allow a nonopening query to contact four or five state-0 registrations and no state-1 registrations, testing one originally probed member per triple as in JOINT. Padding outside the registrations is arbitrary.

**Local result.** Under the conditional reference, JOINT (1) holds with at least .0014 bits to spare for these groups. The resulting bound under the actual law still has coefficient .0880436 per qualifying opening before exceptions. Six disjoint registrations can fail the same local inequality.

## 1. Separate the event on which a miss is possible

Use JOINT §§2–3 notation, with $j=0$. Write $I_i,O_i$ for the tested and opposite masks of triple $i$. They are distinct within a triple. Identify equal tested masks as one vertex. A cross is a slot $i$ for which $O_i$ is a vertex, represented by an arrow from $I_i$ to $O_i$. Other slots point outside. Let $c$ count crosses, $k$ count triples, $u=\lambda m r$, and
$$
C=\{\text{all vertices on}\},\quad z=\Pr(C),\quad
Y=t^{k-c}\nu^c,\qquad K=(k-c+c/r)(1-t^{k-1}).
$$
Here $K$ is in units of $u$. For query miss $M$, $y=\Pr(M)$, and $G=\lambda\sum_i\Pr(Z_i=1,M^c)$,
$$
y\le Yz,\qquad G/u\ge Kz+F,\qquad
F=\sum_i\Pr(I_i=O_i=1,C^c)/r.
$$

On $C$ each cross has opposite mask one, giving member miss probability $\nu$ and joint-zero probability $m$. The other slots have sequential miss probability at most $t$ and individual joint-zero probability at least $mr$ by JOINT §3. Given a joint zero, the other $k-1$ members all miss with probability at most $t^{k-1}$. Off $C$ a hit is certain and the joint-zero probability given the exterior is exactly $m I_i O_i$.

## 2. Charge the remaining patterns

Let $P_S$ be the probability that exactly the vertices in $S$ are on, and $V$ the full vertex set. The degree $d_i$ of a vertex counts all its tested and opposite appearances. For a missing vertex $i$ write $S+i=S\cup\{i\}$. Flipping it on gives
$$P_{S+i}\ge A_i P_S,\quad
A_i=(p/q)g^{-d_i},\qquad R_i=A_i/((1+q)r).$$
All comparisons below also hold for impossible source patterns, which have zero mass.

For an outside slot from $i$ with opposite mask $O$, consider $S+i$ proper. Its contribution there to $F$ is at least
$$\max(P_{S+i},R_i P_S).$$
Indeed the conditional probability of $O=1$ at $S+i$ is at least $r$. At $S$ the slot's own likelihood ratio for $O$ is $g/(p^2/(1-q^3))=1/p$, giving probability at least $1/(1+q)$. Flip $i$ on while keeping $O$ on. This gives the second bound even if other slots share $O$.

For each proper $S$ choose $\theta_S$ in $[0,1]$. Use weights $1-\theta_S,\theta_S$ on the two terms in the maximum. For a cross $i\to j$ and proper $T$ containing both, split its contribution $P_T/r$ into halves, bounding one half below by $A_j P_{T-\{j\}}/(2r)$. Every contribution has now been used at most once.

Specifically, let $h_i$ count outside slots from $i$. Process proper subsets in increasing size. Compute
$$
L_S=\sum_{i\in S}h_i(1-\theta_{S-\{i\}})
+\frac1{2r}\sum_{i\to j,\ i\in S}
\left[{\bf1}_{j\in S}+A_j{\bf1}_{j\notin S,\ S+j\ne V}\right],
\quad
U_S=\sum_{i\notin S,\ S+i\ne V}h_i R_i.
$$
For target $v$ use $\theta_S=\min(1,(v-L_S)_+/U_S)$, taking zero for zero denominator. The coefficient of $P_S$ is at least $L_S+\theta_S U_S$. Since $P_S\prod_{i\notin S} A_i\le z$, we have
$$
F\ge v(1-z)-Dz,\qquad
D=\sum_{S\ne V}\frac{(v-L_S-\theta_SU_S)_+}{\prod_{i\notin S} A_i}.
$$
The certificate uses rounded lower bounds throughout, including when choosing the weights. The same argument works with those bounds directly.

## 3. Finite certificate

For four slots with any cross use $F\ge0$ and the one-cross bounds on $K,Y$ (more crosses increase $K$ and decrease $Y$). Otherwise partition $k$ by tested multiplicity. In each row of that partition enumerate multisets of targets among all other vertices and a single outside symbol. The outside estimate never needs the identities of outside targets. This enumerates all needed cases with possible repetitions under relabeling.

| $k$ | $c$ | $v$ | graphs | upper bound on $D$ |
|---|---|---|---|---|
|4|0|1.3|5|.150|
|4|at least 1|0|direct|0|
|5|0, repeated tested mask|2.5|6|.212|
|5|0, distinct tested masks|2.14|1|0|
|5|1|1.5|48|.071|
|5|2|1.5|258|.484|
|5|3|1.5|863|1.286|
|5|4|1.5|1588|4.851|
|5|5|1.5|1222|.319|

In every row $K-v-D>0$. Thus
$$G\ge uv+u(K-v-D)y/Y.$$
Minimizing over $y$ gives
$$uv+B(kb+u(K-v-D)/Y)-ka>.0014.$$

[The verifier](test_first.py) uses $A_i\ge .5815(2.4635)^{d_i-1}$, $R_i\ge .8742(2.4635)^{d_i-1}$, $1/r\ge2.719$, $t\le.73$, $\nu\le.5941$, $u\ge.11869$, $b\ge.4832$. It checks the table by rational arithmetic and the logarithm bounds by integer powers. Run python -m unittest test_first. The last test is a separate numerical diagnostic.

For transfer use the affine bound on $G$ before the entropy minimum. The row depends only on mask identities in the history. In JOINT §6 replace fifteen positions by twenty-five and thirty potential prior conflicts by fifty. Each registration still occurs at most twice. The bounded affine comparisons thus retain the same asymptotic error order. This also applies on refined histories in JOINT §7 when the residual query satisfies the new rule.

## 4. Why six needs another argument

Take independent triples conditioned on a hit, each with two independent fresh Bernoulli masks. Condition on both opening probes hitting per triple. Query the first member of each with no padding. With $h=p^2/(1-q^3)$ put
$$e=\Pr(I=1)=\frac{p^2+pqg}{p^2+2pqg+q^2h}.$$
Then $y=(et)^k$ and $G=kue(1-(et)^{k-1})$. For $k=6$ this gives
$$ f(y)+6by+G-6a\simeq-.0103385142.$$
This violates a universal conditional-reference payment at these prices. The independent construction does not establish that the specified near-balanced opening process often reaches this law. In particular it supplies no counterexample to Hu–Hwang–Wang.

A proof for arbitrary trees would still have to handle exceptional contacts, justify the supply and quality of openings or replace them, and control finite losses at the endpoint.

## 5. Seven can fail even with the prescribed opening rates

Consider an arbitrary adaptive prefix, without any optimality requirement. Use independent positive triples and independent exterior singleton masks of respective pre-opening probabilities
$$
e_1=1-x/\nu,\quad
e_2=1-\frac{1-x}{2(e_1\nu+(1-e_1)qg)},\qquad x=(2-p)/(4-p).
$$
These are approximately .200559 and .312164. The first miss has probability $x$. The probability of first hit and second miss is $(1-e_2)(e_1\nu+(1-e_1)qg)=(1-x)/2$. Indeed when the first mask is off and the second member is zero, a first hit requires the first member to be one.

Let $H=(1-x)/2$ be double-hit probability. On a double hit, the probabilities of first member zero and of both members zero are respectively
$$
s=e_1(e_2\nu+(1-e_2)qg)/H,\qquad J=e_1e_2 m/H.
$$
Batch double hits in groups of $k$ and query the first members together. The local surplus is
$$f(s^k)+kb s^k +k\lambda J(1-s^{k-1})-ka.$$
It is about $+.123455$ at six and $-.014836$ at seven. Thus balancing fixes the particular six-block example in §4 but cannot guarantee the inequality at all sizes.

### Realizing the probabilities in the OR model

For each desired mask probability $e_i$ use a separate Bernoulli-$p$ mask $B$ and $L$ independent auxiliary bits. Condition on $B\lor U$, where $U$ is an increasing event of probability approaching $p(1-e_i)/(qe_i)$. This target lies in $(0,1)$. Use a threshold on the binary integer formed by the auxiliary bits. Consecutive tail probabilities differ by at most $q^L$. The conditional mask probability is $p/(p+q\Pr(U))$. Every such event can be imposed by positive OR answers. For each maximal false vector of $U$, impose the clause containing $B$ and all positions zero in that vector. The resulting constraints involve no triple members. This construction concerns a feasible history and gives no lower bound on its reach probability.

For $T$ blocks take $L=\lceil\log_2 T\rceil$ and let $m_0=O(T\log T)$ count all these items including triples. Append $R=T^4$ unconstrained Bernoulli-$p$ positions. Impose total count $\lfloor pR\rfloor$. For every block assignment of weight $j\le m_0$ the count reweights it by
$$\Pr(\mathrm{Bin}(R,p)=\lfloor pR\rfloor-j).$$
Relative to $j=0$ the ratio is uniformly $1+o(1)$, by multiplying at most $m_0$ adjacent ratios each $1+O((m_0+1)/R)$. This multiplicative estimate survives conditioning on any feasible block-only history. The divergence cost of the count is $O(\log R)=o(T)$ by the central binomial mass estimate. The exact-count law is uniform on the feasible layer.

Open all blocks, then group the double hits in order. Under the conditional product reference the expected number of complete groups of seven is $HT/7+o(T)$, and the uniform likelihood ratio preserves that estimate on the layer. Revealing earlier groups does not alter the product law of the remaining groups given the opening outcomes. Thus the negative local surplus can recur linearly often in this constructed prefix.

**Scope.** The reservoir puts this example far from the original $n=3d$ boundary. Neither the conditioning history nor the chosen prefix has been shown optimal. Other tests could pay for the loss. The obstruction is to deducing the per-query inequality from balance, live masks and small divergence alone.
