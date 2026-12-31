# Inspecting reserve labels in overlapping tests

Unreviewed AI-assisted research draft. This pays a positive
fraction of the excess width in [Reserved replay](RESERVED_REPLAY.md).
There is no bound on overlap, no symmetry assumption on the
queried positions and no near-entropy hypothesis. The fraction
is tiny. The asymptotic conjecture remains open.

## 1. A local estimate

Fix a base defective set D. Of its g remaining goods choose
a uniform j-subset Y to add to D, with 0<j<g. Run any finite
adaptive OR tree on the resulting input. Let E be the sum
of reduced widths minus one on negative tests (ignore width
zero), and Z the number of tests containing at least two
defectives. For p=j/g, z>0 and

    a = -ln(1-(1-exp(-z))p^2),

with probability at least 1-eta,

    (z-a) Z >= a E - ln((g+1)/eta).                          (1)

Here ln is natural. Only the analysis knows D. The tree need
not identify Y. In particular its queries can use arbitrary
old positions even after a long run of positive answers.

Before conditioning on the total, take independent Bernoulli(p)
bits on the g positions. Stop if an answer has no branch.
Keep the public transcript and privately inspect bits as
follows, without giving the results to the strategy.

* At a proposed test, delete previously missed items. Skip
  the inspection if the test meets D. Otherwise while two
  previously uninspected live positions remain in the test,
  choose two by a fixed rule. Inspect the first. Inspect
  the second only if the first is defective.
* If both are defective, count one success and stop inspecting
  this test. Otherwise one new good has been inspected.
  Continue on the remaining uninspected positions.
* Take the true answer. Remember private inspections forever.
  Do not use private information to change the tree.

At every attempt, conditional on the past inspections and
answers, the two chosen bits are both defective with probability
at least p^2. Indeed after fixing inspected labels and earlier
misses the remaining restrictions are positive clauses. The
inspection policy is deterministic from the recorded data.
Setting both bits to one cannot decrease the probability
of satisfying these clauses under the product law. This
also applies partway through a query, before its answer.

For A attempts and B successes the product exp(a A-z B)
has expectation at most one by successive conditioning.
There are at most g attempts. A success uses a distinct
multi-defective test. Each failed attempt exposes exactly
one new good. At the end of a miss of reduced width w at
most one of its w items remains uninspected. Its w-1 other
items were exposed on failures, possibly at earlier tests.
Reduced misses are disjoint. Thus E<=A-B and B<=Z, giving

    a E - (z-a) Z <= a A - z B.

Conditioning on j costs at most g+1 since j is a binomial
mode. Markov proves (1). The same proof works with any
fixed lower bound for p in the definition of a. The ratio
a/(z-a) tends to p^2/(1-p^2) as z decreases to zero,
with a growing error allowance after division by z-a.

## 2. Consequence on the double-return path

Use the setting of [Paid misses](PAID_MISSES.md), d
defectives among 3d items, height at most 3d-S and S
sufficiently large. Write V=R+N+u and M=X+J there.
With the policy below, one path retains the conclusions
(1)-(2) of Reserved replay and additionally satisfies

    (1-10^(-22)) V >= S + M - O(log(d+2)).                   (2)

More precisely, besides the excess hits used in Paid misses,
there are at least 10^(-22) V - O(log(d+2)) additional
distinct hits with two or more defectives. This also applies
when the leftover misses are numerous and narrow. It does
not give the unit payment needed to cancel V.

### Spending part of the reserve before ordinary entry

Use the cut of Reserved replay with K actual defectives and
j0=floor(10^(-8) K). At a marked cut start the virtual
induction there with reserve j=j0. Keep its stopping rules,
using the **current** j in the corrected g<=j+9 guard.
The following change applies only to exterior tests in
the marked phase, after checking the stops.

Whenever the rule would take an exterior miss of width
at least two and fewer than floor(j0/4) conversions have
occurred, choose any two of the proposed items. Require
both actually defective and take the hit. Remove them as
virtual goods and actual defectives, reducing j by two.
Delete both names from exterior clauses, retaining even
those shortened clauses as requirements on the remaining
positions. Skip subsequent queries hitting a fixed defective
as usual. Do not count this step as a designation or an
assignment.

This is feasible. The virtual restriction that just these
two bits are good includes every word of the proposed
miss, so it keeps at least half the mass, including for
the free pair rule. No other item in the proposed test is
fixed. Every extension of the new virtual word by j
remaining additions satisfies the old positive requirements
and this actual hit. The virtual good count and reserve
drop equally, so no actual good is spent. Removed positions
are fixed defectives on the actual path and are never
used as missed padding. The new hit has two actual
defectives and its index was not previously charged.

Thus the ordinary one-test score comparison holds. The
remaining reserve is at least j0/2. The terminal losses
of Reserved replay with j0 as an upper bound are unchanged,
including the atom bound since binom(6K,j)<=binom(6K,j0).
The initial mass comparison takes place before conversions.
The rule introduces no new projection and leaves marked
labels untouched.

At the separate crossing stop, use j=j0 and go directly
to the ordinary mixture with all rows as positive clauses.
This virtual family exists since there are at most
.53 K+O(1) rows. No suffix score is needed there.

### Ordinary entry and lifting

At ordinary entry apply (1) conditional on each virtual
word D to the j additions of Reserved replay. Use eta=1/8,
z=1 and the common lower bound p0=10^(-10) for p, valid
for large K since g<=6K and j>=j0/2. With a defined using
p0 we have a>10^(-22). Hence Z>=10^(-22) E-O(log(d+2)).
The failure probability combines with the 1/4 and 1/8
allowances of Reserved replay by a union bound. Its replay
parameter (g-j)/(j+1) is now at most 12 times 10^8.
The width bound therefore still holds. Use E=Z=0 if
the small-goods stop occurs instead.

All these multi-defective hits lift. Their indices are
in the reduced tree and disjoint from prefix, assignment
and projection credits. When an untouched pair loses a
member during a terminal exchange, no query in the inner
path used either member. Any earlier fixed double still
has both witnesses. The exchange can remove a final miss
but no counted hit. Added suffixes and uncovered goods
contribute at most O(log(d+2)) under the terminal argument
of Reserved replay.

If the conversion quota is reached, its hits alone suffice.
Indeed after the cut at most 6K positions remain, and
V<=6K+O(log(d+2)) since prefix misses are in E0.
The quota exceeds 6K times 10^(-22) for large K. Otherwise
no marked-phase exterior miss of width at least two was
taken. Thus V<=E+O(log(d+2)), including at the separate
crossing stop. In either case the extra multi-hit count
follows. Adding it to Paid misses (4) and using (3) there
proves (2).

## 3. Limit

The local estimate can pay very little at low density.
For a fixed list of disjoint pair tests on a uniform j-of-g
sample, expected double and excess counts have ratio
j(j-1)/((g-j)(g-j-1)) when g-j>=2. This approaches
p^2/(1-p)^2 at fixed density, so a universal local payment
of order greater than p^2 as p tends to zero cannot follow
from the inspection model alone. This example concerns
a test sequence, not a complete identifying strategy.

Run python -B -m unittest test_reserve_inspection. The
finite tests do not verify the general lifting argument.
