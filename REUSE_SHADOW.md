# Charging returns only to observations of hidden blocks

**Unreviewed conditional research draft.** Under the additional
record assumptions below, the exact-count experiment of
[REUSE_EXACT](REUSE_EXACT.md) satisfies

$$
.02610 N_{AA}+.12847 N_{AP}+.00267 N_{PA}+.06902 N_{PP}
\le C+o(H).
$$

Here C is an expected entropy budget defined below. In particular,
ordinary tests using only known padding in the enlarged record and
a fresh recipient cost **zero**. This gives a conditional route to
counting exceptions. It does not establish a global HHW bound.

**Follow-up.** [REUSE_POSITIVE](REUSE_POSITIVE.md) gives a
different charge using only positive OR answers.
[REUSE_COORDINATES](REUSE_COORDINATES.md) identifies which
coordinates can be exposed for free in that argument.

## What is hidden

Keep the public policy, live flips, fresh Gibbs blocks, miss floors,
other-source preservation, return numbering, horizon and full-record
divergence assumptions of REUSE_EXACT. Use an additional proof-only
record, called the shadow record. Assume the following implementation
under both laws on the same underlying variables.

For clarity, a fresh block has four bits $x,a,b,y$ constrained by
$(x\lor a\lor b)\land(x\lor y)$ with mass proportional to
$z^{x+a+b+y}$ under Q, $z=.235$. The tested coordinate is a wing
$a$ (type A) or the pendant $y$ (type P). Write $m_i$ for its
fresh zero probability. The public Q miss floors on returns are
$\ell_A=.467$ and $\ell_P=.468$. $N_{ij}$ counts expected returns
under P from opening type i to return type j.

* Old source bits are known in the shadow record at opening. All
  observations and policy choices remain available in public order.
  Every opening is a sole-padding use. If the old bit is one, the
  answer is certain. Hide the **whole** fresh recipient block from
  the shadow record until retirement. Otherwise expose the block
  immediately, including on hits. An interval ends at its return
  before the new answer, or on predictable abandonment. Reveal its
  hidden block then. No hidden block is used as a known source.
* Draw times, kernels and whether to hide the draw are specified
  by the shadow past. Under Q each input kernel is unchanged by
  conditioning on the entire past including hidden blocks.
  For fresh blocks this is their original Gibbs law.
  Inputs are recorded immediately except for the hidden births
  above. This includes any outside randomness and initial labels.
  The full chronological record sees even the hidden draws at
  birth. Its divergence is at most $\delta=o(H)$ bits. An independent
  seed may be drawn early only if these assumptions still hold.
* All remaining observations are deterministic functions of inputs
  already drawn. Charge C the sum of their P conditional entropies
  given the shadow record just before each observation. Exclude
  the proof-only retirement reveals. Process fresh inputs before
  computing answers, and include public disclosures. An opening
  with a hidden birth has a known hit even without the new input.

For example, for an OR of existing labels charge at most one bit
if it touches a hidden block and has no known one. Otherwise charge
zero. Many hidden contacts in the same OR still cost at most one.
The shadow history includes values the policy cannot see. The
public flip inequalities must **never** be applied conditional on
that history.

## Accounting identity

Use the conditional P divergence of all hidden blocks from the
product of their original Q birth laws, averaged over the shadow
history. The product here is a reference measure, even after
observations have correlated the blocks. Start at zero.

At a hidden birth the increase is exactly the expected divergence
of the new P input conditional on the shadow past and hidden vector
from its fresh law. At a visible draw the increase is the mutual
information of the draw with the vector given the shadow past.
This is bounded by the same input divergence, by subtracting the
nonnegative marginal divergence. These input charges together
are at most $\delta$ by the full-record chain rule. Conditioning
on any extra full history can only increase the average input
divergence by convexity, since the Q kernel stays the same.

An observation increases the potential by its conditional mutual
information with the vector, at most its charge to C. Revealing
and deleting a block decreases the potential in expectation by
**exactly** its marginal posterior divergence from its birth law.
This is the joint divergence chain rule with that block first.
Process simultaneous retirements sequentially. Thus all retirement
divergences together cost at most $C+\delta$. In particular,
correlations exposed at a retirement are already accounted for.

## Price per return

Fix types i,j and take only the first L returns per source over
all types, then select this type combination. Write N for the
expected selected count, U for its expected number of source zeros,
V for its expected number with source and opening recipient both
one. By [REUSE_EXACT section 1](REUSE_EXACT.md), retaining the
unrounded ratios,

$$
U\ge rN-o(H),\qquad V\ge zU-o(H),\qquad
r=\ell_j/m_j,\quad z=.235 .
$$

Indeed the public miss lower bound and the full-record fresh
zero upper bound give $\ell_j N\le m_j U+2e$, where
$e=\sqrt{T\delta\ln(2)/2}$. The L separate revelation records
give $V\ge zU-(1+z)Le$. Neither argument uses the shadow record.

Put $p=1-m_i$ and $b=zr/(1-r)$. In all four cases $p<b<1$.
Use the binary log likelihood ratio of Bernoulli(b) to Bernoulli(p)
on the opening recipient coordinate. Its posterior mean is a
lower bound on the block divergence by data processing and
nonnegativity of divergence to Bernoulli(b). With
$a=\log_2(b/p)>0$ and $d=\log_2((1-b)/(1-p))<0$, the selected
retirements therefore pay at least

$$
(a-d)V+d(N-U)
\ge (1-r)D_2(\mathrm{Bern}(b)\Vert\mathrm{Bern}(p))N-o(H).
$$

Only the $N-U$ expected hidden births returning here enter this
calculation. The counts use actual labels because return selection
is known before the reveal. Sum over types, then remove the fixed
cutoff by [REUSE_EXACT section 3](REUSE_EXACT.md). The expected
tail divided by H has limsup bounded by a constant times
$.533^L$. This proves the displayed bound.

## Consequence and gap

In the particular extension of [REUSE_WITNESS](REUSE_WITNESS.md)
where **every** extra assignment D is one of these returns, combine
its low-fallback exception inequality with the minimum price.
Writing E, J and Q here for expected exceptions, ordinary weight
and discharges respectively gives

$$
1.097(E+C/.00267)\ge .007J+.876Q-o(H).
$$

For example, if C is sublinear then all such extra assignments are
sublinear too. This needs control of unmasked observations, including
disclosures, and a valid input representation throughout any policy
changes. A linear number of contacts can still pay the entire bill.
High fallback and general sources remain open.

[Tests](test_reuse_shadow.py) bound the logarithms by rational
atanh series with a geometric tail. They also check the accounting
identity numerically for two automatic hits, an outside bit, exact
conditioning and a pooled observation. They do not certify a
rolling implementation.
