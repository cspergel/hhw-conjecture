# Crossings of pending paths

Unreviewed AI-assisted mathematical research draft. This replaces
parameters in [Crossing several pending components](CROSS_ARMS.md).
Use the height comparison and initial mean of [Pending](PENDING.md).
This is a local certificate. It gives no new unconditional density
bound.

## 1. What the table covers

A path P_m means m positive pairs forming an ordinary path on
m+1 positions, with 2 <= m <= 27. Pending components are disjoint
and have no exterior clauses. An unassigned free position has no
clause. An assigned position is part of the hidden list in Pending.
Strip known goods and skip forced tests as there.

1. Any query confined to paths and free positions and touching a
   path has a paid response. The only components it needs to keep
   pending are paths in the same range. Clear any resulting triangle
   immediately by the reduction in Pending. Previously unassigned
   positions can become assigned.
2. For a query touching two different paths, even arbitrary
   additional positions can be ignored if one of the two paths has
   at least three edges. A positive restriction on a subset suffices.
3. For any query confined to pending components of the revised
   table and free positions that touches a path with at least three
   edges, the only allowances needed are in section 4. All are
   exact two-position tests. For P_3 and for m >= 9, every contact
   with another pending component admits a subset hit, so arbitrary
   extra positions are harmless in those crossings.

These claims concern a response to each available query, selected
afresh after each restriction. The path statement can be iterated
through arbitrary interleaving with assigned-only observations.
It does not cover general queries mixing paths and assigned data.
In particular, discharging a path can supply such data. The
closure in claim 1 concerns the remaining pending components only.

## 2. Parameters and costs

Use p=(3-sqrt(5))/4, q=1-p, a=-log2 p and B=-log2 q. A component
of v positions has target M, price H and debt a M + B(v-M) - H.
Replace the following rows of Cross arms and Pending from the start.
Leave all other rows unchanged. Masks use the least significant bit
for the first position.

| State | M | H | Premature assignment allowance |
|---|---:|---:|---:|
| A = (7,9) | 1.761 | 2 | .042 |
| A_3 = (7,9,24,48) | 3.070 | 4 | .070 |
| P_2 = (3,6) | 1.680 | 2.164 | .118 |
| FORK = (5,38,56) | 2.550 | 2.942 | .038 |
| W = (5,22,24) | 2.440 | 3.279 | .046 |

W is new. A miss on mask 8 in FORK leaves (5,38,48).
Compress the surviving labels to get W. The same applies if
additional free positions in that test miss. Holding W gives
an alternative to immediate assignment. The two-path state
TWO has the sum of two P_2 rows and splits immediately.

There is a tradeoff. Early assignment of P_2 previously cost at
most .069 in Cross arms. Here the allowance is .118. Early
assignment of A rises from .038 to .042 and FORK from .025 to
.038. Use one consistent table throughout. In particular one
cannot switch prices for an already pending component at no cost.

## 3. Joining two short paths

The difficult test selects one endpoint in each of two P_2
components, with no extra positions. On a hit the new edge joins
the paths to P_5. Keep that path with mean 3.630 and price 5.288.
On a miss the two endpoints are good, both neighbors defective,
and the remaining two positions are free. Assign those last
positions with weights proportional to p^w q^(2-w) t^w per
word of weight w, t=.943874.

The target is 3.360. The low option has weight L=2+2pt/(q+pt),
about 2.36443. Use it with probability (3.630-3.360)/(3.630-L),
and use the hit otherwise. Each restriction separately gives a
height lower bound. The public random mixture averages them to
match the old mean. With the linear weight terms canceled in
expectation, the gains used for the two options are

    miss   4.328 + 1 - 2a - 2B + 2 log2(q+pt) - (L-2) log2 t
    hit    4.328 + 1 - 5.288.

The weighted gain exceeds .018. The proof does not assume
either option individually has nonnegative gain.

Check also the two narrow A,A moves of Cross arms at target
3.522. For the two-side test retain TWO on a miss and assign
the hit at tilt 1.278247. Gain exceeds .0014. For side with
root keep U=(7,9,112,144,130) on a hit. On the miss fix one
defective and two goods, assigning the remaining five positions
at tilt .840896 with counts (0,1,5,8,5,1). Gain exceeds .0009.
The latter miss does not retain a path in this calculation.

## 4. The finite crossing argument

For each selected position first try a paid positive restriction
using just that position in its component. Pending already checks
this for every internal path vertex for m >= 7, and for every
internal arm vertex and the triple center for arm lengths >= 6.
For shorter components check all singleton masks. A position
without this payment remains a candidate. Reverse paths and
exchange the two symmetric sides of a long arm as needed.

For two candidates in distinct components the private hit count
by weight is the convolution of the two total counts minus the
convolution of the two counts with the chosen positions good.
Assign the hit at a mixture of two tilts matching the combined
mean. Check this for every pair of path lengths except (2,2),
including all remaining vertex types. For (2,2), if a center
is selected it already pays. Otherwise two endpoints of one
path and one of the other, one endpoint each with a free item,
or one endpoint each in three paths admit private hits. This
leaves exactly the test in section 3. To verify closure for
single-path contacts the short-path check restricts the allowed
successors to paths, no component, or an immediate triangle.
The long-path menu in Pending already has that property.

For crossings of P_m, m >= 3, with a different kind of component,
the following are sufficient charges in thousandths of a test.
Only a path endpoint and one position of the named component
can require these allowances. Here A_m denotes the arm of
Pending, and A means A_1.

| Path | A | W | U | FORK | BOW | LONG |
|---|---:|---:|---:|---:|---:|---:|
| P_4 | 14 | 72 | 38 | 50 | 5 | 12 |
| P_5 | 0 | 26 | 0 | 0 | 0 | 0 |
| P_6 | 0 | 24 | 0 | 0 | 0 | 0 |
| P_7 | 0 | 4 | 0 | 0 | 0 | 0 |

Other lengths and all other arms need zero. For m=4 through 8,
enumerate any pair that fails the private convolution check.
Use the full two-answer menu for that pair. Check the private
hit again with one free item or a larger mask on either component.
For a third component either a chosen pair already pays privately
or both partners of the chosen path position are on its failed
list. Enumerate all such triples, including repeated component
types, and take a private hit. Further positions can be ignored.
TWO is always treated as two paths, and triangles are cleared
before the next test.

## 5. Earlier four-type calculation

For tests confined to S=A_0, A, P=P_2, U and free positions,
the earlier coverage proof works with the following replacement
bounds, again in thousandths. Unlisted pairs need zero.

| Pair | No free item | One free item |
|---|---:|---:|
| S,U | 19 | 0 |
| A,P | 58 | 0 |
| A,U | 46 | 23 |
| P,U | 18 | 0 |
| U,U | 34 | 50 |

No pair allowance is needed with a larger local mask or two
free items. For A,P only a side with an endpoint can require
the allowance. The three-component exceptions in Cross arms
now cost at most 5, 0 and 64 respectively for A, P and U as
third component. This still leaves potentially linear losses.
The new W and other components outside these four types are
covered by section 4 only when a qualifying path is present,
or by the applicable single-component rules.

## 6. Verification

Run python -B -m unittest test_path_crossings test_cross_arms test_pending.
The first module uses isolated instances of the earlier tests.
It checks the three displayed moves at fixed rational tilts,
rechecks the original menus and runs the new crossing checks.
Floating point proposes other witnesses. Acceptance uses the
fractional bracketing and signed cross products of Pending.

The largest path with arm computation involves 28+59=87 positions.
The same error bounds suffice. At p within 10^-19 of the proxy,
each monomial changes relatively by less than 10^-16 since
87 times 10^-19 divided by .19 is below 5 times 10^-17.
The same relative bound holds for nonnegative sums. Normalizing
therefore changes any mean by less than 10^-12. With the original
logarithm bounds, coordinate errors below 10^-11 still suffice
for the checked gaps (mean differences at most 87 and absolute
scores below 500). No limiting path lengths are extrapolated.

All targets are interior, and the fixed-count cutoff and
bounded-increment argument of Pending apply with the revised
charges. The tests verify the finite inequalities. They do not
verify the earlier analytic dependencies or bound the frequency
of mixed tests with assigned positions.
