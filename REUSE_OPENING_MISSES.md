# Pendant opening misses pay for first marks

**Unreviewed conditional research draft.** Under the hypotheses and
ordinary contact rules of [REUSE_WING_SPLIT](REUSE_WING_SPLIT.md),
the expected number of counted returns satisfies

$$
N\le .179794 T+o(H).
$$

The new constraint is that a pendant first mark whose source is
zero requires an opening hit with that same zero. Freshness fixes
the aggregate ratio between those hits and opening misses, even
when the choice of which hits to follow is adaptive.

## The opening inequality

Use the partition $T=X+Y+F+S+U$ of [REUSE_OVERLAP](REUSE_OVERLAP.md).
Among the Y pendant openings let C count source zeros and M count
misses. All counts are expectations under the exact law. At the F
ordinary first marks let D count source zeros, including intervals
later abandoned. Then

$$
F+M\le Y,\qquad D\le C-M.
$$

These are pathwise inequalities before taking expectations.
Each first mark uses a distinct opening hit, and an opening miss
necessarily has source zero. In the full record of
[REUSE_EXACT](REUSE_EXACT.md), the source is known before the
fresh pendant is sampled. The conditional Q mean of the miss
indicator minus $m_P$ times the source-zero indicator is zero.
Sum at predictably selected openings. The bounded increment
transfer gives $M=m_P C+o(H)$ under P. Thus

$$
Y\ge F+\lambda D-o(H),\qquad \lambda=m_P/(1-m_P).
$$

No distributional assertion about the subset of openings later
marked is needed.

## Keeping the first-mark count and its zeros separate

Write $m=m_A$, $\ell=.467$, $\alpha=.672061$, $\beta=.245971$.
As in [REUSE_PENDANT](REUSE_PENDANT.md), $D\le\alpha F+o(H)$.
Let $L_P$ count actual zeros on counted returns from pendant
openings. Before substituting the bound on D we have, up to
additive $o(H)$,

$$
\begin{aligned}
L_P &\le D-\ell F+m^2(F-D)/(1-\beta),\\
L_P &\le D-\ell F+m^2(F-D)+\beta S.
\end{aligned}
$$

Indeed, first hits contribute at most D minus first misses plus
first misses with source one. The latter count is at most
$m^2(F-D)+o(H)$. Second marks contribute at most $\beta S+o(H)$
zeros, and their ones must come from those same first misses
with source one. This gives the first inequality by using
$(1-\beta)S\le m^2(F-D)+o(H)$ in the second.

Take $p=.128909$ and mix the two bounds with weights
$1-p/\beta,p/\beta$. Put $j=m^2(1-p)/(1-\beta)$. Subtract
$p(Y+F+S)$ and use the opening inequality to get

$$
L_P-p(Y+F+S)\le (j-\ell-2p)F+(1-j-p\lambda)D+o(H).
$$

The D coefficient is positive and substituting $\alpha F$
makes the combined F coefficient negative. This proves the
pendant bound at the smaller p.

## Recombination

With the same f and g as REUSE_WING_SPLIT, recompute
$w_0=(1-p)f-p$, $w_1=(1-p)g-p$ and
$k=p-(1-r)[m w_0+(1-m)w_1]$. The weights remain positive
and two simultaneous wing marks cost less than p together.
The wing proof therefore gives $L_A\le p(U-W)+(p-k)X+o(H)$,
where W counts unmarked wing returns in U.
By [REUSE_SHARED](REUSE_SHARED.md), for J wing destinations
and Z shared returns,

$$
rJ+t(N-J)+(r/s-r)Z+kX+pW\le pT+o(H).
$$

Since $J\le X+W+Z$ and $0<k<\min(t-r,r/s-r,p)$, the left side
is at least $(r+k)N$. The [rational tests](test_reuse_opening_misses.py)
verify all new coefficient comparisons and $p/(r+k)<.179794$.
This leaves nonordinary contacts and the passage to an
unrestricted asymptotic HHW bound open.
