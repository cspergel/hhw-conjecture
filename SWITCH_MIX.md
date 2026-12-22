# What a short switched run would have to contain

**Unreviewed conditional research draft.** Assume the full policy and
hypotheses of [ENDPOINT_PRICE](ENDPOINT_PRICE.md), including the upstream
entropy comparison. Consider a putative counterexample at the terminal
count stop before the raw cutoff $R=3.2H$, where $H=\lfloor d/80\rfloor$.
For sufficiently large H, if $B\le12H$, all of the following are necessary,
with or without startup correction:

* $2.40H<Z<4.059H$ pure free triple counter misses.
* $S<1.132H$ free singleton and pair cycle steps.
* $v>5.75H$ surviving linked triple vertices.
* $R>3.082H$ and $W+O>2.961H$.

In particular even a run with many examinations of the same components
cannot substitute arbitrary repetitions for the specified misses. With
$Z=0$ one needs $B>24.95H$. With $v=0$ one needs $B>13.35H$.

## Keep the same counter, vary the proof

Write $A=X+N$ for post-switch free triple hits and pendant conversions,
so $B=A+Z+S$. As in [SWITCH_PRICE](SWITCH_PRICE.md), the cancellation
count is nonnegative and at least
$A-Z/c+.307\sum_i m_i-o(H)$, where $c=.270715$.
Take weight t on this latter bound and 1-t on zero. Subtraction from
births leaves $(1-t)A+tZ/c$ and the same wing credit with t in place
of the former fixed weight. All weights apply to the same run.
Repeated visits do not create new M inputs. This uses the inherited
rule against reclassifying a network vertex as an ordinary M.

Keep $\lambda=.013$. Let b be the lineage price, h the wing drift
multiplier and k the fallback cap. Use $t_*=c/(1+c)$.

| b | t | h | k | r |
|---|---|---|---|---|
| .057 | $t_*$ | .139 | .620 | .93349 |
| .040 | $t_*$ | .123 | .623 | .94089 |
| .057 | 1 | .139 | .60752 | .973426 |
| .057 | 0 | .139 | .624 | .92069 |

For each row set $a=3\lambda+b(1-t)$, $z=3\lambda+bt/c$,
$s=1.5\lambda$, $j=\max(0,5.271\lambda-.012-b)$.
The combined comparison gives

$$aA+zZ+sS+jv\ge rH+k(3.2H-R)+(k-.314)(V+Y)-o(H).$$

Indeed the ENDPOINT_PRICE stock table stays fixed. For q even the
smaller b works since $.013(8.841)=.114933<.075+.040$.
The surviving vertex deficit j must now be retained, equal to .016523
in row two and zero elsewhere. For each wing row the adjusted loss is

$$l_i+\lambda(3.3415a_i+m_i-f_i)-b(d_i+.307t m_i)-h\Delta_i<k.$$

The drift sums to bounded error. O costs .607515, while V and Y each
cost less than .314. Charging the latter two their smaller price and
keeping unused fallback capacity gives the two extra terms displayed.
In the correction case drop the additional favorable
$3\lambda(3.2H-R)$. Taking the worse startup with $G_0\le H$ yields

$$r=\min(234.1545\lambda-.03671-b-3.2k,\;
228\lambda+.13529-b-3.2(k+3\lambda)).$$

## Reading the constraints together

In row one $a=z$. Under the cap on B the available slack is
$(12a-r)H+o(H)$. It pays simultaneously for $(a-s)S$,
$.620(3.2H-R)$ and $.306(V+Y)$. Since $.620>.306$, it also bounds
$.306(3.2H-W-O)$. Row two requires $jv\ge(r-12a)H-o(H)$.
In rows three and four use $s<a$ to get
$(z-a)Z\ge(r-12a)H-o(H)$, reversing direction on division in row four.
For the two zero-count claims use rows three and two respectively
without the cap on B.

[Exact arithmetic tests](test_switch_mix.py) check the strict rounding
and price comparisons. A lower b of .039 fails on q. The relaxed
inequalities allow $(A,Z,S,v)/H=(9.45,2.55,0,10)$ with
$R/H=3.199$ and $V=Y=0$. This is a check on the limits of the inequalities,
not a constructed history. The raw stop, longer runs and validity of the
upstream transfer remain open.

Run python -m unittest test_switch_mix test_endpoint_price test_switch_price test_switch_supply test_split_cycles.
