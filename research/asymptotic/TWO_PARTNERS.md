# Reconsidering two untested partners together

Unreviewed AI-assisted research draft. This is an alternative
to [Distinct partners](DISTINCT_PARTNERS.md). The new rule
changes both waiting targets and both debts. It leaves one
type of three-label test in the loss term. The asymptotic
conjecture remains open.

## 1. Result

Under the same terminal hypotheses as Distinct partners,

    height >= H(Y) + I W
      + E[.0003 N + .28 D + P + .038 R - .242 C]
      - O(n^(2/3)).

The symbols are as there, with N counting attempts to open
a fresh triple against one unlinked assigned item, including
attempts that assign directly. Every waiting triple still
comes from a hit at x,y with one assigned partner y. These
partners are distinct. The only allowed C,R entries are:

* The singleton and pair cases of Distinct partners.
* **A companion b of x with two unlinked assigned items.**
  This is the only case left on three or more labels.
  Here b,c are the two members of the triple other than x.
  An unlinked label is not currently any group's partner.
  It can occur in arbitrary assigned clauses.

Even the triple test b,b',t on companions from two waiting
groups with unlinked padding t can now be paid. Reconsider
the values of both original partners y,y' as well as t.
Reconsideration is a change of private sampling law under
all earlier public constraints, not another group test.

As before count one C on each charged A and one R on each
charged F. The higher A charge is a tradeoff. This result
neither controls the counts nor asserts an improvement to
the numerical density bound.

## 2. New inventory

Use the odds z, divided masses and notation of Distinct
partners. In particular

    M=1+z, L=2+z, U=3+3z+z^2, V=M^2, T=2^W z^(mu-1).

Use (target,debt)=(1.35,2.828) for A and (1.42,1.444) for F.
Thus put

    A=2^2.828 z^.35, B=2^1.444 z^.42, C0=max(A,T).

Here A denotes the mass of the state with the same name.
A fresh triple still has mass T. In the earlier table use
C0 as an upper bound on input where either a fresh or an
active waiting group is allowed. For an actual change
from F to A the output still uses A. When silently
retiring a charged A, take probabilities .69,.27,.04
on weights one through three, uniform at each weight.
For F take its x defective and two independent .21 bits.
These give the stated targets and the .242,.038 bounds.

As in Three labels use an actual answer with prediction u
unless a subset of groups is processed leaving unresolved
extras. In that case use the silent and private hit modes
there with the same reference weights. The table and the
new cases use u>=1/2, except the opening and bare projected
joint rows which have no extras. Write a comparison row
as (I,J,K), requiring

    2u J + 2(1-u) K >= I.

Here I is the input mass, J the hit mass, K the missed
mass including any projection factor. The reference may
depend on z and the public query, never on the private
outside list. Rows for the same query must hold with a
common u at each z. The public convexification and block
reports are unchanged.

## 3. Opening with one unlinked partner

Allow that assigned partner to be redrawn. It has no
other pending group, so no other group masses change.
On a miss project the remaining isolated pair. On a hit
either introduce the waiting triple or assign directly.
Choose one rule publicly in the supporting calculation.
Here are its two simultaneous rows.

    (T, X, 0),     (M T, Y+z X, 2M).

For a waiting outcome use X=A,Y=B, and for direct
assignment X=U,Y=V. The first row is for a partner forced
positive by old constraints at the given outside list,
after cancellation of its z. Otherwise both values are
possible. The mass of a bit in the projected pair is M
and the projection adds one depth. Unlike the earlier
fixed split calculation, this rule need only preserve the
mean given the public past. Public randomization in the
convexification can include the choice of opening rule.
The numerical slack below pays the .0003 per attempt.

## 4. Two waiting groups

Test b,b',t as in section 1. Hold all assigned values
other than y,y',t fixed. The allowed patterns on these
three bits, before the total, are increasing. Varying
y and y' affects just the two participating groups,
which are assigned here in full. If 000 is allowed,
all eight patterns are allowed. Their total comparison
is a single row

    I = M (B+z A)^2,
    K = (V0+z L)^2,    V0=M,
    J = M (V+z U)^2 - K.

Indeed t must be zero for a miss and each b must be
good. At partner zero the missed group mass is M,
and at partner one it is L. This sum includes both
mixed patterns. Testing the two F groups in isolation
would lose their contribution from the mixed patterns.

Otherwise every pattern with t zero has at least one
positive partner. Bundle it with the same partners
and t one, cancelling their common partner weight.
The two possible rows are

    (M A^2, M U^2-L^2, L^2),
    (M A B, M U V-L M, L M).

Any leftover patterns have t one and require only
the hitting comparison. These bundles are disjoint
regardless of other positive clauses among the labels.
All these rows hold with the same prediction. This is
why two untested partners can be used at once.

## 5. Return at x with two unlinked labels

Redraw just the two padding labels. If both can be good,
the rows are

    (V A, V U-L, 2M),    (B, V, 0).

Indeed a miss fixes x good and leaves the positive
pair b,c isolated. The old opening requires y defective
on this branch and imposes nothing on b,c. Project as
usual. F has a forced hit, with the common padding
mass cancelled. If both padding bits cannot be good,
only the hitting comparison is required.

## 6. Coverage and verification

Use the order in Three labels and Distinct partners with
sections 3-5 above replacing the indicated operations.
Keep the unpadded fresh rule. For two fresh singles one
can still use J of Hidden triples. Keep all the structural
choices of the earlier rules, but use the new costs and
interval-dependent predictions throughout. In particular:

* The five general rows use C0,B as input bounds and U,V
  as full masses. A forced selection can only decrease
  the missed mass. For padding redraws take the same
  worst successor counts as in Three labels. On the grid
  A>=B, so additional untouched link changes still help.
* For a bare joint return use the two rows (C0,2V,1)
  and (B,2zM,1). A guaranteed hit on x and another member
  uses (C0,U-1,0) or (B,V,0) with u=1.
* The special linked cases of Distinct partners use
  A and B for groups whose state changes. Use C0 in
  place of an input-only active or fresh mass. On the
  .76 case of that draft the same simultaneous assignment
  on a miss is retained, but the prediction may change.
  A forced selection uses its separate hitting row.
* For two singles with an unlinked pad already covered
  because one is fresh or one is x, a missed selection
  requires at least one active or fresh group. Use the
  two rows with at least one C0 and also all hitting rows.
  These cover F,F when a selection is forced.

Run python -B -m unittest test_two_partners test_distinct_partners
test_three_labels. The new test generates the rows in
scenarios and intersects the linear prediction intervals
at both endpoints of each interval of Three labels. For
the opening, either rule must cover the whole interval.
All comparisons have endpoint factor 1.0009. Products
with C0 are maxima of positive sums of powers in input
denominators only. The other numerators have nonnegative
coefficients after expansion, with exponent width at
most six. Thus the same chord bound gives a factor at
least 1.0009/exp(36 ln(2)^2/(8*64^2)) before rounding
corrections. This exceeds 2^.0003. Powers use the Anchor
downward routine, and the upper endpoints for W and
(mu-1) log z in T. Replacing z,A,B by lower approximations
also in denominators costs less than 10^-12 relatively
by the power tolerance and positivity. Differences such
as U-L and the hit polynomial of section 4 are evaluated
with common approximations and remain positive sums upon
expansion. The tests also enumerate the increasing families
on three labels.

On the tails keep old assigned values. Use direct opening,
ordinary full assignments and u=.6 wherever applicable.
No outside pending group needs to be assigned on a miss
there. All full mass ratios are at least eight as in Three
labels, including the new targets and debts. The projections
on singleton misses replace L by 2M, an increase. Use the
same bare guaranteed hit and bare joint tail arguments
as before. When two groups can be fully assigned, use the
real test with u=.6 even if a guaranteed hit was possible.

No operation redraws more than three assigned items.
Distinct partners keep the number of affected groups
bounded. The two new means stay strictly inside the
respective feasible weight intervals. The public mean
argument therefore still gives O(n^(2/3)) error. These
finite checks do not certify the global entropy argument.
