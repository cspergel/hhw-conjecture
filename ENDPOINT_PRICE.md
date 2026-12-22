# Paying for cleanup in the combined inequality

**Unreviewed research draft.** Keep the policy and hypotheses of [SWITCH_PRICE](SWITCH_PRICE.md), in particular the upstream entropy comparison, classification of M births and counters. A putative counterexample reaching the terminal count stop before the raw cutoff requires, for sufficiently large H,

* $B>11.52H$ without initial correction,
* $B>11.13H$ with correction.

Here $H=\lfloor d/80\rfloor$ and B counts only the post-switch moves defined in [SWITCH_SUPPLY](SWITCH_SUPPLY.md). If B consists solely of free singleton and pair cycles, $B>47.87H$ in either case. This argument does not exclude those long runs or the earlier raw stop.

## 1. Combine before paying for endpoints

Let $\lambda=.013,\ \beta=.057$. Use the notation of SWITCH_PRICE. Write u for the surviving outside endpoint count and C for double-outside cleanups. From [QUEUE section 3](QUEUE.md),

$$u+2C\le 2q+J+V+\sum_{i\in W}a_i-Y.$$

A surviving endpoint needs $b_e=.268705$ from entropy by [SHIELD section 4](SHIELD.md) and $h=1+10.5(.223)=3.3415$ from stock. A cleanup costs at most $1/3+.135(.667)$ from entropy and $1+10.5(.667)=8.0035$ from stock. Two endpoints pay this in the combined inequality:

$$1/3+.135(.667)+\lambda(8.0035)<2(b_e+\lambda h).$$

The corresponding stock-only inequality is false. Thus start before either endpoint substitution and price the combined contribution of u and C by $b_e+\lambda h$ per endpoint supplied. For Y keep the earlier entropy rebate and drop the favorable stock rebate. The old entropy allowances based on $b_e$ on the supply side remain valid. Only the stock part of the supply price has changed. This is not a separate reduction in the raw number of cleanups.

For cleanups through correction exit, the extra $3\lambda$ per cleanup in the startup comparison is covered separately by the $1/3$ gain in $U-D/2$ from the cleanup's change in D. The displayed comparison still debits the full old entropy cost, including $1/3$ for its change in U. The two occurrences have different origins. The singleton correction debit $1.5\lambda$ likewise fits its separate $1/2$ credit.

## 2. Count the items released by a removal

Track the same free plus outside population as [BRIDGE](BRIDGE.md). Whenever a q move fixes a port it deletes that link and its triple. The other two members of the triple become free or outside endpoints. When q contracts two private positions, the spare and the third member provide the same two units. These are the changes **before cleanup**. Subtract two from the stock coefficient on q. Any subsequent double-outside contraction is charged separately in section 1.

Each E or O acts on one selected component. For a four-set, the E rule contracts a positive pair, leaving a spare and two other free items. The O hit fixes one member and releases the other three. Thus the earlier four-unit creation charge costs only one net. Even counting only two released items suffices. Earlier A and M creation charges are at most two and one respectively. Use a uniform allowance two in all these cases, keeping the previous 1.11 allowance for the decrease of D. These releases are separate from those on the two optional four-set cycles.

## 3. Substitution and checks

The revised stock parts in the combined comparison are

| Move | Stock coefficient |
|---|---:|
| q | $10.5(.396)+2h-2=8.841$ |
| J | $10.5(.063)+h=4.003$ |
| E or O | $10.5(1.11)+2=13.655$ |
| V | $h=3.3415$ |
| Y | $8.0035$ |
| Wing row i | $ha_i+m_i-f_i$ |

All other coefficients stay as in SWITCH_PRICE. In particular v still costs 5.271 and earns .012, and q retains .075. With these prices all nonfallback comparisons hold, including the two birth debits on the optional four-set cycles.

Let $c=\mu-1$ and $\theta=c/(1+c)$. The W price using the first entire RECOVERY column and the [COUNTER_FLOOR table](COUNTER_FLOOR.md) satisfies

$$l_i+\lambda(ha_i+m_i-f_i)-\beta(d_i+.307\theta m_i)-.139\Delta_i<.620.$$

Again the last term sums to O(1). The V, Y and O prices also lie below .620. Write $u_B=3\lambda+\beta/(1+c)$ and $D_B=u_B(X+Z+N)+1.5\lambda S$ in the notation of SWITCH_PRICE. Without correction the result is

$$D_B\ge [234.1545\lambda-.03671-\beta-3.2(.620)]H-o(H).$$

With correction use the worst startup count $G_0=H$, giving

$$D_B\ge [228\lambda+.13529-\beta-3.2(.620+3\lambda)]H-o(H).$$

Division by $u_B$ proves the stated bounds. In the special case $X+Z+N=0$ divide by $1.5\lambda$ instead.

[Exact rational tests](test_endpoint_price.py) check the comparison and rounding. They also show where pricing cleanup from stock alone, omitting q releases or retaining the former four-unit E charge fails. Run python -m unittest -v test_endpoint_price test_switch_price test_switch_supply test_split_cycles. This verifies the local arithmetic only.
