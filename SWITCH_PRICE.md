# Charging post-switch births against cancellations

**Unreviewed research draft.** This keeps the policy and all upstream hypotheses of [SWITCH_SUPPLY](SWITCH_SUPPLY.md), including the earlier entropy transfer. Use the explicit M classification of [COUNTER_FLOOR](COUNTER_FLOOR.md). On the terminal branch before the raw stop, a putative counterexample requires

* $B>6.79H$ without initial correction,
* $B>6.70H$ with correction.

Here $H=\lfloor d/80\rfloor$ and B counts only the specified post-switch steps of SWITCH_SUPPLY. If those steps consist only of free singleton and pair cycles, the necessary bound is $B>33H$ in either case. These are not lower bounds for arbitrary original trees. Long switched runs, the raw stop and independent verification of the inherited hypotheses remain open.

## 1. Use the common counter twice as an inequality

Let X count post-switch free triple hits (including padded hits), Z free triple counter misses, N pendant conversions, and S singleton and pair cycle steps. Thus $B=X+Z+N+S$. Use $G_0$ for startup births. Let I count ordinary M creations, L the M-plus-free cancellations, K the two kinds of triple cancellation. For wing step i let $m_i,d_i$ count M inputs and permanently destroyed lineages as in COUNTER_FLOOR.

The common counter of [SETTLEMENT section 2](SETTLEMENT.md) has magnitude $O(\sqrt H+1)$. Put $c=\mu-1$ and $e=\eta-\mu-1/3$. Its exact identity gives

$$K+L=(e/c)(I-L)+X+(1-e/c)N-Z/c+o(H).$$

Every classified M comes from an ordinary creation. Network vertices retain their network status even if they have just one dangling link. Every L, N or wing input leaves the M class. Thus $I-L\ge M+N+\sum_i m_i$ with M terminal. This permits recycling positions and arbitrary repeated examinations of a component before removal. It counts fresh creations, not queries on those positions. The inequality would need revision under a policy that reclassifies network vertices as M.

Consequently $K+L\ge X+N-Z/c+.307\sum_i m_i-o(H)$. Also $K+L\ge0$. Use the convex combination with weight $\theta=c/(1+c)$ on the first bound. This equalizes $1-\theta$ and $\theta/c$. Since K and L consume distinct lineages, the supply inequality becomes

$$q+J+v+M+\sum_i(d_i+.307\theta m_i)
\le G_0+5P/8+5T/3+(X+N+Z)/(1+c)+o(H).$$

P and T count the two four-set words. The lineages destroyed by K and L are disjoint from permanent wing destructions, q and J removals, and surviving v and M. In particular a link conversion is not itself a permanent destruction.

## 2. Refine the stock and entropy coefficients

Use the tables of [SPLIT_CYCLES](SPLIT_CYCLES.md) with the following changes. All are obtained before substituting any lineage bound.

* One ordinary M creation uses one free position. Each L releases one net. As in [NET_STOCK](NET_STOCK.md), charge one per terminal M and one per M subsequently removed, except L. An N uses two free positions plus this prior one. Free triple hits and misses use three each. Each complete singleton cycle consumes three free positions in three steps. A complete free pair cycle consumes three in two steps, counting the spare. Thus the extra stock for B is at most $3(X+Z+N)+1.5S+O(1)$.
* Charge E at most four units of prior creation stock. A nonnetwork E acts on one selected component. The affected component can be a four-set, A, M or ordinary triple, with respective extra creation costs 4, 2, 1 or 0. In particular both triangle rules are internal to one A or M. Other queried components are left unrestricted on a selected hit. The singleton miss cases do not also consume another component. The original triple supply is paid separately. Keep $1.11$ in the X allowance of CYCLE_PRICE per E, now giving $4+10.5(1.11)=15.655$ in stock. Keep the former p and O allowances.
* Retain .075 for q. In [SHIELD section 4](SHIELD.md) the endpoint price is .268705. The two-endpoint debit gives $2/3-.135(.396)-2(.268705)-.00030>.075$ including the lineage stock charge. Equivalently the old .045 margin gains twice the .015 reduction from SOURCES. No additional discount on q endpoints is taken.
* Use the row table of COUNTER_FLOOR for W. With $a_i$ new outside ends and $f_i$ net increase of free plus outside stock, charge $4.00175a_i+m_i-f_i$. This replaces the previous aggregate W allowance. It retains the bounded W drift in the stock bound. The common counter and W counter are separate.

## 3. Prices and numerical result

Set $\lambda=.0114,\ \beta=.064$. As in SPLIT_CYCLES the entropy margin plus the available lineage credit covers the stock price on every nonfallback row. In the four-set rows the extra lineage supply is a cost instead of a credit. This comparison would fail using the previous q margin or the previous E stock allowance.

For W use the entire first loss column of [RECOVERY](RECOVERY.md) with entries $l_i$. If $\Delta_i$ is the W counter increment, the following price is below .623 on every row:

$$l_i+\lambda(4.00175a_i+m_i-f_i)-\beta(d_i+.307\theta m_i)-.1485\Delta_i.$$

The last adjustment changes the total by only O(1). Without it the two-M link exceeds the cap. The V,Y,O combined prices are also below .623. Put $u=3\lambda+\beta/(1+c)$. The weighted post-switch cost

$$D_B=u(X+Z+N)+1.5\lambda S$$

is at most $uB$. Without correction SWITCH_SUPPLY now requires

$$D_B\ge [234.1545\lambda-.03671-\beta-3.2(.623)]H-o(H).$$

With correction the corresponding right side is

$$[240\lambda+.00029-3.2(.623+3\lambda)]H+
(.135-12\lambda-\beta)G_0-o(H).$$

The last coefficient is negative, so use $G_0\le H$. The two comparisons give the stated strict bounds. They do not exclude attaining the required counts. In particular a lower bound on B alone does not force a particular kind of repeated examination.

[Exact checks](test_switch_price.py) verify the coefficients, the counter adjustment, the strict roundings and three failed substitutions. Run python -m unittest -v test_switch_price test_switch_supply test_split_cycles. The local tests do not certify the global transfer or completeness of the rolling move list.
