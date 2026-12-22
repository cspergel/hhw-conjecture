# Separating padded and unpadded four-set queries closes one conditional branch

**Unreviewed research draft.** This changes the rolling policy. Under the pre-absorption hypotheses of [OVERLAP section 3](OVERLAP.md), [WINDOWS sections 3-4](WINDOWS.md), the move accounting below and the earlier entropy transfer, a putative counterexample cannot reach the terminal count stop before raw absorption with neither correction nor permanent switching. The comparison has slack greater than $.0307H$ before sublinear errors, where $H=\lfloor d/80\rfloor$.

This concerns I=1 only. The raw fallback stop at $3.2H$, histories with correction or a permanent switch, and independent verification of the earlier entropy hypotheses remain open. This gives no unconditional asymptotic ratio. Counts for this policy must not be identified with those of the old one.

## 1. Change only the optional w rule

Keep the priorities and local restrictions of [BRIDGE section 6](BRIDGE.md) as modified through WINDOWS. After startup, while there has been no correction and no permanent switch, replace the single w cycle by two counters starting at zero, each advanced only on its own class. M denotes miss and H denotes hit in the words below.

| Class | Eligible query | Repeated word |
|---|---|---|
| P | One four-set member plus exactly one free item | MMHMMHMH |
| T | One four-set member alone, or one from each of two four-sets without padding | MMMMMH |

There are no other queried positions. Write P,T also for the numbers of these steps. If correction is needed use the previous policy throughout. At a permanent switch discard the two counters and start the original w cycle at zero. Other counters keep their own prescribed rules.

On a miss, let n be the number of four-sets touched and f the number of free items queried. The miss converts n sets into isolated triples, removes f free goods, and gives

$$\Delta U=1-(n+f)/3,\qquad \Delta D=n\delta+f/3,\qquad \delta=4/3-1.270715.$$

On a hit fix one queried four-set member defective, freeing its three partners and ignoring other padding. The increments are $-1/3,-2/3$ respectively. Each partial word has nonnegative cumulative U. On P the full word gives $2/3$ in U and $5(\delta+1/3)-2$ in D. On T the smallest U gain is $4/3$ and the D change is between $5\delta-2/3$ and $10\delta-2/3$. Both full words decrease D. Uniformly over prefixes the downward allowance in X is $.003P+.059T+O(1)$. This holds for arbitrary interleaving and even when the tester chooses the one-set or two-set query based on all previous answers.

The changed moves are made only while D is negative, with the same switch check as before. An individual upward increment is below .396, so no larger overshoot is needed. Resetting w after switching avoids carrying a partial word into the old bound on excursions. The pre-switch U contribution is nonnegative and the D bound after crossing starts at the crossing value. The local minimum-count feasibility argument and the bounded change of the stopping statistic are unchanged because the actual restrictions have not changed. Startup and correction use no new move. These observations concern compatibility with the former procedure, not a proof for the switched branch.

## 2. Retain a single resource constraint

Use q,J,v,b,A,M,E,p and fallback counts V,Y,W,O as in [NET_STOCK](NET_STOCK.md). Here M again means terminal M blocks. Put $R=V+Y+W+O$. Before the switch each startup triple or converted four-set supplies one lineage. No duplication is allowed. Every q or J consumes a vertex, including the contraction on two private positions of a vertex. A surviving linked vertex v or surviving M consumes another distinct lineage. Thus

$$q+J+v+M\le H+5P/8+5T/3+O(1).$$

Dropping other consumed lineages is safe. This avoids needing any lower bound on cancellations or any claim that all M births used a particular counter.

## 3. Stock and entropy before eliminating variables

Write $N=(q,J,v,M,b,A,E,p,P,T)$ and $F=(V,Y,W,O)$. Suppress $o(H)$ errors. The two required inequalities on this branch are

$$234.1545H\le s\cdot N+r\cdot F,\qquad
t\cdot N\le .03671H+l\cdot F,$$

where the entries below are upper allowances for stock and lower margins for entropy.

| Variable | s | t |
|---|---:|---:|
| q | 12.1615 | .045 |
| J | 4.66325 | .040 |
| v | 5.271 | .012 |
| M | 2 | -.00403 |
| b | 4 | .088 |
| A | 2.4725 | .17 |
| E | 17.655 | .18 |
| p | 4.1 | .10 |
| P | 3.532 | .082 |
| T | 7.453 | .214 |

$$r=(4.00175,8.0035,12.0035,15.655),\qquad
l=(.270,.156,.558,.430).$$

Here are the substitutions needed to reproduce the inequalities.

* Start with [CYCLE_PRICE section 1](CYCLE_PRICE.md) before replacing M. Keep the coarse two units per M, including two per removed M charged to fallback. Use the endpoint inequality $u+2c\le2q+J+V+2W$ and the stock price 4.00175 per end. As in NET_STOCK, W has bounded cumulative D change, never decreases free plus outside stock on its own, and removes at most two M blocks. This gives $8.0035+4$ for W. V has zero D change. Y costs at most $1+10.5(.667)$. O gets $4+10.5(1.11)$ because four-set, A and M removals are alternatives. No discount for first link removals is needed.
* In X use $.2p$ from [SOURCES section 2](SOURCES.md). Only one hit per five moves can decrease D, by at most one. Thus p costs at most $2+10.5(.2)$. The startup stock constant is $3+10.5(.271)=5.8455$, leaving 234.1545 out of 240.
* A four-set miss costs $4n+f$ including its earlier creation. A hit costs $4-3=1$ net. Hence P costs at most $28/8+10.5(.003)$ per move and T at most $41/6+10.5(.059)$. Extra M or A creations from those triples still appear in the ordinary stock terms. The two incomplete words cost only O(1).
* Use the pre-absorption [SOURCES section 4](SOURCES.md) margins as retained through SHIELD and WINDOWS. Replace only the old w contribution. The free-population loss costs at most .135 per unit of X. Thus P and T respectively earn at least $1/12-.135(.003)$ and $2/9-.135(.059)$. New isolated triples can only add lineages to the earlier lower bound on stock. The old M and cancellation allowances remain in force. Give every terminal M the full unpaid allowance, even allowing repeated examinations. This uses only the existing distinct-block hypothesis $B\le M$. Use the first whole RECOVERY column for W and the startup loss $.037-.00029=.03671$.

**Rounding correction to prior drafts.** CYCLE_PRICE and descendants used 5.845 before adding the M constant. That would round in the wrong direction if derived from .271 alone. The actual initial triple decrement is $\mu-1=.270715$, and $3+10.5(.270715)<5.845$, repairing that step under BRIDGE. The new comparison uses 5.8455 directly.

## 4. Contradiction

Take $\lambda=.00985,\ \beta=.075$. For the first four entries of N one has $\lambda s_i\le t_i+\beta$. For b,A,E,p one has $\lambda s_i\le t_i$. For P,T one has respectively

$$\lambda s_P+5\beta/8<t_P,\qquad \lambda s_T+5\beta/3<t_T.$$

Multiplying stock by $\lambda$ and using the lineage constraint therefore gives

$$234.1545\lambda H \le (.03671+\beta)H+(l+\lambda r)\cdot F+o(H).$$

The largest combined fallback price is $.558+12.0035\lambda$ on W. Even charging that price on $3.2H+O(1)$ moves leaves a gap of $.03076643H$ to the displayed precision. This contradicts the inequality for sufficiently large H.

[Exact tests](test_split_cycles.py) check every full word including all 32 T miss patterns, every partial U sum, both price comparisons and the startup correction. The old three-miss cycle on two sets fails the new price comparison. Applying the five-miss rule indiscriminately to padded queries would increase D over a full word. Run python -m unittest -v test_split_cycles. These are local checks and do not validate the earlier entropy transfer.
