# Which cuts can leave an unpaid short arm?

Unreviewed AI-assisted research draft. This changes the prefix of
[Exposed arms](EXPOSED_ARMS.md), retaining its dependencies and its
smoothing range [0,1.001]. It does not prove a sublinear total loss.

Replace .045 E in the terminal comparisons by the following sum over
surviving marked ordinary short arms counted by Short ends. An arm
must have been exposed with old maximizing weight z>.96. Write x for
the tested shared label, f for the free partner, xbc for the triple,
xy for its incident pair and yw for the next pair.

* Either w has another pair incidence, or w is b or c (a return).
  A two-edge link to another triple cannot create a debt.
* Only the arms at b and c can be marked. Neither of their old pair
  incidences may be light. Let j count newly short ordinary arms
  there before automatic bookings. For ordinary xy charge .027
  if j=1 and .039 each if j=2. For light xy charge .013 each
  if j=2 and zero otherwise.

The charge per survivor uses j at creation, even when another mark
has since disappeared. The maximum total new charge per test is
.078. As before erase a mark as soon as the edge ceases to be an
ordinary short arm. Count it at the stop only if the triple there
has three ports of distinct paths. Prefixes can change, so the
improvement in prices is not a comparison of two particular trees'
selected states.

## 1. A second response at the shared test

Use the Exposed arms menu until its sole marking rule would apply.
Thus b and c both have pair incidences, y has a second pair and
x+f is exactly the query. If w is outside or in a different triple,
try the following miss. Set x,f good, y defective, delete xy,yw and
replace xbc by bc. The pair bc implies the old triple. Both retained
labels still have two incidences. Neither w nor any other position
gains an outside end. A cycle, including a parallel pair, is allowed.

If both deleted edges are ordinary, use ordinary bc. If one is
light, use light bc provided neither old pair at b,c is light.
The light edges then remain disjoint and the new light edge has
no triple contact. The low excess is zero in both cases, since
the low price drops by two. The high excess is at most

    a + 2B - 1 - 2 = 0.

Indeed no new premium arises. There is no booking. In the remaining
case one deleted edge and at least one pair at b,c are light.
Instead take the direct hit. On deletion at least one light
incidence payment disappears at b or c. If xy is light, one also
disappears at x, enough for both possible new ordinary premiums
at y and the remaining port. If yw is light it cannot need a
new ordinary premium at y. Thus the high excess is at most
3r-2B < -.02875 (using B>.30575), even at full prices.
At low it is nonpositive and at least -5 including bookings.

## 2. Other endpoints

If w has another pair or w is b or c, take the original direct
hit. The y end cannot be short since across yw there is a pair
or a released port. A return may book yw. There are at most two
new ordinary short arms. Each old light incidence removed at x,b,c
saves .052. In particular a light incidence at b or c suffices
to pay all remaining new ordinary premiums in this case.

With no such saving at b,c, subtract the stated charges from the
usual .052 high premiums when z>.96. For j=1 the net extra premium
is at most .025 after savings, and for j=2 at most .026. If one
ordinary short arm is created, at most one booking is possible
since only two other ends are exposed. Hence low excess is at
least -3. With two such arms there is no booking and low excess
is at least -2. The high margins exceed .00375 and .00275,
respectively, enough even at z=1.001. With no new premium the
old bound -5 suffices.

For z<=.96 use the full premiums. When xy is ordinary the worst
weighted excess on [0,.96] is bounded above by the maximum of
-2 and

    .96 (.104 - .02875) - .04 * 2 < 0.

When xy is light, use -1 at low and .052-.02875 at high instead.
In particular there is no need to leave marks in this interval.

## 3. Transfer and checks

All other prefix estimates use only an upper bound of .052 for
the premium of a newly short ordinary edge, nonnegativity of old
premiums and the unchanged light incidence price. For example
attaching an outside end saves at least r-.052 and a deletion
which turns a short arm into a free edge erases its premium.
The slope and bounded change conditions are unchanged. Use the
chosen terminal law with its own stopping mean. The new aggregate
loss is precisely the missing premium on the surviving counted
arms. This works also with the comparison of Later reuse,
without altering its separate charge for activations.

Run python -B -m unittest test_deep_cut test_exposed_arms.
The new check recomputes the prices, including automatic bookings,
on labeled local cases with each light coloring and both rational
bounds on B. It includes two-edge returns and bc already an edge.
It is a local regression test. The structural proof above handles
arbitrary continuations of the incidence graph.
