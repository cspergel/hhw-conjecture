# A paired sequence where intermediate values cancel

Unreviewed AI-assisted research note on [Attached](ATTACHED.md).
This is a local obstruction for the particular auxiliary law.
It is not a strategy for beating individual testing or a
counterexample to a conjectured bound.

## 1. Statement

Use the auxiliary product calculation of Shadow, giving each
opening a distinct initial free assigned p-bit for its partner.
Keep its prescribed mean-matching draws, its contraction on a
miss and its answer predictions. Do not disclose hidden data or
perform additional reductions in this experiment. Charge the
actual expected depth and entropy score of these moves. Use no
assigned successor credit on the final branches.

There is a sequence of m openings and at most m further tests
with expected score below -.016 m, for every positive m.
Giving arbitrary intermediate values to the A and P occurrences
of Attached cannot change this sum when every such value is
debited again, including any unmatched remainder. This also
holds for signed values depending on hidden bits. The deficit
persists even with optimal prediction of the assigned answers.
It shows where a direct attempt to pay all the retirements
using just those intermediate values would fail.

## 2. Calculation

An opening tests x from a fresh triple xbc with an independent
free assigned e. Write p=(3-sqrt(5))/4. Put t=1-p and take z
from Shadow. Use Q=1-z. The opening miss has probability
r'=t S(z). By the log-ratio identity in Shadow its expected
score before successor credits is at most

    -lambda + KL_bits(r' || r) < -.01696.

Indeed the omitted draw divergence is nonnegative. One has
.1906481<z<.1906482 and .4807<r'<.4808. The divergence is
at most (r'-r)^2/[r(1-r) ln 2], below .00021.

Make the m openings on disjoint sets. Sort the public hits by
order of occurrence and group them in consecutive pairs. Given
that history the hit components are independent copies of A,
with private parameters z and root parameter p conditioned on
the two clauses. In each matched pair test the two b positions
together. On a miss, test the two c positions together. Stop
there on either branch. The two miss probabilities, the second
conditional on the first miss, are

    y1 = [Q(1+Qp)/(1+Q(1+Q)p)]^2,
    y2 = [Q/(1+Qp)]^2.

The first is the square of the side miss in Attached. In the
second both triples have shortened to pairs. The two copies
remain independent on a joint miss. In particular

    .5332 < y1 < .5333,    .4913 < y2 < .4915.

The exact expected further score per match before new credits
is G(y1)+y1 G(y2), where G(y)=1-H_bits(y). It is below .0034.
For instance on this interval and back to 1/2 one has
y(1-y)>.498^2, so Taylor's formula with the second derivative
1/[y(1-y) ln 2] gives the stated upper bound. The expected
number of matches is at most .52 m/2. This proves the claim.

## 3. What needs to pay

On the first side hit the two A components are joined by the
positive pair bb'. The probability is 1-y1. On the second hit
one gets the positive five-edge path

    e -- x -- c -- c' -- x' -- e'.

This has probability y1(1-y2). After both misses x and x' are
defective, with only the two free partners remaining. If the
only added nonnegative payments per match are the conditional
mean credits L and R on the two hit shapes, any nonnegative
overall balance for this experiment requires

    .467 L + .272 R > .0618.

Indeed the coefficients bound the two hit probabilities above,
and 2(.01696)/.52-.0034>.0618. In particular paying only .010
on the path would require more than .126 on the first join.
This suggests treating the two hit shapes jointly in a future
policy, or changing the draws when the matching pattern appears.

The experiment ignores the fixed total and makes no optimality
claim for the proposed test choices. In the actual comparison
the proof controls the retirement values by rare disclosure.
This calculation uses the undisturbed law and prices no later
tests on the surviving shapes. It does not bound how much can
be recovered from them, and it does not establish that a saving
tree realizes this sequence.

## 4. Replays and cross-checks

Run python -B -m unittest test_side_match test_attached_joint.
The first checks the brackets with rational arithmetic and
the residual five-edge path. The second independently sums
labeled word weights on two A components with a shared exterior
bit f. It tries all 19 nonempty increasing events on the two
roots and f, with four parameter settings and 18,240 mask
checks. It verifies the joint miss bound and the net debit
correction used in Attached for these examples. The events
(e or f) and (e' or f) together give positive correlation
between the side misses. The single event (e or e') gives
negative correlation. Treating these sides as independent
would therefore be unsafe in the general comparison.

Separately the full slower replay of [Long join](LONG_JOIN.md)
with python -B verify_long_join.py completed with zero reported
issues. It checked 3,828 length pairs with 444,048 internal,
19,140 two, 19,140 more and 34,452 exact rows, using the
program's category names. This replaces the internal lower
envelope by individual checks. It shares the moment and
payment routines with the other verification and supplies
no independent validation of those routines.
