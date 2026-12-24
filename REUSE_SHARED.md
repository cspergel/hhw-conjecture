# Charging extra source zeros at a shared return

**Follow-up.** [REUSE_WING_SPLIT](REUSE_WING_SPLIT.md) tightens the conditional rate to .191423.

**Unreviewed conditional research draft.** The bound
$N\le .192723T+o(H)$ of [REUSE_OVERLAP](REUSE_OVERLAP.md)
holds under the assumptions of [REUSE_PENDANT](REUSE_PENDANT.md)
alone, with its ordinary contact rules for both opening types.
We can drop the additional flip of the returning source conditional
on marked source labels. We still require the public source flip
of [REUSE_EXACT](REUSE_EXACT.md), the local conditional Gibbs laws
at marks, and the same full-record divergence and freshness bounds.

## Condition in the other order

Use the notation of REUSE_OVERLAP. At a return let v be its source.
Before the test, $Q(v=0)\le s=1/(1+z)$ on the public history.
For a simultaneous mark of a different opening, v is exterior
to that opening block. Conditional on its exterior and its own
source, the zero probability of the marked position is at most
$m_A$ for a pendant-opening mark. The same is true of a y mark
for a wing opening. Hence the probability of v and that position
both zero is at most $s m_A<r$, too small for the ordinary floor.
This uses the mark's conditional law with v fixed and only the
**marginal** public bound on v.

The only possible simultaneous mark is therefore a for a wing
opening, by [REUSE_GATE](REUSE_GATE.md). Its conditional zero
probability is at most s. Two such marks with v zero would have
joint probability at most $s^3<r$ by conditioning successively
on the exteriors of the two disjoint blocks. Also $s^2<t$, so
the destination must be a wing. In particular the partition
$T=X+Y+F+S+U$ of REUSE_OVERLAP still applies and pendant marks
cannot be returns.

## Transfer at the shared test

Let Z count returns sharing an ordinary mark, in expectation
under the exact law. These tests are predictably selected.
Write D for the expected number with v zero. A miss requires
v zero, the marked a zero and a fresh wing zero. In the proof
record reveal the marked source at every ordinary mark, with
the answer. By the time v returns in a counted interval it has
already been revealed at its own earlier mark. Thus v is known
in this record, which only conditions on the same past marked
source labels as REUSE_PENDANT. These labels are exterior to
every opening block.
Under Q the conditional expected miss indicator is bounded by

$$
m_A s\, E_Q[1_{\{v=0\}}\mid\text{record before the test}].
$$

One may first drop all other padding, then integrate the fresh
recipient independently and condition on the marked block's
exterior. Applying the bounded-increment transfer in REUSE_EXACT
and the public floor separately yields
$.467Z\le m_A sD+o(H)$. Thus these returns cost at least $r/s$
source zeros each in aggregate, an extra $e=r/s-r>.15018$.
There is no conditional flip of v in this argument.

## Counting only the unused mark slots

Let $L_A,L_P$ count actual source zeros at counted returns by
opening type, in expectation. Ordinary returns outside Z still
require r or t zeros by destination. With J the number of wing
destinations and N the total return count,

$$
rJ+t(N-J)+eZ \le L_A+L_P+o(H).
$$

Let W count wing destinations in U with **no** simultaneous mark.
Every wing destination is in X or U, so $J\le X+W+Z$.
All upper bounds in REUSE_OVERLAP were obtained by paying for
actual return zeros from earlier marks. Retain those bounds
before replacing zeros by destination weights. In particular

$$
L_A\le aX+o(H),\qquad L_A\le b(U-W)+o(H),
\qquad L_P\le p(Y+F+S)+o(H).
$$

The second bound simply drops W unmarked tests. It allows the
full mark charge b on every shared return. The other two bounds
are the opening estimate and the pendant mixture respectively,
with $b=.24598$, $a=b(1-r)/(1-b)$ and $p=.140521$.

Mix the two wing estimates with weights $1-p/b,p/b$. Adding
the pendant estimate gives

$$
rJ+t(N-J)+eZ\le pT-kX-pW+o(H),\qquad
k=p-(1-p/b)a.
$$

Since $k<\min(p,e,t-r)$, the left side after moving the X and
W charges over is at least $(r+k)N$. This recovers the
coefficient since $p/(r+k)<.192723$.

[Exact checks](test_reuse_overlap.py) verify the local comparisons
and mixture constants. The conclusion continues to exclude
nonordinary first contacts from its coverage. It gives no
unrestricted HHW ratio.
