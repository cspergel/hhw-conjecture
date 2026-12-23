# Two contacts after a pendant opening

**Follow-up.** [REUSE_OVERLAP](REUSE_OVERLAP.md) tightens the
combined rate under an additional source flip assumption.

**Unreviewed conditional research draft.** Continue
[REUSE_GATE](REUSE_GATE.md). After a pendant opening, the first
ordinary contact can leave substantial probability that the source
is zero. Separating its two answers gives a useful restriction
even then. The final section counts wing and pendant returns
against a common supply of tests.

## Which intervals count

Use the assumptions of [REUSE_EXACT](REUSE_EXACT.md),
[REUSE_MATCH](REUSE_MATCH.md) and the fresh record and flip
conditions of REUSE_GATE. All ordinary marks use a fresh recipient
independent under Q of the old labels, including in the proof
records below. An opening tests a single source u with fresh y
from a Gibbs block x,a,b,y with clauses xab and xy. Count at most
one return per interval, decided before its answer.

After an opening hit, mark the first intervening observation of
any block coordinate. If it is ordinary and misses on a wing,
mark the next intervening observation of any **other** coordinate
of the block. A repetition of a known zero alone adds no evidence.
Count returns for which the first mark and, after a first miss,
the second mark are ordinary. Include private feedback in deciding
which observations come first. After the required marks there
is no further ordinary-contact condition.

At each mark require that conditional on u and the exterior,
including previously revealed marked sources, the local Q weights
are native Gibbs weights restricted by the opening hit and any
local zeros from the first miss. These conditions hold for disjoint
product blocks with the specified OR histories. There is no claim
for hidden feedback or arbitrary changes in the comparison law.

Write $O_P,B_P$ for expected pendant openings and their hits,
and $N_{PA},N_{PP}$ for expected counted returns by destination.
All expectations are under the exact law. Put
$r=.467/m_A$ and $t=.468/m_P$, using fresh zero probabilities.
Then

$$
rN_{PA}+tN_{PP}\le .437288 B_P+o(H).
$$

Thus their sum is at most $.68424 B_P+o(H)$ and at most
$.36402 O_P+o(H)$. The subscript P here means pendant.

## What can be marked

The table gives conditional zero probabilities under Q, first
with u one, then u zero. After the first miss call the cleared
wing b by symmetry. Use $z=.235$, $c=1/(2+z)$, and let
$v=Q(y=0\mid b=0)$ in a native block. Write g for the native
probability of a zero given y one.

| Stage | Coordinate | u one | u zero |
|---|---|---:|---:|
| First | x | .21804 (rounded) | g |
| First | either wing | $m_A$ | g |
| First | y | $m_P$ | 0 |
| Second | x | .13351 (rounded) | c |
| Second | a | v | c |
| Second | y | v | 0 |

These follow by weighting each admissible assignment by z to its
number of ones. Source zero forces y one. In that case at first
only xab remains, giving the three equal entries g. After clearing
b only xa remains when y is one.

An ordinary contact needs marginal zero probability at least r
on every tested old bit, and at least t for a pendant destination.
Only a wing can be first, and only a or y second. Both marks
must have a wing destination. Neither can include another
uncleared coordinate admitting the public upward flip. Indeed
the chosen coordinate has zero probability at most $m_A$,
and flipping the additional zero while keeping the chosen one
zero bounds their joint zero probability by
$m_A/(1+z)<r$. In particular a first miss clears just one wing.

A return without the first mark, or without the second after a
first miss, is impossible. With u one the native y probability
of one is then $p=1-m_P$ or $1-v$. The source flip of
[REUSE_WITNESS](REUSE_WITNESS.md) bounds the public source-zero
probability by $p/(p+z)<r$ in both cases.

## Counting the two answers

Let G count ordinary first marks, D those with source zero, L
their misses and W the misses with source **one**, in expectation.
Keep even intervals later abandoned. Put $m=m_A$. The public
floor and the conditional table give

$$
.467G\le L+o(H),\quad L\le m[m(G-D)+gD]+o(H),
\qquad W\le m^2(G-D)+o(H).
$$

In particular $D\le\alpha G+o(H)$ with
$\alpha=.672061>(m-r)/(m-g)$.
For ordinary second marks write $D',W'$ for source zeros and
ones respectively, irrespective of the second answer. The same
argument with v,c gives

$$
D'\le\beta(D'+W')+o(H),\qquad
\beta=.245971>(v-r)/(v-c).
$$

To justify these transfers, use the public record for each miss
floor. In a separate record expose the source label with the
answer at each mark. The upper estimates hold conditionally
before this exposure by dropping extra padding on a miss.
For W multiply the miss indicator by the source-one indicator.
The chain rule and Pinsker argument in REUSE_EXACT transfers
these bounded increments with total error $o(H)$ over $O(H)$
opportunities. No public floor is needed after revealing labels.

Every second mark with source one came from a first miss with
source one, so $W'\le W$. First hits supply at most $D-L+W$
source zeros. First misses supply at most $D'$ at return.
Using the public and fresh records at returns as in REUSE_GATE,

$$
\begin{aligned}
rN_{PA}+tN_{PP}
&\le D-L+W/(1-\beta)+o(H)\\
&\le [\alpha-.467+m^2(1-\alpha)/(1-\beta)]G+o(H).
\end{aligned}
$$

The coefficient of D before substitution is positive since
$m^2<1-\beta$. The bracket is below .437288. Now $G\le B_P$
and $B_P\le .532O_P+o(H)$.

## Sharing the ordinary tests

Include wing openings and their counted returns from REUSE_GATE.
Assume all tracked blocks and source labels obey the disjointness
rules together. Require the upward flips of other uncleared
marked coordinates also after conditioning on past and current
marked source labels.
Let $T_A,T_P$ count all ordinary attempts by fresh type and
$O_A,O_P$ their tracked singleton openings. Let R be the sum
of expected counted returns weighted by r for a wing destination
and t for a pendant destination.

Each mark uses an old block coordinate, so it cannot itself
be a tracked singleton opening. The following estimate counts
a shared test only once.

$$
R\le .380167(T_A-O_A)+.087163(T_P-O_P)+o(H).
$$

* Charge pendant intervals to their first mark on a hit and
  their second mark after a miss. On first marks the expected
  source zeros on hits are at most
  $D-L+W\le[\alpha-.467+m^2(1-\alpha)]G+o(H)$,
  below .380167 per mark up to the error. On second marks use
  .245971. Neither can coincide with another mark by the flip
  bound above.
* A single wing-opening mark with wing destination costs at
  most .24598 by REUSE_GATE. With pendant destination only a
  can be marked, since $v<t$. Its bound is
  $1-t/s<.087163$ for $s=1/(1+z)$.
* Two simultaneous wing-opening marks require a from each
  block, since $vs<r$. They require a wing destination since
  $s^2<t$. For each marked source the miss is impossible if
  that source is zero. Otherwise the two a coordinates are
  simultaneously zero with probability at most $s^2$ by the
  upward flips. Thus both together cost at most
  $2(1-r/s^2)<.380167$ by the same bounded transfer, revealing
  both labels together. Three marks are impossible since $s^3<r$.

Use predictable classes by current marks, never by eventual
return. The hit indicator is part of the increment. The record includes
both answers.

As a consequence put $T=T_A+T_P$, $O=O_A+O_P$. The opening
bounds give $R\le bO+o(H)$ for $b=.437288\cdot .532$, since
the wing coefficient $.24598\cdot .533$ is smaller. The supply
bound gives $R\le d(T-O)+o(H)$ for $d=.380167$. Intersecting
these two linear bounds gives a total expected counted return
number at most

$$
\frac{bd}{r(b+d)}T+o(H)\le .22583T+o(H).
$$

[Exact tests](test_reuse_pendant.py) check the fibers and rate
arithmetic. The result allows a linear number of returns and
does not control nonordinary marks. It gives no new unconditional
HHW ratio.
