# Paying the exposed arms when a triple gains its third port

Unreviewed AI-assisted research draft. This changes the prefix.
It removes the exposed-arm term from [Deep cut](DEEP_CUT.md)
and both subsequent terminal comparisons. It does not control
all contacts with isolated triples.

## 1. Result

Subject to the prefix, layer, network and comparison lemmas used
in [Shared budget](SHARED_BUDGET.md), the necessary inequality
for a saving tree becomes

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S
        + E[.012 J + .078 K + .007 L]
        <= E[.0192 N + .0175 X] + O(sqrt(n)).

With the alternative [Pending](PENDING.md) comparison the bound is

    n-T + (3d-n+F)/2 + max(-D0,.001 D0) + S
        <= E[sum of discharge charges] + O(sqrt(n)).

Each inequality uses its own policy. There is extra terminal
credit in section 6 below. N,X count difficult first contacts
in the first comparison and have no role in the second.

## 2. New price

Use Exposed arms without any discounts or marks. Write
e=.052, B=-log2((1+sqrt(5))/4), r=1/2-B, R=r+e, a=3-2B.
Keep the .052 light incidence premiums at triples and the
.052 ordinary short-arm premiums. Add h=.080 at high only
for each **full triple**, one whose three positions all
belong to pairs. Count these even with returning paths.
Make no change to the low prices or the stopping mean.
Use this new H in D0=U(l-3k)+H-L, U=1-B.

The slope H-L is at most l. Charge each slot at most .5 for
light membership, e for a light port, h/3 for full membership
and R for an outside end including a possible ordinary short
premium. These bounds sum to less than one. Every move below
changes boundedly many contributions.

As in Terminal only, write high and low excesses at a real move as

    a D + B G - P - 1 + change in H,
      D +   G - P - 1 + change in L.

D,G,P are defectives, goods and bookings. A free isolated
pair automatically books without increasing either excess.
A new pair in place of a triple is ordinary unless specified.
Light pairs must be disjoint. We need nonpositive weighted
excess with weights z and 1-z at the old optimizer. For
0<z<=1 put s=(1-z)/z and divide through by z. At z=0
the low-only rule of Terminal only is available.

## 3. Nonshared queries other than two private triples

As before, a width-one or width-two query involving a private
four-set slot can first shorten the four-set to a triple
retaining the tested slots. A four-set has no ports. When a
miss would create a pair incident to another four-set, first
shorten that four-set retaining the needed contacts. At most
two such contacts are needed in the cases below.

At width at least three require a triple on any three tested
positions. Creating a full triple this way uses three outside
ends, saving at least 3(r-e)>h. Partial attachments still
save at least r-e each. A free singleton or free pair uses
the old menu. Miss a private triple singleton and replace
its triple by a pair. Even allowing two newly full neighbors
and two ends simultaneously gives high excess at most

    B-1+2R+2h < -.041.

The low excess is nonpositive. For an outside singleton the
usual miss and forced neighbor remove clauses, so no new
full triple occurs. The old high bound -B-r+2R applies.
For two private labels of the same triple book their pair
and delete the triple. Only the third item can expose an end,
and no triple becomes full. Joining two outside ends or
extending one to a free item cannot increase the premiums.
An ordinary pair from an outside end to a private triple
saves at least r and creates at most one full triple.

Consider a private triple slot with a free partner. On the
isolated triple use the exact old miss and booking. Otherwise
the hit with a light tested pair costs at most

    R + h [both other positions are ports] - s.

On a miss both tested slots are good and the triple becomes
a pair on its remaining two labels. An occupied label here
is one also in another clause.

* Two occupied, both ports. The ordinary replacement costs
  at most s-2r. The ranges overlap since R+h<2r.
* Two occupied, exactly one port. There can be one newly
  full neighbor. The ordinary replacement costs at most
  s-2r+h and the hit costs at most R-s.
* Two occupied and neither a port. Use a light replacement,
  disjoint from old light pairs. The low excess is zero.
  High excess is at most -2r+2e+2h<0.
* One occupied, on a light pair. The ordinary replacement
  loses a light incidence and creates a new outside end
  facing a pair. Its bound is s-2r+r-e=s-R. The hit costs
  at most R-s.
* One occupied, with no light pair there. Use a light
  replacement. Its low excess is zero and high excess is
  at most -2r+R+h<0.

The first case is also available when both positions share
one and the same pair. Parallel edges and cycles are allowed.

## 4. Financing a third port

The important change concerns a query on private labels of
two distinct triples. Unless one triple would become full,
use the ordinary tested pair, costing just one at each price.
Otherwise call one such triple T. Both its remaining positions
are ports. A hit adding the tested **light** pair costs at most

    2e + h times the number of newly full triples - s,

where 2e is added just once. Both tested labels are clear
of old pairs. The other option misses both tested items
and replaces each triple by its remaining pair. On the T
side this creates neither an end nor another full neighbor.
Always use an ordinary replacement there.

Classify the other triple V by its remaining labels.

* Neither occupied. Book that side's isolated pair. Both
  excesses are at most zero since a+2B=3 and deleting V
  pays the extra low unit.
* One occupied, without a light pair there. Use a light
  pair on the V side. Low excess is zero and high is at
  most -2r+R+h<0.
* One occupied on a light pair. Use ordinary on V. As in
  section 3 this costs at most s-R. The hit costs at most
  2e+h-s, since V would not become full, and 2e+h<R.
* Two occupied, both ports. The ordinary replacements cost
  at most s-2r. The hit costs at most 2e+2h-s<2r-s.
* Two occupied, at least one not a port. The ordinary
  replacements can create at most two newly full neighbors.
  They cost at most s-2r+2h. The hit costs at most 2e+h-s.
  These suffice since 2e+3h<2r.

All positions retained from T already have a pair incidence,
so none can belong to V or a four-set. The V side is therefore
the only side which might need a four-set reduction. A newly
light edge cannot intersect an old light edge in the cases
where it is used. No cost was assumed for suppressing the
old tested triples beyond the explicit replacement charges.

## 5. Shared positions

Use the direct hit when it exposes at most two ends before
booking. Deletion never creates a full triple. Otherwise the
classification of Exposed arms applies. Each remaining shared
candidate belongs either to two triples with at least three
other ports between them, or to a full triple and a pair
leading to another pair. Call these types I and II.

Select at most three shared candidates, all if there are
fewer. Two in a common triple permit replacing that triple
by their tested ordinary pair, ignoring other padding.
Even allowing one new end and two newly full triples gives
high excess at most R+2h-1 and low at most -1. A common
pair is a forced test.

In the other cases prepare each selected candidate by replacing
a triple there by the ordinary pair of its two other ports.
The removed triples are distinct. The retained positions
remain doubly incident and form no new triple contacts. A type
I candidate is now private in its other triple. A type II
candidate has just its old pair. Its full triple has released
h, but it may temporarily be an outside end.

* Width at least three. Use a tested triple **including every
  prepared label**, filling with nonshared positions as needed.
  Any temporary type II outside charge disappears, and its
  new light incidence, if any, was paid by the original one.
  If a full triple is created, one type II release suffices,
  or all three ends were genuinely outside before preparation.
* Width two without a type II candidate. Use sections 3 and 4
  on the private labels after preparation. Preparation in this
  case did not increase a price. At width one do likewise.
* Width two with type II and a nonfree partner. Join them by
  the tested ordinary pair. The temporary outside cost vanishes.
  At most one new full triple arises, paid by the type II
  release. This includes two prepared labels. Shorten a
  private four-set if necessary.
* A type II singleton misses, fixing its opposite neighbor
  defective and deleting two adjacent edges after preparation.
  At most one further end appears relative to the original
  inventory, so high excess is at most -B+R. Low excess is
  nonpositive by disjointness.

For type II with a free partner use xbc,xy,yw as in Deep cut.
If w is outside or in another triple take its section 1
response. The miss creates no new full triple and loses the
old one. When a light conflict calls for a hit the old bound
already pays the full ordinary short premiums.

Otherwise w is b or c, or has another pair. Undo preparation
and fix x defective. Across yw there is no new short arm,
including the case when yw is automatically booked. Only the
ends at b and c can need the extra .052. The released full
price therefore gives high excess at most

    3r+2e-2B-h < -.00475.

This estimate is enough without marking either arm.

## 6. Extrapolation and terminal gain

For 1<z<=1.001 choose the misses on mixed and free pairs
whenever the argument uses s to select between alternatives.
Their low excess is nonnegative and high nonpositive. In
particular the isolated-side case of section 4 has zero low
excess. No automatic booking beyond the stated isolated-side
bookings occurs on these replacements because retained
occupied labels stay doubly incident. The type II miss in
Deep cut has zero low excess. Joins and additions have zero
low excess unless using the common-triple shortcut. For
strict deletion bounds the earlier low floor -5 suffices,
except that the last display has margin just above .00475.
There the two clauses removed and at most three bookings
give low excess at least -5. If two ordinary short premiums
are actually needed, neither arm books and low is at least
-3. With at most one such premium there is another .052
of high margin. Hence the extrapolation is safe.

Use the unchanged smoothing, feasibility and stopping arguments.
At the terminal comparison every one-edge outside arm in
Short ends is fully funded, either directly or by a light
incidence. The h premiums have not been used by that comparison.
Thus both displayed bounds in section 1 may also include
**+.080 times the final number of full triples on the left**.
This is a terminal count, not a credit for every full triple
ever created. The low slope bound and all means refer to the
actual current clauses as before.

Run python -B -m unittest test_full_ports test_deep_cut
test_exposed_arms on one line. The local checks recompute
prices, projections and the overlap of the ranges on labeled
examples. They do not certify the global dependencies.
