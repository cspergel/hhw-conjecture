# An adaptive prefix with only terminal losses

Unreviewed research draft with AI assistance. The prefix below has
no exceptional query count. It uses one price for **all** triples,
including isolated ones. This trades the running loss in
[Short ends](SHORT_ENDS.md) for an isolated-triple count at the
stopping time. It does not bound that count sublinearly.

## Statement

Assume the pair and cycle contractions, conditional mean, packet,
layer and network estimates used in [Zero cycles](ZERO_CYCLES.md)
and [Short ends](SHORT_ENDS.md). For 2d<n<=3d and a correct adaptive
tree of height T<=n there is a feasible prefix with

    T >= n - .023 I - .052 S - O(sqrt(n)).

Here I counts isolated triples at the stop. S counts one-edge
outside arms on triples whose three positions are ports of three
distinct paths. Both counts are measured before terminal graph
changes. Each of the S arms has one endpoint in such a triple
and the other endpoint in no other clause.

In particular the bound for this policy depends only on the final
state. No price is owed merely because an isolated triple was
created and then removed. There is a sharper state-dependent
inequality in section 4.

## 1. Inventory

Use [Open paths](OPEN_PATHS.md) with no return or cycle premiums.
Active clauses have size two, three or four. Each position occurs
at most twice. Pair clauses form paths and separate cycles, with
path ends either outside or attached to triples. A four-set has
no pair incidence. Direct large-clause overlaps are allowed. Book
a free one-edge path immediately. A booking reserves a defective,
leaves a virtual free slot and records one future test. Use the
usual forced skips and pending redemptions before any rule below.

Let B=-log2((1+sqrt(5))/4), U=1-B, a=3-2B and r=1/2-B.
Thus a=2+2r, 3r<2B and r<B. Every clause has high and low prices
(1,1), with just two modifications.

* Add r to the high price per outside end.
* Some pair clauses can be light, with low price zero. They must
  be pairwise disjoint. No large clause is ever light.

The sum H-L is at most the slot count since the light pairs are
disjoint and r<1/2. Deleting a light pair loses no low credit.
All created pairs are ordinary unless explicitly marked. In
particular no mark must change merely because a triple becomes
isolated or gains a neighbor.

Use the smoothing maximum of [Smooth inventory](SMOOTH_INVENTORY.md)
section 2 with J=sqrt(n). At the old maximizing z the excess is
z times high plus (1-z) times low, where the two excesses are

    a D + B G - P - 1 + change in H,
      D +   G - P - 1 + change in L.

D counts fixed or reserved defectives, G new goods, P bookings.
An automatic booking in place of a free isolated edge costs a-1
at high, exactly its old price 1+2r, and zero at low. Thus one
can check moves before automatic booking. At z=0 fix one queried
item defective and delete its incident clauses. This does not
increase L and consumes no goods. Otherwise put s=(1-z)/z.

## 2. Shared positions

Fix a tested degree-two position defective whenever this pays.
The high excess is at most -2B plus r per new outside end. Low
excess is nonpositive. Two incident pairs expose at most two
ends. A pair and triple expose at most three. A four-set exposes
none of its own. Two incident triples pay unless **all four**
remaining positions are ports. Multiple overlaps can only lower
the exposure bound.

When all tested shared positions are unpaid, each is a direct
intersection of two such triples. For a chosen shared x, strengthen
one of its triples to the pair of its other positions. They are
ports, so there is no new outside end. The substitution costs
nothing even if two paths join, a return forms or a cycle closes.
The other triple retains x privately. Two different unpaid shared
positions cannot share a triple since its other items would have to
be ports. If there are at least two, prepare any two of them and
require their tested pair. Each retains the other triple incidence.
The new pair costs one at both endpoints and proves a hit, ignoring
all padding. The two substitutions can be simultaneous because
they retain all positions except their respective tested labels.
For exactly one such x, prepare it and continue with the nonshared
rules. No new test has been charged for preparation.

## 3. Nonshared positions

Only private large-clause positions, outside ends and free items
remain in the test. A four-set can always be strengthened to a
triple retaining up to three specified items with zero change in
price. It has no port before strengthening. In particular a direct
neighbor that loses contact needs no recoloring.

* At width at least three require a triple on any three tested
  positions. This costs one and can only reduce the end count.
  Even three free positions are allowed.
* Miss a free singleton. Miss a private four-set singleton and
  shorten the clause. Miss a private triple singleton and replace
  the triple by its remaining pair, first shortening any adjacent
  four-sets that need to accept a port. Retain both needed
  positions if they meet the same four-set. This exposes at most
  two ends. High excess is at most B-1+2r=-B and low at most zero.
* For an outside singleton miss and fix its neighbor defective.
  This removes two clauses since isolated pairs were booked.
  At least one removed clause is ordinary by disjointness. This
  covers D+G-1=1 at low. At most two new outside ends appear and
  one disappears, so high excess is at most -B+r.
* At width two with both positions in one large clause book the
  pair and drop the clause. At most one end appears. High excess
  is at most a-3+r<0, low nonpositive.
* At width two with no free position add the tested pair, first
  shortening any touched four-sets to retain the contacts. The
  pair creates no outside end. With one outside end and one free
  item simply extend the path.
* For two free items book or miss both. The excesses divided by z
  are 2r-s and s-2r. For one private four-set item and one free
  partner, fix the former defective or miss both and shorten the
  four-set. The same two bounds apply.
* For one private triple item and one free partner, book the other
  two triple positions on a miss if the triple is isolated. This
  costs a+2B-3=0 at high and 1+2-1-1-1=0 at low. This equality
  is exactly where retaining the unit low price matters.
* Otherwise, for that mixed pair, a miss shortens the triple to
  its other two positions, after any necessary four-set reductions.
  Since the triple was nonisolated and the tested position private,
  at most one other position was private. There is at most one
  new end. The high excess is at most 2B-1+r=-r and low at most
  one. A hit can add the tested pair **light** since neither item
  already lies in a pair. This gives high excess r and low -1.
  Choose between s-r and r-s. There is no exception for a former
  white triple or for an adjacent light pair.

Thus all real moves have nonpositive excess at the old weight.
Each changes boundedly many incidences, slots and prices. As in
Smooth inventory section 2, reoptimization over at most n tests
costs O(sqrt(n)). The initial potential is zero. If t is the depth
already spent plus outstanding bookings, l the remaining slot
count including virtual slots and k the residual defective count,

    t+l >= n+V-O(sqrt(n)),
    V = L + max_{0<=z<=1} [z D0 - J z^2/2],
    D0 = U(l-3k) + H-L.

The slope bound protects the supply of goods. Use the modified
stopping mean of Zero cycles, including the mean 1.270715 per
isolated triple. Bounded edits still change this mean by a bounded
amount. In particular isolated triples can appear and disappear
but only in bounded numbers per step. The same constant-gap
stopping and upward-closure argument applies.

## 4. Terminal comparison and a retained surplus

Use the Short ends comparison with the same actual graph at the
stop. It depends on the configuration, not on how each triple was
created. Nonisolated triples need only unit high price in its
proof. For isolated triples the earlier packet estimate permits
price 1.023, so charge .023 I once here. Indeed for mu=1.270715,
(1-3B)(mu-1)<.023. Together with contraction of pending pairs,
the terminal bound is

    T >= t + l - U(l-3k) - H - .023 I - .052 S - O(sqrt(n)).

Using both endpoints of the maximum for V yields the stronger

    T >= n + max(0,-D0) - .023 I - .052 S - O(sqrt(n)).

In particular when D0 is sufficiently negative, the remaining
defect is already covered. In general D0 can be positive.

## 5. A two-sided reserve and a dense opening

For a stronger version extend the **same affine prices** to
0<=z<=1.005 in V. This is extrapolation, so for z>1 a negative
low excess can hurt. Check automatic bookings as part of the move.

* Use the shared hit whenever it can expose at most three ends.
  Its high excess is at most 3r-2B<=-.02875, and low is at
  least -5. Indeed the two incident clauses and at most three
  newly free edges can be removed. A new booking has D=P=1,
  so only the low clause deletion matters. Thus even
  1.005(3r-2B)+.005(5)<0. If a hit would expose four ends,
  use the two-triple preparation. The new pair is ordinary
  and replaces an ordinary triple at equal prices. Joining
  its two arms cannot create a free single edge.
* Every singleton rule has high excess at most -B+r. The
  private triple miss can book just its replacement edge and
  the outside miss can release at most two free edges in
  addition to its two deleted clauses. Low excess is at least
  -4. Booking two private items of one clause has high excess
  at most a-3+r and low at least -3, including a possible
  extra booking across the third position.
* For free pairs or a private large-clause item with a free
  partner always miss both. The isolated-triple case is zero
  at both prices. Otherwise the low excess is nonnegative and
  high nonpositive. All remaining joins and triple additions
  have low excess zero and high nonpositive.

Thus the extended maximum obeys the same estimate. Using both
0 and 1.005 at the stop replaces max(0,-D0) by
max(-D0,.005 D0), up to O(sqrt(n)). This is a different policy.

One may also start with the dense opening in
[No opening](NO_OPENING.md) section 2. Here is why this adds
a reserve. Assume a saving tree T<=n-2, since otherwise no
lower bound argument is needed. While 3k>l, miss free singletons
and book a pair on larger queries after skips and redemptions.
Stop this opening on first reaching 3k<=l. If Y pairs were booked
and F singleton misses taken, then k=d-Y, l=n-Y-F, and

    t >= 2Y+F,    3k-l=3d-n+F-2Y.

The dense-case argument there precludes reaching l=2k because
pair contraction followed by individual optimality would give
T>=t+2k-1>=n+Y-1. At exit -1<=3k-l<=0. The remaining count is
linear, since T>=t and 4Y<=T+3d-n+1<=3d+1. Thus the opening
leaves a linear initial gap and starts smoothing at V=O(1)
with t+l>=n+Y. For n=3d the opening is empty.

Combining both refinements gives this necessary condition on
the selected prefix of any saving tree:

    n-T + (3d-n+F)/2 + max(-D0,.005 D0)
       <= .023 I + .052 S + O(sqrt(n)).

It would suffice to bound the right side by the two reserve
terms plus o(n). No such estimate is proved here.

Run `python -B -m unittest test_terminal_only test_short_ends`.
The finite tests check local arithmetic and incidence changes.
They do not verify the cited asymptotic lemmas.
