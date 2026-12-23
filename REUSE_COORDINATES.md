# Which coordinates can make a return possible?

**Follow-up.** [REUSE_MATCH](REUSE_MATCH.md) distinguishes
cleared coordinates from other contacts and gives a single
matching bound across five classes of returns.

**Unreviewed conditional research draft.** Use the input and
source assumptions of [REUSE_POSITIVE](REUSE_POSITIVE.md).
Write x for the center of the fresh opening block, a and b for
its wings and y for the pendant. An A opening tests a and a P
opening tests y. The old bit u is its only padding.

## A pathwise restriction

Collect the coordinates of this block consulted after the opening
hit and before the public decision to return. Include all private
disclosures available to the policy. Do not count the artificial
reveals in a proof record. The consulted set must contain at
least one entry in the middle column. Juxtaposition means that
**both** coordinates are required, possibly in different tests.

| Transition | Minimal sets passing the posterior threshold | Maximal sets below threshold |
|---|---|---|
| AA | x, a, by | b, y |
| AP | a, xb | xy, by |
| PA | x, a, b, y | empty |
| PP | x, y | ab |

For example, an A opening followed by a pendant return without
another observation of a requires evidence touching both the
center and the opposite wing. For a pendant opening, observations
of both wings alone can never enable a pendant return.

For this part allow arbitrary observations on the consulted
coordinates and exterior variables. Require that under Q, given
the past and u one, the block retains its fresh Gibbs law at the
opening and subsequent evidence depends on it only through those
coordinates. This excludes unrecorded changes of measure or
hidden feedback from other coordinates. With adaptive choices,
fix a public transcript. Its likelihood given the block depends
only on the coordinates used along that transcript, since the
same answers reproduce the same choices.

At a counted i-to-j return the public Q zero probability q of u
satisfies $q\ge r_j=\ell_j/m_j$ by the fresh miss bound. Flipping
u as in [REUSE_WITNESS](REUSE_WITNESS.md) forces the conditional
probability that the opening coordinate I is one given u one to
be at least $zr_j/(1-r_j)$. But for consulted set S this probability
is a mixture of fresh probabilities given just the values on S.
In particular it is at most

$$
c_i(S)=\max_v
\frac{\sum_{w:\ w|_S=v,\ I(w)=1}z^{|w|}}
     {\sum_{w:\ w|_S=v}z^{|w|}},
$$

using legal blocks and nonempty fibers. The four rows follow by
enumerating all 16 sets. This is a necessary test only. No claim
of attainability is made for sets that pass. The public restriction
also holds P-almost surely by absolute continuity. It uses the
comparison flip, never a flip on the exact slice.

## Counting pooled observations after free exposures

There is an aggregate version that still charges at most one win
per OR. In separate experiments target returns to A or returns
to P. For each opening use the maximal sets in the right column
for that target. Allow the proof record to learn coordinates for
free while the union fits inside one of those sets.

More precisely, whenever new coordinates are needed, expose as
many as possible while keeping that property. Use a fixed or
predictable tie rule. If the union would no longer fit, complete
the free set to a containing maximal set before probing the
remaining coordinates. Freeze this choice thereafter. For example,
for AP expose y and whichever of x and b is requested first.
When a itself is requested first one may choose either maximal set.
Only use the enlarged record for accounting. The policy continues
to see just its own observations.

Check the exposed part of the OR first, including the new free
exposures. Count a win only on a positive local probe of a still
hidden part, stopping at the first win and exposing that block
as in REUSE_POSITIVE. Let $W_A,W_P$ be the expected counts for
the two experiments. With the same full-record assumptions,

$$
.00638 N_{AA}+.02810 N_{PA}\le W_A+o(H),
$$
$$
.05348(N_{AP}+N_{PP})\le W_P+o(H).
$$

In particular the second experiment can cover **all** wing-only
observations of pendant openings for free. On wing openings it
can cover the pendant and either the center or the opposite wing
for free. One can use arbitrary disclosures on freely exposed
coordinates provided the choice of those coordinates uses only
available history. Remaining hidden contacts must be ORs.
The two budgets can charge the same test. They cannot simply
be added and bounded by the number of positive answers.

## Proof of the prices

For each row take p to be the largest $c_i(S)$ over the chosen
maximal free sets. Set $L=\max(p,1-p)$ and use score
$(s-p)_+/L$, where s is the current Q conditional one-probability
of I. On full exposure take $s=I$. The score stays zero through
all free exposures, even conditional on their values. Before the
first paid probe every exposed subset lies in an allowed set,
and the peak is monotone under adding coordinates by averaging.
After that probe there are no further free exposures of this
block. The Q factorization argument is the same as for local
misses, restricting to a fiber at each free exposure.

If a local hit has probability h and conditional mean t of I,
then the expected score increase is at most
$h(1-p)t/L$ when the miss posterior is at most p, and at most
$hp(1-t)/L$ otherwise. Both are at most h. At a selected return
the conditional expectation of $(I-p)/L$ is bounded by the score.
These are precisely the two inequalities needed in the
[positive-answer proof](REUSE_POSITIVE.md). Each coordinate can
be newly exposed only once, so the transfer still costs $o(H)$.
For the targeted type pairs the resulting price is

$$\frac{zr_j-p(1-r_j)}{L}.$$

As a variant, allow only b for free on AA, retaining the same
PA rule. The AA price increases to .06057 with the new win count.
This tradeoff can matter when y is seldom used.

[Rational tests](test_reuse_coordinates.py) check the table,
prices and score increments after every free fiber and local
zero pattern. No bound on the number of wins in arbitrary
strategies or unconditional HHW conclusion follows here.
