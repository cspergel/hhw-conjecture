# Count discarded and remaining free items in one inequality

**Unreviewed conditional research draft.** Use the policy, move
classification and inherited entropy and stock hypotheses of
[COUNTER_SPLIT](COUNTER_SPLIT.md). At the terminal count stop before
raw absorption, a putative counterexample requires for sufficiently
large $H=\lfloor d/80\rfloor$

* $B>19.25H$ without initial correction,
* $B>19.91H$ with initial correction.

B counts the post-switch moves of [SWITCH_SUPPLY](SWITCH_SUPPLY.md).
If B consists solely of free singleton and pair cycle steps, it must
exceed $65H$. No upper bound on the run length or transfer of these
conclusions to the raw stop is claimed.

## 1. Keep a positive change in D

Use D in the sense of [BRIDGE](BRIDGE.md), the control variable.
Without correction telescope from initialization. With correction start
at correction exit, where D is bounded, and pay for earlier free moves
separately as in COUNTER_SPLIT. In either interval let m be the number
of free **items** discarded by pure free misses before the permanent
switch. Include small startup misses only in the no-correction case.
Exclude occupied moves, optional words and every post-switch cycle.

Each of these m items reduces free stock by one and increases D by
one third. Write L for the existing upper allowance on downward changes
of D in this interval, omitting these misses. Include the bounded or
sublinear counter excursions and partial words in the error. In
particular telescope through the permanent switch without resetting D.
The common counter covers the post-switch triple hits, misses and
pendant conversions. Its lower excursion costs only $O(\sqrt H+1)$.
Thus at the count stop

$$D\ge m/3-L-o(H).$$

Write F for terminal free items, u for surviving outside endpoints,
v for linked vertices and $m_g$ for the network mean. The BRIDGE
identity and its network estimate give

$$2F/15=Z_*-D+(m_g-\mu v-u/3)
\le L+.502v+.223u-m/3+o(H).$$

Here $Z_*\le20$ is essential. With $X_D=L+.502v+.223u$ this yields

$$F+m\le7.5X_D-1.5m+o(H).$$

The old stock bound used $7.5X_D$ for F and another $3X_D$ for m.
Even dropping the new favorable term, 7.5 replaces 10.5 throughout
that stock calculation. This is a stock improvement only. Keep all
old entropy allowances. In particular do not give a contracted free
pair hit this miss credit. It decreases D by two thirds.

## 2. Recheck the prices

Put $s=7.5$, $\lambda=.0153$, $\beta=.04565$ and $h=1+.223s=2.6725$.
The joint endpoint comparison of [ENDPOINT_PRICE](ENDPOINT_PRICE.md)
still holds since

$$1/3+.135(.667)+\lambda(1+.667s)<2(.268705+\lambda h).$$

Keep the earlier releases and the mark for every terminal M, even if
it receives no payment for repeated examinations. The following rows
give stock, entropy margin and lineage credit in that order. For each
row, stock times $\lambda$ is less than margin plus $\beta$ times credit.

| Move | Stock | Margin | Credit |
|---|---:|---:|---:|
| q | $.396s+2h-2$ | .075 | 1 |
| J | $.063s+h$ | .040 | 1 |
| v | $.502s$ | .012 | 1 |
| M | 1 | -.00403 | 1 |
| Four-set survivor | 4 | .088 | 0 |
| A survivor | $2+.045s$ | .17 | 0 |
| E | $2+1.11s$ | .18 | 0 |
| p | $2+.2s$ | .10 | 0 |
| P | $28/8+.003s$ | .0829 | $-5/8$ |
| T | $41/6+.059s$ | .214 | $-5/3$ |

For P use $1/12-.135(.003)>.0829$ from
[SPLIT_CYCLES](SPLIT_CYCLES.md). The old rounded .082 is insufficient.

For wing row i charge
$l_i+\lambda(ha_i+m_i-f_i)-\beta(d_i+.307m_i)-t\Delta_i$.
For V, Y and O use respective entropy losses .270, .156 and .430
and stock $h,1+.667s,1+.705s$. Retain the correction surcharge
$3\lambda$ on all but the three wing link rows when correction occurs.

| Branch | Drift multiplier t | Fallback cap k |
|---|---:|---:|
| Without correction | .1258 | .60529 |
| With correction | .0826 | .60889 |

## 3. Substitute

Let X count post-switch free triple hits, Z counter misses, N pendant
conversions and S free singleton and pair cycle steps. Use the full
cancellation inequality and the lower-counter potential in COUNTER_SPLIT.
For $c=\mu-1$ the post-switch payment satisfies

$$3\lambda(X+N+Z)+1.5\lambda S+\beta Z/c
\le (3\lambda+\beta/(1+c))B+O(1).$$

Without correction retain startup cost $3+.271s$ per H and the earlier
entropy deduction. The required payment is at least

$$[234.9675\lambda-.03671-\beta-3.2(.60529)]H-o(H).$$

With correction the pre-exit calculation is unchanged. The coefficient
of startup births $.135-12\lambda-\beta$ remains negative. Substituting
at most H births gives the lower bound

$$[228\lambda+.13529-\beta-3.2(.60889)]H-o(H).$$

Divide by the common price, or by $1.5\lambda$ if only S occurs.
[Exact tests](test_free_balance.py) check the local comparisons and
rounding. They do not verify the upstream entropy transfer or the
exhaustiveness of the move list.

Run python -m unittest test_free_balance test_counter_split test_wing_supply test_switch_mix test_endpoint_price test_switch_price test_switch_supply test_split_cycles.
