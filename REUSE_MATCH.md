# Assigning distinct positive answers at return time

**Follow-up.** [REUSE_CLEAR](REUSE_CLEAR.md) accounts for the
remaining cases by charging the first clearing of each peer.

**Unreviewed conditional research draft.** This extends
[REUSE_COORDINATES](REUSE_COORDINATES.md) for ordinary OR
transcripts. It gives one simultaneous bound for both return
types. It distinguishes a coordinate that has actually been
cleared by a miss from one merely included in a test.

## Setting and public graph

Keep the assumptions of [REUSE_EXACT](REUSE_EXACT.md), including
the miss floors, live flips, separate source and recipient labels,
and full-record divergence $o(H)$. Use x,a,b,y for the center,
two wings and pendant, with constraints xab and xy. Let I denote
a for an A opening and y for a P opening. After a hit on old u
and fresh I, require that under Q, setting u to one restores the
fresh block factor before subsequent evidence. The block's labels
are disjoint from all other opening blocks and source bits.

Specifically, on fixing all exterior labels at a return with u
one, the block has Gibbs weights restricted by the intervening
OR answers. Require this also after revealing the source and
block labels of earlier returns. This holds for product blocks
with adaptive OR evidence, since fixing the transcript fixes the
queries. Private OR observations available to the policy count
as answers too. Unrecorded feedback or reweighting may invalidate
the assumption.

Form a bipartite graph on each public path. Left vertices are
returns in the following table. A cleared coordinate belongs to
some intervening negative test. Only the indicated peers matter
for classifying the row. Right vertices are positive OR answers.
Connect a return to intervening hits omitting u and containing
at least one of the listed coordinates of its opening block.
Do not include the opening or return test itself.

| Opening and return | Cleared peers | Eligible coordinates | Price |
|---|---|---|---:|
| AA | neither x nor b | a | .00638 |
| AP | neither x nor b | a | .11421 |
| AP | exactly one of x,b | a | .06605 |
| PA | x uncleared | y,a,b | .02810 |
| PP | x uncleared | y | .06605 |

Write $N_r$ for expected counts in the five rows and $\nu$ for
the maximum matching size on the path. Under the exact law P,

$$
\sum_r \mathrm{price}_r N_r\ \le\ \mathbb E_P\nu+o(H).
$$

Every individual return in the table also needs a neighbor.
For example, even many positive observations of both x and b
cannot replace another hit involving a for AP if at least one
of x,b remains uncleared. The aggregate statement matters when
many such intervals depend on the same few answers.

## A greedy matching using hidden labels

Process the selected returns chronologically. Immediately before
each new answer reveal u and the opening block to a proof record
only. If u and I are both one, match the return to any as yet
unmatched neighbor where an eligible local coordinate is actually
one, breaking ties in a fixed order. Otherwise leave it unmatched.
The procedure needs no future observations. Each used hit has
a permanent witness among the labels already revealed. Conditional
on this record the used hit imposes no restriction on a new block.
This is why matching arbitrarily to a test that merely mentions
the block would not suffice.

Fix the record just before a revelation and condition on u one.
Write K for the event of obtaining a match. The Q probability of
I one **conditional on no match** is at most c in the following
list, whenever this conditioning is defined:

* AA and AP with neither peer cleared have
  $c=(1+z)^2/((1+z)^2+2+z)$.
* AP with one cleared peer and PP have $c=(1+z)/(2+z)$.
* PA has $c=1-m_P$, the fresh pendant one-probability.

Here $z=.235$. To prove it fix the exterior as above. For rows
other than PA, any remaining eligible hit forces I zero on the
no-match event. If none remains, the only positive restrictions
that can depend on I are the native clauses. A negative on I
only helps the estimate.

For a wing, fix y as well. When y is zero, x is forced one,
leaving a with odds at most z. When y is one and a is one,
the allowed configurations of the uncleared peers form an
increasing set. If it omits the all-zero configuration, the
native triple is automatic and the odds are again at most z.
If it includes zero, every configuration occurs. With l free
peers the conditional probability of a one is at most

$$
\frac{z(1+z)^l}{z(1+z)^l+(1+z)^l-1}.
$$

The cases l=2 and l=1 give the first two caps. For PP fix
the wings. If neither is one then x is forced. Otherwise apply
the same one-peer calculation to xy.

For PA a remaining hit involving y again forces y zero when
unmatched. Otherwise restrict all wings in the remaining eligible
hits to zero. This keeps every unmatched y-one configuration
and may delete some y-zero configurations, so it suffices to
bound the resulting probability. After that restriction all
remaining positive evidence can at most force x to one. If x
is free, forcing wings zero can only reduce the odds of x zero:
the x-zero case requires at least one wing one, whereas x one
has no such requirement. The probability of y one is therefore
at most its fresh value. If the restricted set is empty there
were no unmatched y-one configurations.

With no public neighbor, apply the same argument without earlier
revelations. The cap is strictly below $zr_j/(1-r_j)$ with
$r_j=\ell_j/m_j$, contradicting the public flip bound of
REUSE_COORDINATES. Absolute continuity transfers this pathwise
necessity to P.

## Transferring the simultaneous count

First select only returns among the first L per source, numbered
across all types as in REUSE_EXACT. Run the matching for all
five rows together. In a row let N count selected returns, U
source zeros, V simultaneous source and recipient ones and B
matches, all in expectation under P. The conditional cap says
that under Q the bounded increment

$$
1_{\{u=1,I=1\}}-c1_{\{u=1\}}-(1-c)1_K
$$

has nonpositive mean conditional on the record before each
selected revelation. The record is a common projection of the
full input with at most $O(H)$ revelations. Chain rule, Pinsker
and Cauchy-Schwarz give $V\le c(N-U)+(1-c)B+o(H)$.
There is no flip conditional on this matching record.

The public and separate numbered records of REUSE_EXACT give
$U\ge r_jN-o(H)$ and $V\ge zU-o(H)$ for fixed L, since the
row is known before return. Thus

$$
B\ge \frac{zr_j-c(1-r_j)}{1-c}N-o(H).
$$

Sum the rounded prices, use the pathwise maximum matching bound
and remove the cutoff by REUSE_EXACT section 3. No stabilization
of the greedy matching as L changes is needed.

[Tests](test_reuse_match.py) check the constants with rational
arithmetic and exhaust the distinct local restrictions produced
by ORs. Hits already satisfied by the exterior can be dropped
in the local check. Keeping them eligible for matching can only
remove further I-one cases from the unmatched population.
This leaves returns outside the table and the global supply of
matchable hits uncontrolled. It gives no unconditional HHW bound.
