# Separating misses at the floor from ordinary M creations

**Unreviewed conditional research draft.** Assume the same policy,
classification, startup estimates and entropy transfer as
[SWITCH_MIX](SWITCH_MIX.md) and [WING_SUPPLY](WING_SUPPLY.md).
At the terminal count stop before raw absorption a putative counterexample
requires, for sufficiently large $H=\lfloor d/80\rfloor$,

* $B>12.26H$ without correction,
* $B>13.19H$ with correction.

Thus the entire $B\le12H$ range is excluded under these hypotheses.
This gives no contradiction for longer runs or at the raw stop.

## 1. A second inequality from the same trajectory

Use [SETTLEMENT section 2](SETTLEMENT.md), with $c=\mu-1$,
$e=\eta-\mu-1/3$. Keep $X,Z,N,S$ and $B=X+N+Z+S$ as in
[SWITCH_PRICE](SWITCH_PRICE.md). After the switch use the potential

$$F(\tau)=\min(0,\tau+e).$$

An ordinary M birth starts at nonnegative counter and subtracts e.
It cannot decrease F. K and L increase the counter. A pure triple
miss occurs only below $-\sqrt H+c$ and adds one, entirely below
the kink for $H\ge4$. It increases F by one. A pendant conversion
can decrease F by at most $c-e$. A free triple hit can decrease it
by at most c, and only if it starts below $c-e$. Other steps do not
change this counter. Write $X_-$ for hits starting below that threshold.
The initial counter at switching is bounded and F is bounded above
by zero, so telescoping gives

$$Z\le cX_-+(c-e)N+O(1).$$

This uses the direction of the endpoint inequality. It does not
require a return to zero. Since $X_-\le X$,

$$(1+c)Z+eN+cS\le cB+O(1).$$

In particular, misses cannot be freely assigned to offset the cost
of M births. The relaxed example in SWITCH_MIX specifies only X+N
and therefore does not determine the left side.

## 2. Charge all forced cancellations

Use the cancellation inequality of SWITCH_PRICE with full weight one.
Writing $A=X+N$, it gives

$$q+J+v+M+\sum_i(d_i+.307m_i)
\le G_0+5P/8+5T/3+Z/c+o(H).$$

Use $\lambda=.0131$, lineage price $b=.05706$ and W drift multiplier
$.1393$. In the [ENDPOINT_PRICE](ENDPOINT_PRICE.md) table all
nonfallback comparisons still hold. The W rows satisfy

$$l_i+\lambda(3.3415a_i+m_i-f_i)-b(d_i+.307m_i)-.1393\Delta_i<k=.60643.$$

Use the improved O allowance $.430+\lambda(1+10.5(.705))$ of
WING_SUPPLY. The old O allowance would exceed k. V and Y are below k.
As before the bounded drift contributes only a bounded error.

The required payment is now

$$D=3\lambda(A+Z)+1.5\lambda S+bZ/c.$$

Without correction $D\ge(234.1545\lambda-.03671-b-3.2k)H-o(H)$.

## 3. Correction need not charge wing links twice

In [SWITCH_SUPPLY sections 2-3](SWITCH_SUPPLY.md), let $R'$ count all
fallback moves except the last three W rows of [QUEUE](QUEUE.md).
The startup small-miss count satisfies

$$m\le3G_0+R'+c_s,$$

with $c_s$ startup cleanup. To see this, revisit the upper bound on
$d-k_{\rm live}+t+A_{\rm live}+M_{\rm live}$, where the live counts
are remaining defectives, triple vertices, A blocks and M blocks.
The three link moves fix zero defectives and convert one, one or two
M blocks into exactly as many triple vertices. Their increment here
is zero. Old W fixes a wing and contracts a pair while losing one M,
so it still needs the unit allowance. The three W miss rows fix as
many centers as they remove M blocks. We conservatively keep their
unit allowance and every non-W allowance.

New links can increase the separate matching term. That whole term
is already bounded by $l-\nu\le2t\le2G_0$ at startup exit, including
the new links, since each vertex has at most three ports. Combining
with $m+E_s\le r_{\rm startup}$ cancels the startup E allowance as
before. Enlarging the counted fallback set from startup to the entire
run is safe. Hence the inherited correction calculation uses
$9G_0+3R'+3c_{\rm clean}+1.5S_{\rm corr}+O(1)$ for free moves.
The cleanup and singleton terms are covered by their startup credits.

On this branch alone change the W drift multiplier to .104. Add
$3\lambda$ to every fallback price except the three link rows. All
are below $.61048$, including the extra charge on O. For example,
old W costs less than .610472 and the free-partner link costs less
than .609367. Adding the surcharge to the latter would fail.
Bounded total W drift justifies a single multiplier for the entire
corrected history. We obtain

$$D\ge(240\lambda+.00029-3.2(.61048))H+
(.135-12\lambda-b)G_0-o(H).$$

The last coefficient is negative, so use $G_0\le H$.

## 4. Divide by the common price

Let $u=3\lambda+b/(1+c)$. Section 1 gives

$$D\le uB-(u-1.5\lambda)S-\frac{be}{c(1+c)}N+O(1).$$

Dropping both deductions and dividing the two lower bounds by u
gives the strict rounded claims. The result depends on the inherited
comparison for repeated examinations and does not establish it.
It also does not bound the length of a switched history from above.

[Exact research tests](test_counter_split.py) check potential increments
at endpoints and kinks, the local startup changes, prices and thresholds.
Run python -m unittest test_counter_split test_wing_supply test_switch_mix test_endpoint_price test_switch_price test_switch_supply test_split_cycles.
