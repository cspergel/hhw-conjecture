# A lower bound on cancellations before the switch

**Unreviewed research draft.** Assume the pre-substitution inequalities of [NET_STOCK](NET_STOCK.md), the earlier entropy comparison and the rolling classification below. On the no-crossing terminal branch I=1 before raw absorption, for sufficiently large H=floor(d/80), a counterexample requires

$$R>1.24279H,\qquad L>.55320H.$$

These are conditional requirements on fallback count and loss. They do not apply the terminal entropy estimate at raw absorption.

## Counting cancellations in the other direction

Write C for ordinary M creations, D for the M-plus-free cancellations called L in [SETTLEMENT section 2](SETTLEMENT.md), and K for its two K moves including the degree-one rule. With the WINGS tilt let $c=\mu-1$, $e=\eta-\mu-1/3$. Before switching, the bounded counter identity gives

$$c(K+D)=e(C-D)+O(1),\qquad .307<e/c<.308.$$

This time use the lower bound. Count M blocks only when explicitly created from an isolated triple and one free item. In particular, a network vertex with a single dangling link stays under the network rules even when its clauses resemble M. This distinction matters. In [REVISITS](REVISITS.md) a former L could produce M. [BRIDGE section 1](BRIDGE.md) replaced L by the network, with residual links retained as links. A and four-set removals cannot create a counted M. A wing link under [QUEUE](QUEUE.md) converts M to a network vertex. There is no post-switch duplication here. If some other birth of counted M is allowed, the next inequality needs correction for it.

Let $m_i$ count M inputs on wing step i and $d_i$ the number of those lineages permanently removed by that step. Every processed M input leaves the M class. Even if the same items later reenter, that needs another creation. Thus $C-D\ge M+\sum_i m_i$, where M denotes terminal stock. No bound on examinations of a still-live component is used.

Each K, D, q and J consumes one triple lineage. In particular the degree-one K fixes its port and removes its vertex. These consumed lineages are distinct from the terminal linked vertices v, surviving M, and the permanent wing removals. A wing conversion itself consumes no lineage. Using at most H startup births and 1.2w+O(1) later conversions gives

$$1.307M+q+J+v+\sum_i(.307m_i+d_i)\le H+1.2w+O(1).$$

The term .307 counts cancellations forced by the accumulated counter debt. The term $d_i$ counts the separate destruction of M on a wing move. They cannot refer to the same destruction.

## Combine the two bounds before removing M

Use $g=.00403$. In NET_STOCK undo the substitution for M in both bounds. The stock left side becomes 234.155H, with M coefficient one, w coefficient 7.211065 and v coefficient 5.271. Entropy has constant -.03671H and coefficients -g on M, .03 on w and .012 on v. The remaining nonfallback coefficients are unchanged. In particular this retains the allowance that every terminal M can be unpaid.

Choose $\lambda,\beta$ by
$$1.307\beta=\lambda+g,\qquad 7.211065\lambda+1.2\beta=.03.$$

Multiply the stock requirement by $\lambda$ and bound the resulting $(\lambda+g)M$ using the lineage inequality. The residual q,J,v coefficients in entropy minus priced stock each gain $\beta$ and are positive. The others are nonnegative by the [exact checks](test_counter_floor.py). Put $A_0=234.155\lambda-.03671-\beta$, about .71527938. Then L plus the priced fallback contributions must reach $A_0H-o(H)$. Dropping favorable lineage deductions on fallbacks, stock costs at most 15.655 per move. Since $R\le3.2H+O(1)$ this gives the stated L bound.

## Keep the wing counter

Use the first loss column of [RECOVERY section 3](RECOVERY.md) throughout. In QUEUE order the following table gives the input count, destroyed lineages, new outside ends and net increase of free items plus outside ends. Old W releases the other wing and the contracted spare. A miss with free padding releases two positions and loses the padding. The last three rows use the link reinterpretation of QUEUE.

| Step | m | d | a | f |
|---|---:|---:|---:|---:|
| Old | 1 | 1 | 0 | 2 |
| Singleton miss | 1 | 1 | 0 | 2 |
| Free-padded miss | 1 | 1 | 0 | 1 |
| Two-wing miss | 2 | 2 | 0 | 4 |
| Private link | 1 | 0 | 1 | 1 |
| Free link | 1 | 0 | 2 | 1 |
| Two-M link | 2 | 0 | 2 | 2 |

With loss entry $l_i$ the combined price is
$$p_i=l_i+\lambda(4.00175a_i+m_i-f_i)-\beta(.307m_i+d_i).$$

Here 4.00175 is the old endpoint allowance per end and m finances the corresponding earlier ordinary creation. Subtract $t\Delta_i$ from each price where $\Delta_i$ is the QUEUE counter change and $t=(p_7-p_1)/(\Delta_7-\Delta_1)$, numbering from one. The sum changes by O(1). The largest adjusted price is shared by rows one and seven, about .57554001. The V,Y,O prices from NET_STOCK including their loss entries are smaller. Dividing $A_0$ by the maximum gives the claimed R floor.

The same scalar comparison falls short of 1.243. Repeatedly use row seven when allowed by the counter and row one when forced. The bounded counter gives the balancing proportions, so this example reaches the limiting adjusted price at the level of the counter alone. This does not establish an admissible rolling history. In particular the resulting network vertices and links must go somewhere. Run python -m unittest -v test_counter_floor test_net_stock for the rational checks and counter simulation.
