# Splitting the wing count by the other wing

**Follow-up.** [Opening misses](REUSE_OPENING_MISSES.md) improve the conditional bound to .179794.

**Unreviewed conditional research draft.** Under the hypotheses of
[REUSE_SHARED](REUSE_SHARED.md), with the full fresh block labels in
the underlying record of [REUSE_EXACT](REUSE_EXACT.md), the expected
number N of counted returns among T ordinary attempts satisfies

$$
N\le .191423 T+o(H).
$$

The coverage of ordinary contacts is unchanged. There is still no
bound here on intervals that require nonordinary contacts.

## Which openings can pay for a mark?

Use the partition $T=X+Y+F+S+U$ of [REUSE_OVERLAP](REUSE_OVERLAP.md)
and W, Z, J and the actual source-zero counts $L_A,L_P$ of REUSE_SHARED.
In a wing opening the old bit u is tested with a from the fresh block
xab, xy. Keep track of the other wing b. At a later ordinary mark
of x, a or y, b may already have been observed. Its distribution
at the mark can therefore differ from its native distribution.

Consider tests with one wing mark, grouped predictably by marked
coordinate and fresh destination, including abandoned intervals.
Write D for expected marks with u zero and $B_i$ for expected marks
with u one and $b=i$. Put $G=D+B_0+B_1$. Use the constants
$r,t,s,c,v$ of [REUSE_GATE](REUSE_GATE.md). The conditional Q zero
probabilities after the opening hit are

| Mark | u zero, either b | u one, b zero | u one, b one |
|---|---:|---:|---:|
| a | 0 | v | s |
| y | c | v | c |

Indeed u zero forces a one. With u one and b zero the remaining
clauses xa and xy are symmetric, and with b one only xy remains.
The x mark was excluded in REUSE_GATE.

Compare the public miss floor with the upper bound from this table.
In the latter record reveal u and b together with the answer at each
selected test. Earlier revealed b labels are exterior to the current
block by disjointness, and the fresh recipient is independent of the
old labels. Dropping other padding and applying the bounded increment
transfer of REUSE_GATE gives, up to additive $o(H)$,

$$
rG\le vB_0+sB_1\quad(a),\qquad
rG\le cD+vB_0+cB_1\quad(y).
$$

Here the floor divided by the fresh zero probability is at least r.
We impose no floor conditional on the additional labels.
Consequently both cases satisfy

$$
D\le fB_0+gB_1+o(H),\qquad
f=(v-r)/(r-c),\qquad g=s/r-1.
$$

For a the first coefficient could be $v/r-1<f$, and for y the
second could be $-1<g$.

## Pay once per test

Put $p=.140521$, $w_0=(1-p)f-p$ and $w_1=(1-p)g-p$.
Both weights are positive. Subtracting $pG$ gives
$D\le pG+w_0B_0+w_1B_1+o(H)$. Two simultaneous wing marks
together cost at most $2(1-r/s^2)<p$ per test by
[REUSE_PENDANT](REUSE_PENDANT.md), so omit them from the B counts.

Sum the B counts over the single marks. Each such source one can
be charged once to its opening. In a separate full record at all
X wing openings, u is known before the fresh block is sampled.
Under Q, given that record, the expected indicator of u one and
b zero is $m_A 1_{\{u=1\}}$ by symmetry of a and b. Transfer
this bounded difference to P over all openings, and likewise for
b one. The opening floor gives at most $(1-r)X+o(H)$ source ones
as in REUSE_GATE. Thus the two B totals are at most
$m_A(1-r)X$ and $(1-m_A)(1-r)X$ respectively, up to $o(H)$.
This step never conditions the opening law on a future mark.

Every counted wing-opening return zero was zero at its mark.
Since marks use tests in U outside the W unmarked wing returns,

$$
L_A\le p(U-W)+(p-k)X+o(H),\quad
k=p-(1-r)[m_Aw_0+(1-m_A)w_1].
$$

Add $L_P\le p(Y+F+S)+o(H)$ and apply the shared return bound with
$e=r/s-r$. This yields

$$
rJ+t(N-J)+eZ+kX+pW\le pT+o(H).
$$

Now $J\le X+W+Z$ and $0<k<\min(e,p,t-r)$, so the left side
is at least $(r+k)N$. The [rational checks](test_reuse_wing_split.py)
verify the fibers and $p/(r+k)<.191423$. This is a conditional
return count, with no unrestricted HHW ratio implied.
