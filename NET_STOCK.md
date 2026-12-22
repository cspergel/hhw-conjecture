# Net free items in the no-crossing branch

**Unreviewed research draft.** Same assumptions as [JOINT_CYCLE](JOINT_CYCLE.md), with the moves of [SETTLEMENT sections 2-3](SETTLEMENT.md) and [QUEUE](QUEUE.md). Only the terminal I=1 branch before raw absorption is considered. With H=floor(d/80), a counterexample here requires, for sufficiently large H,

$$R>1.11715H,\qquad L>.50693H.$$

No assertion about the loss at raw absorption, repeated examinations under a changed comparison law, or the unconditional ratio follows.

## Net changes

Use the free-stock bound from [CYCLE_PRICE](CYCLE_PRICE.md) before substituting for M. Keep the upper estimates for the final free population and pure free misses. In telescoping the other changes of P_* count the following releases, including if a released item is later used again.

* A w hit fixes one member defective. Its isolated four-set disappears and the other three members become free. Any other queried item is unrestricted by the selected hit. This returns three per hit, hence 1.2w up to bounded ends. The creation of that four-set was charged four earlier.
* An ordinary M creation imposes xy on an isolated triple xab and a free y. It consumes one free position. A SETTLEMENT cancellation of type L (different from the loss L) releases one net. By the creation balance in SETTLEMENT, with up to two M removals per W as in QUEUE, the net cost here is at most M+E+p+2W+O_m, where O_m counts pendant fallbacks. The post-switch duplication is absent. K leaves P_* unchanged. This argument allows a position to become free and be used repeatedly.
* Keep the old A creation charge of two, and the old allowances for E and p even when these overestimate the new costs. Among O moves a four-set, A or M removal needs respectively at most four, two or one units of prior creation cost. They are alternatives.

Thus substitute M <= H+1.2w-a-v for the single M in stock. Keep the previous entropy substitution unchanged. The constant stock term falls by H, the v coefficient rises by one, and the w coefficient falls by 1.2 from M and 1.2 from releases. The discarded a coefficient increases by one and remains negative.

## Separate the fallbacks

The endpoint contribution 8.0035c+3.3415u uses u+2c <= 2q+J+V+2W from QUEUE, dropping a favorable Y term. The D changes on W sum to a bounded counter at every prefix. V has zero D change. Y costs at most .667 in X, and O retains 1.11 including any A creation allowance. Thus in the coarse X only, replace 1.11R by .667Y+1.11O up to bounded terms. W never decreases P_* on its own, V exchanges a free item for a dangling endpoint, and Y can consume one endpoint. Cleanup is already in the endpoint charge.

| Type | Stock cost | Upper loss per type in aggregate |
|---|---:|---:|
| V | 4.00175 | .270 |
| Y | 1+10.5(.667) | .156 |
| W | 8.0035+2 | .558 |
| O | 4+10.5(1.11) | .430 |

For W use the first entire column in [RECOVERY section 3](RECOVERY.md). The Y in this table is fallback Y, unrelated to the temporary conversion count in JOINT_CYCLE.

## Comparison and countercheck

Write F=(V,Y,W,O), r for the stock column and N=(q,J,v,b,A,E,p,w). Up to o(H) the inequalities become

$$233.155H \le r\cdot F+s\cdot N,\qquad L\ge -.04074H+t\cdot N,$$

$$s=(12.1615,4.66325,4.271,4,2.4725,17.655,12.5,8.411065),$$
$$t=(.045,.040,.01603,.088,.17,.18,.10,.025164).$$

The minimum ratio is lambda=.025164/8.411065. Hence L plus lambda times the fallback stock cost is at least (233.155 lambda minus .04074)H up to sublinear errors. The largest combined price is .558+10.0035 lambda on W. For the separate L floor use the largest stock cost 15.655 on O and R <= 3.2H+O(1).

The earlier R=.8H example violates even the new stock inequality at its stated w. The new aggregate inequalities still allow W=1.12H, L=.558W and only w nonzero in N. This only tests the relaxation. For instance it omits the actual row mix forced by the W counter.

[Exact arithmetic tests](test_net_stock.py) check the comparison, both examples and the strict roundings. Run python -m unittest -v test_net_stock test_joint_cycle. The move accounting and underlying entropy hypotheses require separate review.
