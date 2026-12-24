# When an ordinary return is also a contact

**Follow-up.** [REUSE_SHARED](REUSE_SHARED.md) obtains the same
rate without the additional conditional flip imposed here.

**Unreviewed conditional research draft.** In the setting of
[REUSE_PENDANT](REUSE_PENDANT.md), add the following comparison
hypothesis. At a counted return, the upward flip of its source
can keep all marked block coordinates fixed at that test, also
conditional on previous and current marked source labels. The
same ratio z applies. This holds for distinct live coordinates
in a product Gibbs input with OR evidence and the disjoint label
requirements of the earlier drafts. A projected source need
not have this property.

Let T count ordinary attempts and N the returns counted by the
ordinary contact rules of REUSE_PENDANT and [REUSE_GATE](REUSE_GATE.md)
together. All counts denote expectations under the exact law.
Then

$$
N \le .192723 T + o(H).
$$

This improves the earlier .22583 coefficient under the added
hypothesis. It does not count intervals whose required contacts
are nonordinary.

## Reserving tests for returns

Write $r=.467/m_A$, $t=.468/m_P$ and $s=1/(1+z)$ as before.
Weight a return by r for a wing destination and t for a pendant
destination. Let $R_A,R_P$ be the resulting sums grouped by
**opening** type, and J the number of returns to a wing.
Thus $R_A+R_P=rJ+t(N-J)$.

Partition the attempts into the following disjoint categories.

* X and Y are tracked singleton openings, wing and pendant.
* F and S are ordinary first and second marks for pendant
  openings. Use the same predictable selections as in
  REUSE_PENDANT, including marks on later abandoned intervals.
* U comprises all remaining ordinary attempts.

Each pendant mark excludes a second mark and excludes an opening
as shown in REUSE_PENDANT. It also excludes a counted return.
Indeed the return source is distinct from the marked coordinate.
Flipping it up bounds the probability both are zero by
$s m_A<r$. A counted return needs at least r on its joint
padding zeros by freshness. Consequently at least
$(J-X)_+$ wing destinations belong to U. This uses the positive
part of the difference of expectations, which is sufficient.

A wing-opening mark can occur only in U. If its test is also a
counted return, there cannot be two marks since $s^3<r$.
The y mark is impossible by $s m_A<r$, and x was already
excluded. For an a mark, the opening source zero forces a one.
When that source is one, flipping a and the distinct returning
source bounds their joint zero probability by $s^2$. Thus the
source-zero allowance on such a mark is at most
$1-r/s^2<.02525$. Here the marked source and returning source
are distinct because the return itself ends its own interval
and is excluded from its mark selection.

As in REUSE_GATE, apply this estimate to a predictable class
of tests. If it has count G and marked source zeros D, the
public floor and a separate record revealing the marked source
with the answer give $rG\le s^2(G-D)+o(H)$ for wing destinations.
The record argument uses bounded increments and the inherited
full divergence bound. No pointwise transfer of posteriors is
needed.

## Combining the two opening types

Let $b=.24598$, $c=b-.02525$ and $a=b(1-r)/(1-b)$.
The opening and mark bounds give

$$
R_A\le aX+o(H),\qquad
R_A\le bU-c(J-X)_++o(H).
$$

The first follows by charging marked zeros to marked ones as
in REUSE_GATE. For the second, a test with no mark costs zero,
a single mark costs at most b and two marks together cost at
most $2(1-r/s^2)<b$. Each wing destination in U has the lower
allowance .02525, including when it has no mark.

For pendant openings the previous draft gives

$$
F\le .532Y+o(H),\quad
R_P\le hF+o(H),\quad
R_P\le dF+\beta S+o(H),
$$

where $h=.437288$, $d=.380167$ and $\beta=.245971$.
The first return estimate uses the first-mark count before
enlarging it to the opening-hit count. The second counts zeros
on first hits and then zeros at second marks separately.

Set $p=.140521$. Mix the two pendant bounds with respective
weights $1-p/\beta,p/\beta$. The coefficient on F is at most
$p(1+1/.532)$, so $R_P\le p(Y+F+S)+o(H)$.

Mix the wing bounds with respective weights $1-p/b,p/b$.
With $k=p-(1-p/b)a$ this gives

$$
R_A\le p(X+U)-kX-(pc/b)(J-X)_++o(H)
\le p(X+U)-kJ+o(H)
$$

since $0<k<pc/b$. Adding gives $(r+k)J+t(N-J)\le pT+o(H)$.
Now $r+k<t$ and $p/(r+k)<.192723$.
[Exact rational tests](test_reuse_overlap.py) verify the
coefficients. This accounting still allows a linear supply
of returns and gives no unconditional asymptotic ratio.
