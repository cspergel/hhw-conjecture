# A different tilt for the bounded-degree adversary

**Unreviewed proof draft.** This revision uses sections 1–2 of [the original draft](DRAFT.md) unchanged, with the same bonus counter, cap, pair contraction and dense stop. The proposed conclusion is that for every fixed

$$
c<1+\frac{3/2-a}{1-a}\approx 2.8012173
$$

and all sufficiently large $D$, $D<N\le cD$ implies $M(D,N)=N-1$. In particular this includes $c=2.801$. This does not reach 3. The draft needs independent checking, especially the adversary reductions and stopping argument. No claim of novelty is made.

## Tilt

Choose the smaller solution of $p(1-p)=2^{-5/2}$, set $q=1-p$, and write

$$a=-\log_2 q,\qquad b=-\log_2 p,\qquad \lambda=b-2=1/2-a.$$

Here $0<\lambda<1/8$. In particular $p>2294/10000$ by substitution into $32p^2q^2=1$ on the increasing half. Thus $a>0.3759$ by the integer comparison in [test_sharp.py](test_sharp.py). Since $p<1/4$, $a<1/2$.

The identity $a+b=5/2$ exactly balances a step which uses five tests to remove two goods and two defectives.

## Block inequality

Use the matching and selection in section 3 of the original draft. Let $v$ count unmatched triples adjacent to selected pairs, so $v\le u$. Only these unmatched vertices can cause indirect conflicts. Thus

$$ m-s\le4s+2v.$$

Indeed an unselected matched pair must be in direct conflict or share an unmatched neighbour with a selected pair. The selected pair has at most four outside incidences. An unmatched neighbour can account for at most two other matched pairs.

As before, fix a common defective for every unselected pair. For the remaining disjoint blocks and free items take independent Bernoulli($p$) bits conditioned on these fixes and the required hits. Write $E$ for the conditioning event. Each selected pair with its $j$ unmatched neighbours has hit probability $P_j$ satisfying

$$2^{2+j}P_j \ge 2^{(4+2j)/8},\quad 0\le j\le4.$$

Here is a direct way to verify this finite claim without generating graphs. Replace a shared bit in two clauses by independent copies in the respective clauses. This can only lower their joint success probability, conditional on every other bit, since when both require that bit the factor changes from $p$ to $p^2$. Retain one shared bit between the central triples and one attachment per neighbour. All these bits are distinct by the degree bound. Let $i$ and $k$ be the numbers of attachments on the two sides, each at most two, with $i+k=j$. Put $H=1-q^3$, $J=1-q^2$. Conditioning on the shared central bit gives the lower bound

$$P_j\ge p H^j + q(H^i-q^2J^i)(H^k-q^2J^k).$$

For example, when the central bit is absent, on one side the neighbours all succeed with probability $H^i$. The excluded event that both central slots on that side are absent and the neighbours succeed has probability $q^2J^i$. The two sides are independent in this case.

Substitute the rational lower bound $p_0=2294/10000$ in this increasing event. The minima over the nine ordered choices of $(i,k)$ give the following values. The displayed logs are rounded. The test uses rational eighth powers, including for the full unsplit block enumeration.

| $j$ | Minimum log factor at $p_0$ | Required |
|---:|---:|---:|
| 0 | 0.512106 | 0.50 |
| 1 | 0.807040 | 0.75 |
| 2 | 1.044413 | 1.00 |
| 3 | 1.394433 | 1.25 |
| 4 | 1.664368 | 1.50 |

Each isolated unmatched triple contributes a nonnegative log factor since $2H>1$. Each fixed pair costs $\lambda$ beyond its two recorded tests. Therefore

$$
e+\log_2\Pr(E)\ge (4s+2v)/8-\lambda(m-s)\ge0.
$$

## Exact count and conclusion

Apply section 4 of the original draft with the new conditional mean, the same $N^{2/3}$ buffer, and the same local repairs. The initial mean is $pN$, safely below $D$ for the ratios considered. No estimate on excess mean per block is required. The variance and padding arguments use only bounded independent blocks, monotonicity of $E$, and a bounded change of mean per step. The original coefficient 2 for the cost of each defective becomes $b$ and the good cost becomes $a$. Thus at the counting stop

$$
\begin{aligned}
t+L &\ge bD+a(N-D)+\lambda(g-r)+z+g_1/2+e+\log_2\Pr(E)-o(N)\\
&\ge bD+a(N-D)-o(N),
\end{aligned}
$$

since $r\le g+z+1$ and $0<\lambda<1$. Subtracting $N$ leaves $(3/2-a)D-(1-a)(N-D)-o(N)$. This is positive for the stated fixed ratios, contradicting the individual-testing upper bound. The dense stop instead gives $N-1$ as before. There is no uniform estimate at the exact limiting ratio.

## Why this particular proof stalls

Consider two fresh disjoint triples followed by a query taking one member from each. When the negative-pair cap permits a negative answer, the remaining two pairs contract. The five units of cost remove two defectives and two goods, leaving no active constraints. One initial free positive pair contraction supplies enough room under the cap to repeat this pattern. At the conjectured ratio the resulting count-only estimate can fall short by a linear amount. A sharper proof needs to account for other branches of the tree or change this adversarial response. This observation concerns the proof method and gives no faster testing algorithm.
