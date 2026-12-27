# Reducing the loss to two-item queries at triples

Unreviewed research draft with AI assistance. This uses a different path
from [Smooth paths](SMOOTH_PATHS.md). It does not require the network
prices or the earlier padding reduction.

Subject to the isolated pair, packet, mean and layer lemmas used below,
for 2d < n <= 3d and any correct tree of height T <= n, there is a feasible
prefix with

    T >= n - .471 sum_{i in R} z_i - O(sqrt(n)).

Every i in R tests exactly two remaining items after deleting fixed goods.
Neither touches a pending pair or belongs to two active clauses. One is
private to a positive triple. The other is free or private to a *different*
clause. The answer fixes one new defective. These are restrictions on the
selected path. Bounding the weighted sum by o(n) is open.

## Inventory

Use [Smooth inventory](SMOOTH_INVENTORY.md) §§1–2 for pending pairs,
virtual slots l, residual count k, charged depth t, skips, and smoothing.
Allow arbitrary overlaps of triples and four-sets with each item in at most
two clauses. Count occurrences even if clauses become equal. A private
item belongs to exactly one clause. Two clauses are neighbors if they
intersect.

Mark some triples white. They must be pairwise disjoint. All isolated
triples are white. All other clauses are black unless already marked white.
Prices (H,L) are (1.041,0) for white and (1,1) for black. An isolated
four-set stays black. After every deletion make newly isolated black
triples white. At the high endpoint each such change costs .041 and at
the low endpoint it saves 1. A white triple that gains a neighbor keeps
its mark. Only isolated triples use the packet argument.

Write B = -log2((1+sqrt(5))/4), U = 1-B, delta = 1-2B. For z>0 set
s=(1-z)/z. As in Smooth inventory the excess divided by z is high plus
s times low. Before changes to the inventory the high and low excesses
for a real test are

    ((3-2B)D + B G - P - 1, D + G - P - 1),

where D includes reservations, G counts new goods and P counts new
bookings. Add the changes in H and L. Thus a fixed hit starts at
(1+delta,0) and a booking at (delta,-1). At z=0 simply fix a queried
member defective, deleting incident clauses. This cannot increase L.
Apply skips and pending redemptions first throughout.

## Paid choices

1. At a tested shared position fix it defective. Removing two clauses
   exposes at most six newly isolated triples. High excess is at most
   1+delta-2+6(.041)<0 and low is nonpositive.
2. At width at least four add a black four-set on four queried positions.
   At width three touching an active clause add the tested triple in black.
   It has a neighbor, and the new degrees are at most two. Both prices
   increase by one. For three free items use the isolated white hit or
   miss all three. Their z intervals overlap since 1.041 < 3U/2.
   On two free items book their pair or miss both, with opposite excesses
   delta-s and s-delta. Miss free singletons.
3. On a singleton private to a four-set miss and shorten it to a triple.
   If isolated, recolor it. The high excess is at most B-1+.041 and
   the low excess at most zero. On a singleton in an isolated triple
   miss and book the remaining pair. The excess is
   (B+delta-1.041,0). On a singleton in a nonisolated triple miss and
   simultaneously fix a shared position in that triple defective. This
   satisfies the residual clause and its neighbor. At least one of the
   two removed clauses is black. At most four other positions can expose
   isolated triples, one in the tested triple and three in the neighbor.
   The high excess is at most -B+4(.041)<0 and low at most 1-1=0.
4. If both tested private positions of a pair query belong to the same
   clause, book the pair and drop that clause. At most two recolorings
   occur, so both endpoints pay.
5. For a pair touching only four-sets and free items, with at least one
   four-set and the preceding cases excluded, use a full miss when
   s <= delta. Each touched four-set shortens to a triple. All former
   intersections persist because the tested positions were private.
   Before recoloring the excess is s-delta. Each needed recoloring is
   on an isolated four-set turned triple, costing .041-s. If there is
   one such change the sum is .041-delta, and with two it is
   .082-delta-s. For s >= delta fix a tested four-set member defective.
   Before recoloring the excess is delta-s and each recoloring now saves.
   This includes mixed four-sets with arbitrarily many prior contacts.

On the remaining pairs choose a private triple member and fix it defective
if no paid choice is used. At most two other positions can expose isolated
black triples. The high excess is at most delta+2(.041)<.471 and the low
excess at most zero. Count only positive excesses in R. Each such hit
removes a different defective. The proof leaves even a pair on an isolated
triple member and a free item in this last menu. Older inventories pay
some such cases, but combining the two path constructions needs proof.

## Why large components cost at most one bit per clause

Under independent p=(3-sqrt(5))/4 bits write q=1-p, f=1-q^2, g=1-q^3.
An isolated four-set has mass above 1/2. For the nonisolated clauses take
an inclusion-minimal edge cover of the simple intersection graph. Every
edge has an endpoint of degree one in the cover, since otherwise it could
be deleted. Hence the cover is a disjoint union of stars. In each star
of center size k and j leaves select one shared bit per leaf. These bits
are distinct by the degree bound. Retain three positions per leaf including
its selected bit, and split all other identifications within the star.
Identifying copies back cannot decrease the mass, by conditioning on all
other bits and using positive correlation of the two increasing requirements
on that bit. This also handles multiple overlaps. In the split star the
probability is

    g^j - q^k f^j > 2^(-j-1),    k in {3,4}, 1 <= j <= k.

Indeed subtract the event that the center fails while every leaf succeeds.
The seven checks use p=.190983 as a rational lower bound by monotonicity.
Multiply the bounds across stars by Harris association. This argument
adapts the triple star calculation in [Global](GLOBAL.md) §5. It covers
every nonisolated white triple at the cheaper price 1 as well.

## Transfer to an exact-count prefix

The sum H-L is 1.041 times the number of white triples, hence at most l
by disjointness. All changes of the slope of the smoothed potential are
bounded, including recolorings. With J=sqrt(n) and

    V = max_{0<=z<=1} [z U(l-3k) + (1-z) sum L + z sum H - J z^2/2],

the initial value is zero. Reoptimization costs O(1/J) per step by
completing the square. Thus t+l >= n+V-.471 sum_R z_i-O(sqrt(n)).
When l-k <= l/10 the derivative at zero is negative, so the z=0 rule
protects the supply of goods.

Use mean 1.270715 per isolated triple and the conditioned p-bit mean
on the exterior including virtual spares. Stop at first gap k minus
total mean at most 1000, for sufficiently large n. The initial gap is
linear. By [Chains](CHAINS.md) §3 each clause change costs at most one
in the full conditioned mean. Only boundedly many isolated triples change
status (at most six newly exposed and at most four touched), and at most
three slots disappear. Thus the gap changes by less than 100. The minimum
feasible weight lies below the assigned mean or equals it. Before the
stop the slack allows each proposed restriction, with extra defectives
added by upward closure. There is at least one good and more than one
completion before stopping, since one can pad a minimum in multiple ways.
This forces a stop in a finite correct tree.

Contract bookings by [Draft](DRAFT.md) §1. For the exterior apply
[Layer](LAYER.md) at a weight within bounded distance of its mean using
the product bound above. Use [Packets](PACKETS.md) §§2–6 for isolated
triples with that independent exterior, as in Smooth inventory §5.
Round the packet total to its mean and put the bounded adjustment in a
large exterior, or choose an attainable bounded exterior weight at or
above its mean and adjust a large packet population. Bounded total size
costs O(1). These comparisons give residual depth at least
(3-2B)k+B(l-k)-sum H-O(sqrt(n)) after contraction. Evaluating V at one
cancels the linear terms. The estimate depends on those earlier lemmas.

## Checks and limits

Run `python -B -m unittest test_pair_reduction`. The tests check exact
star masses, endpoint arithmetic, and labeled examples including repeated
clauses, cycles, and six simultaneous exposures. They also preserve a
failure in the earlier padding calculation. For E(1,1) the private miss
leaves P3 and changes H by +.065. With two free items the miss line in
(low,high) order is (1.770,3B-.935). It fails to overlap (-1,.210).
Two distinct copies with one free item have positive high miss excess
3B+.130-1. Those examples concern the old menu. The present construction
never introduces an active pair path. It does not show that R is sublinear.

## A sharp local obstruction even with arbitrary strengthening

Take two disjoint copies of a black four-set Q and a black triple
{a,x,y} meeting Q only at a. Test the two x positions together. At z=1
the minimum excess is exactly delta for either real answer, allowing any
output in this inventory, including new bookings and strengthening.
Assume these are the only active clauses, no pending pairs, and ample
slack in both counts before and after a bounded move.

To see this, any required positive set must contain an output witness,
meaning a fixed defective, a whole booked pair, or a whole retained or
new clause. Otherwise make the set good and choose an outside witness
for each output requirement, then pad to the exact count. More precisely,
for boundedly many new requirements and both residual counts tending to
infinity this assignment always exists. Even permitting many new
requirements cannot improve the minimum since each costs at least one
at high. The respective witness costs are 3-2B, 2-2B and at least 1.
Only the fixed defective at a can witness both old requirements of one
copy by itself.

On a hit, fixing one x costs 3-2B, its Q still costs at least one,
and the other copy costs at least two. Alternatively booking both x's
costs 2-2B and witnesses neither old triple, leaving at least four.
Either way subtract the old price four and one test to get at least
delta. Fixing one x attains it. On a miss each residual {a,y} requires
a fixed defective or a booking. A booking still needs a separate witness
for Q, costing at least (2-2B)+1 in total. Fixing a attains the same
minimum. Thus the excess is 2B+2(3-2B)-5 = delta as well.

This local minimum can recur linearly under the displayed fixed-hit
policy. For integer m >= 1 take d=10000 m^2, n=3d. Start with a free
singleton hit at z=0, then create two disjoint free four-sets and attach
one black triple to each using two fresh positions. Run 300 m^2 rounds.
Test the two x's, fixing either one defective. Before the next round
restore the deleted triple on its old a with two new positions. The
surviving triple stays in place. At round i starting with i=1 the
maximizer is min(1,2Ui/sqrt(n)), since there are i fixed defectives,
no goods and no white triples. Hence at least the last half of the
rounds have z=1. The policy takes a fixed hit also when that hit pays.

There are at most twelve active positions. The assigned mean is at most
p n + 12 and k >= d-1-300 m^2, leaving gap above 1000 throughout.
Take the fixed defectives and both a's, filling the balance on untouched
positions. This witnesses the entire prefix, which uses at most
13+600 m^2 distinct labels. All tests admit both outcomes before the
chosen answer by the same slack argument. For instance on a pair miss
the two a's suffice, and on a new triple miss choose a different member
of its four-set. This construction concerns a feasible prefix only.
It gives no completion with depth at most n. Any proof bounding the
loss for shallow trees needs to exploit more than these local choices.
