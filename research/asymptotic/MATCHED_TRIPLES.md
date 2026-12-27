# Matching private triple contacts

Unreviewed research draft with AI assistance. This modifies the path in
[Pair reduction](PAIR_REDUCTION.md). Subject to the same terminal and
mean lemmas, for 2d < n <= 3d and a correct tree of depth T <= n we get

    T >= n - .435 sum_{i in R} z_i - O(sqrt(n)).

R contains only two-item tests of the geometry in Pair reduction. A
second kind of charge now falls on an earlier test. In particular, a
pair joining private positions of different unmatched triples at
z >= 20/21 costs nothing unless the link it creates is later deleted
in one of three specified ways. No sublinear bound on R is proved.

## Inventory and normalization

Use the previous rules for forced tests, bookings, virtual slots, the
maximizer z and white marks. Reduce the white high price to 1.023.
Write e=.023, a=3-2B, delta=1-2B. The excesses before inventory changes
are aD+BG-P-1 and D+G-P-1. In particular a fixed hit starts at
(1+delta,0) and a booking at (delta,-1). Subtracting a black clause
then gives (delta,-1) and (delta-1,-2), respectively.

Allow a matching on triple occurrences of either color. Each link is
an additional positive two-item clause of price (1,1), using a distinct
private item from each triple at creation. Call these items ports.
Each port now occurs exactly twice. Links are live constraints, with
no reservation. All items still have degree at most two. Matched
triples may meet directly on other items. Keep white marks, and mark
newly isolated triples white after every operation, counting links as
neighbors. White triples remain disjoint.

At z>0 use the old rules except as detailed below. In particular new
large clauses may meet matched triples at private items. They never
use a port because shared hits have priority. At z=0 use a shared hit
if available, otherwise fix a queried item and clear its link as below
if it belongs to a matched triple. These actions have nonpositive low
excess and use no goods.

## Deletion rules

A fixed defective deletes all its incident clauses. When deleting a
matched triple without satisfying its link, fix the opposite port
defective, deleting the link and the opposite triple. If both triples
were deleted together by one nonport hit, instead book their now
isolated link. No cleanup cascades since each port occurs only in its
triple and link. A surviving endpoint of a deleted link is unmatched.

Here are upper bounds on high excess including all recolorings. A
recoloring costs e and saves one at low. Every bound in this list has
nonpositive low excess.

* A port hit deletes its triple and link, exposing at most two direct
  neighbors and the opposite triple. It costs at most a-3+3e.
* A nonport shared hit deletes two large clauses. With no links it
  costs at most a-3+6e. With one matched triple it costs at most
  2a-5+6e (one other position, three in the neighbor and two opposite).
  With two triples matched together it costs 2a-5+2e or less by booking.
  With two distinct links it costs at most 3a-7+6e, possibly positive.
  At low the two links alone cover the last case's D-1=2.
* For a singleton private to a matched triple miss and fix its port.
  This costs at most a+B-3+2e, including possible isolation of the
  opposite triple. For an unmatched nonisolated triple miss and fix
  a shared item as before. If the neighbor is matched this costs at
  most 2a+B-5+4e, possibly positive. The two directly intersecting
  triples include a black one, and the link is black, covering D+G-1=2.
* On two private items of the same matched triple book the queried
  pair and fix the opposite port. This costs at most 2a-5+2e.
* Fixing a private item of a matched triple on any remaining pair
  costs at most 2a-4+3e, possibly positive. The deleted link pays
  D-1=1 at low. Only one other nonport position in that triple and
  two in its mate can expose neighbors.

All other paid moves in Pair reduction still work. In particular a
four-set shortened to a triple is unmatched. For three free items the
intervals overlap since 1+e < 3(1-B)/2. A miss and booking on an
isolated triple singleton has high excess B+delta-1-e < 0.

## Choosing and charging pairs

After the shared, same-clause, free-only and four-set-only rules
(including four-set with free), at least one item is private to a
triple. When both are private to distinct unmatched triples and
z >= 20/21, add their link. This pays at both endpoints. Otherwise
prefer fixing a private unmatched triple member if possible. Its high
excess is at most delta+2e < .435 and its low excess is nonpositive.
If no such member exists use the last deletion rule.

For positive actual excess put the following indices in R.

1. For an unmatched private hit put in the current pair test.
2. For the shared hit clearing two distinct links or the singleton
   clearing a neighbor's link put in one consumed link's creation.
   Each high bound is below .435 times 20/21.
3. For a matched private hit on a remaining pair put in both that
   test and the consumed link's creation. Here 2a-4+3e is below
   .435 times (1+20/21). Since the current z is at most one and
   the creation weight is at least 20/21, the two weights suffice.

No index is used twice. A creation never fixes an item and each link
is consumed at most once. Clipping negative excesses is harmless.
In fact |R| <= d since these three types of deletion fix at least
one, two and two new defectives respectively. The estimate needs much
more than this linear bound.

### An additional miss option

Before fixing a private triple member with a free item or a private
four-set item, if the triple and a direct neighbor are both black
and unmatched, miss the pair and
fix their shared item defective. This witnesses the shortened triple
and its neighbor. The low excess is zero before recoloring and the
high excess is a+2B-3=0. If a tested four-set survives, shorten it to
a triple, preserving every surviving intersection. At most four
neighbors and the shortened clause can need recoloring, counting
each once. Even when positive the charge is at most .115 times the
current z, or .092 with a free item.
For a black matched triple use its black link as neighbor instead,
fixing its port. This leaves the mate unmatched and exposes at most
one direct neighbor and that mate, plus any shortened four-set.
Count either positive case like type 1 above, with one new defective.
Prefer a neighbor minimizing exposures. This pays in full on a single
four-set with one attached triple. A white endpoint would lose a unit
of low credit, so this argument does not cover it uniformly.

## Terminal comparison

In the graph of direct intersections on unmatched large clauses alone,
cover the nonisolated vertices by stars as in Pair reduction. Of the
remaining unmatched clauses, attach each with a matched neighbor to
one such neighbor as a leaf. The rest are isolated. This partitions
clause occurrences into ordinary stars, linked units with leaves, and
isolates. Each linked unit has two central triples and their link.
There are at most two leaves per side since ports are occupied.

Use Harris association between groups. Inside each group keep just
the designated identifications and truncate each leaf to three items
including its designated attachment. Splitting other identifications
can only decrease success probability. Conditional on the remaining
bits, two clauses requiring the split bit succeed together with
probability p after identification versus p squared before it, and
if at most one requires it there is equality.

With q=1-p, f=1-q^2, g=1-q^3 put h(i)=g^i-q^2 f^i. Given a defective
port the side succeeds with probability g^i. Given a good port it
succeeds with probability h(i), subtracting failure of both nonports
while the leaves succeed. Thus the unit mass for i,j in {0,1,2} is

    p^2 g^(i+j) + pq [g^i h(j)+g^j h(i)] > 2^(-3-i-j).

The nine rational checks at p=.190983 suffice by monotonicity.
This pays one bit per clause even for white endpoints. For isolated
white triples the packet comparison still holds since

    (1-3B)(1.270715-1) < e.

The transfer in Pair reduction now applies unchanged. In detail,
H-L sums to at most l by white disjointness. Reoptimization still
costs O(1/sqrt(n)) per test. No action removes more than three slots
or deletes more than six clauses. In the mean comparison delete old
clauses first, remove freed slots and insert new clauses, always at
degree at most two. At most six triples become isolated and at most
four lose isolation. The same gap threshold 1000 suffices. Contract
bookings only, leaving links in the exterior for the layer estimate.
Evaluating the smoothed potential at one cancels the terminal linear
terms as before.

## What remains

In the two-copy example ending Pair reduction the high-weight query
now creates a link. Attempting to restore either triple on its old
shared item instead triggers a paid shared hit with one link. The old
renewal no longer works. But instead test the two remaining private
positions together, one from each matched triple. The single-link rule fixes one
position and the opposite port. Both four-sets survive. Reattach
both triples using fresh private labels and repeat. At z=1 each
round costs 2a-4=2 delta over its four tests.

For an explicit prefix use d=10000 m^2 and n=3d with positive integer
m. Start with one free singleton hit at z=0, two disjoint four-sets
and one triple on each as in Pair reduction. While z < 20/21 test
the two private x positions and replace just the triple that is
removed. This fixes one defective per iteration. With h hits fixing
one defective each, z=min(1,2(1-B)h/sqrt(n)), so fewer than 130m
iterations suffice. Then use 300 m^2 linked rounds as above. Each
adds two fixed defectives with no goods, bookings or white clauses,
so at least the last half run at z=1. In all there are at most ten
active positions and fewer than 2000 m^2 labels used. The assigned
mean is at most pn+10 and the remaining count exceeds d-800 m^2.
The gap stays above 1000. To witness the positive answers keep the
fixed defectives, make all active positions defective and pad on
unused positions. Each query could also miss before its answer,
since every active clause has an outside position and slack suffices.
This demonstrates a limitation of the rule only.

## Extension to parallel links

The preceding repeat can itself be blocked. Keep the matching of
triple occurrences but permit up to three parallel links per matched
pair. On two private items of mates at z >= 20/21 create another
link, with the same prices. All ports are distinct. This takes
priority over a private hit. No creation has positive excess.

Here are the complete changes to deletion. In the following table a
unit means the two mates and all their links. For a port hit fix
the queried port. For a singleton miss in a multiply linked triple
fix one of its ports. In either case fix an opposite port on a
second link, and book any third link. If instead a nonport hit
deletes just one triple in a double unit, fix an opposite port and
book the other link. If it deletes both, book both links. All these
bookings are disjoint after the indicated deletions. A triple with
two links has only one nonport and one with three has none. Thus
these cases exhaust new deletions, including hits chosen alongside
singleton misses. Use the additional miss option only with at most
one link on the tested triple.

The table gives D,G,P, total clauses deleted C, an exposure bound E
and how many earlier creations b to charge if necessary. The last
row also charges the current two-item query. For z=0 no charge is
needed. A shared hit below refers to a nonport, with the other
clause indicated.

| Action | D | G | P | C | E | b |
|---|---:|---:|---:|---:|---:|---:|
| Double port hit | 2 | 0 | 0 | 4 | 2 | 0 |
| Triple port hit | 3 | 0 | 1 | 5 | 0 | 1 |
| Double private singleton miss | 2 | 1 | 0 | 4 | 1 | 1 |
| Double shared with mate | 3 | 0 | 2 | 4 | 0 | 1 |
| Double shared with unmatched | 3 | 0 | 1 | 5 | 4 | 1 |
| Double shared with single unit | 4 | 0 | 1 | 7 | 4 | 2 |
| Double shared with other double | 5 | 0 | 2 | 8 | 2 | 3 |
| Unmatched singleton miss fixing shared item in double | 3 | 1 | 1 | 5 | 2 | 2 |
| Double private hit on remaining pair | 3 | 0 | 1 | 4 | 1 | 2 |

For example in the next to last row the tested triple can expose
one neighbor and the opposite triple one. In the last row only the
opposite triple can expose a neighbor. Each row loses at least
D+G-P-1 black links. Its high excess is at most
aD+BG-P-1-C+eE, bounded by .435 times b(20/21) plus .435 in
the last row only. Use distinct creations from the units deleted.
The index count is still at most D per consuming move. For the
gap argument allow eight clause deletions and five slots removed,
still well within the original threshold.

For a double unit there can be i,j in {0,1} leaves. Start by
requiring both links and all leaves. A failed center forces both
its ports good, their partners defective, and its nonport good.
The two center failures are disjoint under the links. Thus the mass is

    f^2 g^(i+j) - (pq)^2 q (f^i g^j + g^i f^j) > 2^(-4-i-j).

For three links there are no leaves and the mass is
f^3-2(pq)^3 > 1/32 by the same subtraction. All checks are at
the same rational lower bound on p.

### Surviving cross contacts

After the warmup above, create two separate single-link units, each
with its own two supporting four-sets. Query the remaining private
item of a triple from each of two different units. Whichever private
hit the rule chooses, it clears one unit at cost 2 delta at high.
Rebuild just that unit with fresh labels and its old supports.
The other unit is still available. This repeats for the same 300 m^2
rounds with at most twenty active positions and fewer than 2000 m^2
labels. The same gap and feasibility checks apply with pn+20.
Thus parallel links remove one obstruction while leaving linear
loss possible on a feasible prefix. No shallow completion is claimed.

Run `python -B -m unittest test_matched_triples`. The finite checks
cover probability formulas, local arithmetic and representative
deletions. They do not verify the cited asymptotic lemmas.
