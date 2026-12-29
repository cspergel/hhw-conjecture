# Keeping the assigned tail and projecting old pairs

Unreviewed AI-assisted research draft. This strengthens the
accounting of [Shadow](SHADOW.md) with a larger sublinear
error. The proof uses its scores and prefix. It does not show
that the gains cover all the narrow contacts.

## 1. Bound

Use the dense opening and stopping mean of Shadow. As there,
if I is at most a sufficiently large constant times sqrt(n)
one can just absorb the loss in the error and put the terminal
counts below equal to zero. Otherwise start with all exterior
positions assigned and with I fresh triples. Keep two types
of assigned positions. Ordinary ones have auxiliary product
parameter between .184 and .222. All initial and newly drawn
positions in Shadow have this property. Mark the spares from
the new projection below as special. Publicly fixed goods
are always deleted from queries.

With t,y,G as in Shadow and

    g(t) = -lambda + .98 min(.04,(t-t0)^2),

the following necessary condition holds for a saving tree.

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S + .080 C_full
      + E[.12 J + .32 K + .055 P + sum G(y) + sum g(t)]
      <= O(sqrt(n log(n+2))).                               (1)

Here P counts new projections of assigned pairs, not the
contractions inside one-position observations. The first sum
is over assigned-only observations **through identification**.
The second runs over one-position observations, with just the
following exception. Omit a step if t>.665856 and its padding
contains a special position. Its possible loss is already
included in the coefficient of P.

Thus negative summands still require an actual pair query
using one fresh member and one assigned ordinary position.
In particular the new gains do not widen that exception.
All expectations use the real comparison and all t,y use
the auxiliary calculation on its public history.

## 2. New moves

Whenever two ordinary assigned positions are an isolated
positive pair in the logical family, apply the isolated pair
lemma before the next query, provided a good remains. Use
the same positive-clause representation in the auxiliary
law. In detecting isolation delete forced goods, satisfied
clauses, duplicates and supersets of other clauses, using
only public fixes and clause implications that hold before
the total. Never use an implication specific to the exact
layer to drop an auxiliary clause. A free choice of label
order or between eligible pairs is deterministic and public.

The projection reserves one defective and earns one depth
unit. Map the old pair to the bit indicating a double. This
preserves the exact total including the reserved defective.
If the real probability of a double at this history is b,
the entropy lost in the map is at most 1-b. With probability
.001 independently, also reveal the double bit and fix the
spare accordingly. Otherwise it stays assigned and special.
The extra disclosure costs at most .001 in expectation.
Thus the expected payment is at least b-.001. The projection
lemma is a height inequality on the full family, so this
comparison need not identify which old single orientation
was present.

In the auxiliary law the pair is independent of the other
slots. With parameters a,c its double probability is

    d = ac/(a+c-ac) >= .184/(2-.184) > .1013.

The new bit therefore has its own independent parameter d.
Never project a pair involving a special bit by this rule.
Special bits can be in any other observation. They have
no effect on the product update in Shadow. The independent
occasional revelation lets the public-law estimate below
control the sum of b-d even though the bit normally stays
hidden.

At the private cutoff of Shadow, announce the remaining count
on the fresh triples. Fix their entries publicly to any one
canonical list with that count and each triple positive.
Discard their debt for a loss bounded by a constant times
their number. Keep the assigned slots and their remaining
total. This public restriction has lifts because no clauses
cross the partition and every remaining triple is untouched.
The announcement costs at most log2(3n+1). Continue with
the same pair priority and assigned-only queries to a
singleton family. After cutoff no other kind of query is
needed. Each paid test or projection still drops the minimum
height, so there are at most n such actions in all.

## 3. Transferring the public probabilities

Here is an alternative to the maximal inequality in Shadow.
It also permits queries after the cutoff. Consider the law R
of the real calculation and a comparison law Q on the same
space of complete trajectories, including all hidden draws.
The latter starts without initial conditioning and without
the exact total on its samples. Use the same logical families
to choose tests, and the same public rules and transition
kernels. In Q independently guess a cutoff index among 0
through n and a count among 0 through 3n. Announce the
cutoff and count only at the guessed index. Prior to that
announcement the guesses are ignored. A branch with nonsensical
guesses or impossible public continuation can terminate.
On the real side stop at first reaching the cutoff as usual,
checking after each action. If the cutoff precedes a required
projection, carry it out just after the announcement when
still applicable.

On every real full trajectory Q gives at least its R probability
divided by 2(n+1)(3n+1). Indeed the initial viability event
has probability at least half, the matching guesses cost the
two integer factors, and the remaining kernels agree at every
step of a matched trajectory. In particular Q does not filter
the assigned bits by the guessed total. The real policy always
uses the Q parameters for its draws. Hence relative entropy
of R from Q is O(log(n+2)). The same is true on the public
history by summing over hidden data.

Apply the relative entropy chain rule on those public histories,
padding the process by null symbols if needed. Include cutoff
decisions, public restrictions and the independent audit coins.
For any one binary observation per action, the expected sum of
absolute differences of the two conditional probabilities is
O(sqrt(n log(n+2))) by the binary divergence inequality and
Cauchy-Schwarz. Condition on the public choice to perform the
action. This also works for the event that the audit coin fires
and reveals a double. Its probabilities are .001 b and .001 d.
Thus the expected sum of |b-d| over projections obeys the same
bound, with a larger fixed constant.

For assigned-only observations apply this comparison directly
to the bounded log prediction of Shadow. For a one-position
observation the conditional mean and the score at fixed hidden
data each depend on the padding indicator only, with uniformly
bounded coefficients. Its real and auxiliary public miss
probabilities are S(z) times the corresponding probabilities
of a padding miss, with the same S(z)>.58. Thus both the
mean discrepancy and the expected score discrepancy are
controlled by the public bound. Private choices between
restrictions in Shadow already have the required conditional
mean given all old data.

For the cutoff estimate center each new consumed weight at its
mean given the real public and private past. As in Compensation,
the uncentered drift is a bounded predictable multiple of
the padding miss indicator minus t. Its difference from
the same multiple of the answer miss indicator divided by
S(z) minus t is a bounded private martingale difference.
Center the latter expression at its real public conditional
mean to get a public martingale difference. The remaining
predictable sum is bounded in expected absolute value by
the public discrepancy estimate. This gives expected
O(sqrt(n log(n+2))) remaining fresh slots at cutoff. Pair
maps and audit disclosures do not change the physical weight.
Publicly fixed defectives are counted once in this identity.
The entropy and completion arguments of Shadow otherwise
apply, and there is no remaining assigned debt at the final
singleton. This proves (1) before accounting for special bits,
with all g(t) included and coefficient .1003 for P.

## 4. Paying the exceptional observations

Each omitted turn has auxiliary probability of a miss at
least .58 times .665856, greater than .38. A real miss fixes
at least one previously live special bit good. There can be
at most P such misses on a trajectory. Thus if R0 counts
these turns,

    .38 E[R0] <= E[P] + O(sqrt(n log(n+2))).

They cost at most lambda each. Since .1003-lambda/.38>.055,
this proves (1). If there are no special positions in the
padding, two assigned positions still give t<=.816^2.
With special padding all retained terms have nonnegative
g(t).

## 5. An illustration with old positive triples

Call an assigned triple clean if it is isolated, has three
ordinary positions and only the triple positivity constraint.
At a one-position observation involving an assigned clean
triple, t is at most

    1-.184/[1-(1-.184)(1-.222)^2] < .637,

so the retained g(t) is at least .008. At an assigned-only
observation meeting a clean triple one can account for at
least .02 in expectation using G and the projections, up
to the same total error. Count once per such test regardless
of how many clean triples it meets. Use the following disjoint
charges in place of the indicated terms of (1).

If y is outside [.4,.6], G alone pays. Within that interval
there can be only one tested member of each such triple since
the auxiliary probability of two members both good is below
.325. Even two different clean triples give y<.406 and
G>.025. Otherwise a miss leaves a single isolated ordinary
positive pair in the touched triple. Its two other positions
were not in the test. Give that pair priority for projection.
A cutoff announcement fixes only fresh positions, so the
pair is still present. If no good remains the process ends
and this can spoil at most one such payment. Use the public
probability comparison and .4 times .055>.02 to pay these
tests in aggregate. Do not also count the same projections
or G terms separately.

Run python -B -m unittest test_tail_projection test_shadow.
The tests check arithmetic, the pair map and a small
hidden-dependent guess calculation. They do not verify the
general information argument or bound the remaining loss.
