# Open pair paths in arbitrary networks

Unreviewed research draft with AI assistance. This replaces the
network clearing policy in [Subcubic links](SUBCUBIC_LINKS.md).
There is no component size cutoff. All tests consisting of an outside
path end and any number of other nonshared items can be paid. The
three-triple repeat in that draft no longer works. There are still
unpaid moves, including some hits at shared positions.

## Prices

Use the virtual slots, skips, redemptions, smoothing and stopping
comparison of [Pair reduction](PAIR_REDUCTION.md), with the white
high price reduced to 1+e, e=.023. All large clauses have size three
or four. Each position occurs at most twice. In addition to arbitrary
direct intersections allow positive pair clauses forming paths and
separate cycles. Only triples can contain a path end. Such an end is
a port. An unattached end is outside. Path interiors and cycle items
have no further incidences. Allow a path between two ports of one
triple, called a return. Count repeated pairs as a two-edge cycle.

Each pair clause has base prices (H,L)=(1,1). Add the following to H.

* Add r=.305 per outside end.
* Add r per return, regardless of length.
* Add delta=1-2B per separate cycle, where B=-log2((1+sqrt(5))/4).

Immediately book a free one-edge path. Compared with retaining it,
this substitutes a-1 for 1+2r at high and zero for one at low,
where a=3-2B. Neither increases. Mark isolated triples white as
before, counting even a returning path as a neighbor. Keep existing
white marks. All whites remain disjoint.

## Probability lemma

Under independent bits with p=(3-sqrt(5))/4 and q=1-p the exterior
mass is at least two to the negative sum of its high prices. Exclude
isolated triples from the exterior as before. Use the splitting,
ordinary stars and assigned leaves of Subcubic links section 1.
Here a linked center is any triple with a port.

For a path of m edges fix its endpoint bits i,j. Include the factor
2^m and exclude the endpoint probabilities. The resulting kernel is

    K_m(i,j) = (A^m)_{ij} / pi_j,
    A = [[0,2p],[2q,2p]],    pi=(q,p).

Since A^2=2p A+4pq I and 2p+4pq=1, every kernel is a convex
combination of K_1 and K_2. Expand independently as in
[All lengths](ALL_LENGTHS.md) section 1, keeping the endpoints and
their roles. For free paths of length at least two use K_2 and K_3
instead. Their averaged factors are 4(p+qp^2) and
2p times that value plus 4pq times 2(1-q^2). Both exceed 2^(-2r).
A separate cycle has normalized mass 1+(-4pq)^m by the trace of A^m.
Its minimum for m>=2 occurs at three and equals 1/(2q^2)=2^(-delta).

For the remaining finite expansions use the rational lower value
p=.190983 and q=1-p anew. This is legitimate after expansion because
each expanded event is increasing. Write f=1-q^2, g=1-q^3 and
t=p+qp^2. Condition first on all path and assigned leaf successes.
These blocks are disjoint in the split model. On a two-edge path, if
the middle item is defective the endpoints are independent p bits,
and otherwise both are defective. Each endpoint is good with
probability pq/t. For endpoints at distinct centers, replacing them
by independent copies of these marginals can only reduce joint center
success by nonnegative covariance. Condition on all other bits to
see this, then process the paths one by one as in
[Even paths](EVEN_PATHS.md). For a return keep its true joint law.

At each center let k count one-edge ports going to other centers,
d count one-edge dangling paths, h count two-edge nonreturn ports,
i count assigned leaves and u indicate a return. Then
k+d+h+i+2u <= 3. Put

    w = (pq/f)^(k+d) (pq/t)^h q^(3-k-d-h-2u) (f/g)^i R.

Here R is 1 without a return, zero for a one-edge return and
pq^2/t for a two-edge return. This is the center failure probability.
Only the one-edge links between distinct centers still create
dependencies. Thus the deletion ratio proof and random order in
Subcubic links apply to that multigraph, with unchanged constants
M=(.707,.770,.820) and c=(1.04,1.01,1). For k=0 use ratio 1-w.

For clarity the following is the new local check. Cases with
d+h+u=0 are precisely the ordinary vertex checks in that draft.
Otherwise k<=2. Set C=c_k^(-k) for positive k and C=1 for k=0.
Set F to 1, 2f or 4t for no return, a short return or a two-edge
return respectively. With j earlier distinct neighbors the adjusted
normalized factor is bounded below by

    2 C (2g)^i (2f)^(k/2) (2^(1+r) f)^d (4t)^(h/2)
      * 2^(r u) F (1-w/.707^j).

A dangling two-edge path contributes only half its factor here,
since 2^r sqrt(4t)>1 covers the outside half. The product over
j=0,...,k exceeds one, checked by raising to power 200. This
suffices since j is uniform up to the number of distinct neighbors
and the bound decreases in j. Also 1-w/.707^(k-1) >= M_k for
positive k in these new cases. The product of all adjustments is at
most one by the same neighbor count. Summing expected logs gives
the claimed mass bound, including arbitrary returns and parallel
paths. Only the probability calculation uses expanded paths.

## Local policy

The high and low excesses before inventory changes are
aD+BG-P-1 and D+G-P-1, with reservations in D and bookings in P.
The actual excess is z times high plus (1-z) times low. Use the
old skips and redemptions first. At z=0 simply fix a queried item
defective and remove its incident clauses. Low price cannot increase.
Below take z>0. When fixing a defective, drop its incident clauses
only, retaining exposed paths and applying the automatic booking.

### Outside ends

If an outside end is queried together with at least one other item
of degree at most one, the following paid subset hits take priority
even over shared items elsewhere in the pool.

* With three or more nonshared items require a triple on three of
  them including the outside end. It is black. Any return it makes
  consumes two outside ends.
* Otherwise choose a pair with the outside end and another nonshared
  item. With a free partner extend the path. With a private triple
  partner attach the path. With another outside end join the paths.
  A return costs at most the released end premium. Closing a free
  path pays delta <= 2r for its cycle. With a private four-set
  partner, first strengthen that four-set to a triple retaining the
  partner. Drop a private item if available, otherwise release one
  direct intersection. At most one newly isolated triple costs e.
  The new triple cannot be the path's other center since four-sets
  have no ports. The consumed outside price covers e.

On a singleton outside end miss and fix its path neighbor defective.
For a single edge this removes the edge and its attached triple.
At most two other positions of the triple expose ends or newly isolated
triples. The high excess is at most a+B-3-r+2r=r-B<0.
For a longer path remove the first two edges. At most one outside
end or isolated triple appears at the cut, paid by the consumed end.
The high excess is at most -B. The removed pair clause pays the
one unit needed at low in either case. If an outside end is tested
only with shared items, use the shared rule below.

### Shared hits

Fix a tested shared item defective. Deleting its two clauses starts
at high excess at most -2B, with nonpositive low excess. Each exposed
path end or newly isolated triple costs at most r or e respectively.
Cutting a path never creates a return. Opening a cycle loses its
cycle premium. These are bounds on positive high excess, rounded up.

| Two incident clauses | Bound | Reason |
|---|---:|---|
| Two pairs | 0 | at most 2r |
| Two four-sets | 0 | at most 6e |
| Triple and four-set | .068 | at most 2r+3e |
| Two triples | .609 | at most 4r |
| Triple and pair | .304 | at most 3r |

In particular a port on a one-edge link pays in full if its opposite
triple does not become isolated, since the edge leaves no segment.
Each row charges only positive excess after subtracting released
premiums. When several shared labels occur one may pick the cheapest.

There is a useful exception before a shared singleton hit. If the
item is in two black triples, try a miss, replacing each by the pair
on its other two positions. Use this when none of those positions
meets a four-set and the net path premium increase before automatic
bookings is at most 1-B. Low excess is zero and high excess is
nonpositive. Degree does not increase. In particular this pays
when the replacements simply join distinct chains or extend them
with at most two new outside ends and no new returns or cycles.
One can also allow four-set neighbors if each such neighbor can
be reduced to a triple retaining all new ports. Include any
recoloring cost in the same budget. Newly shortened four-sets
remain black since they meet the replacement pairs.

### Remaining queries

Use Pair reduction for free-only queries, for width at least three,
for private four-set singletons, and for pairs on free and four-set
items alone. The reduced white price is still valid for those moves.
Book two private positions of the same clause together, dropping
the clause. At most one port or two direct neighbors can be exposed,
paid by the high slack 3-a. On private positions of distinct triples
add their pair for free in the accounting. On a private triple and
a private four-set strengthen the latter as above and join them.
At most e is needed for a newly isolated neighbor. On a private
triple and a free item add their pair with excess (r,0).

For a private triple singleton a miss replaces the triple by its
residual pair. Strengthen any four-sets using those two positions to
triples retaining the necessary positions, before adding the edge.
At most two such strengthenings are needed and each releases at
most one direct neighbor. The retained positions become path ports
where they still meet large clauses. The new edge can join paths,
extend one, create a new path, or close a cycle. The total added
premium is at most 2r+2e. In particular a return or cycle costs at
most 2r and then no new outside end is needed. The high excess is
at most B-1+2r+2e<0. At low this pays for a black triple. For an
isolated white triple the immediate booking pays at low too.

For a nonisolated white triple take the same miss if paid. Otherwise
miss and simultaneously fix a shared position in that triple
defective instead. This removes a black neighbor by white disjointness.
It pays at low. Its high excess is at most -B-e+3r < .587, since
one other position in the tested triple and at most two in a neighboring
triple remain. A four-set neighbor exposes at most three direct
neighbors, and a path neighbor at most one end. The cheaper actual
excess of the two options can always be used.

## Conditional depth estimate

For 2d<n<=3d and a correct tree of height T<=n there is a feasible
prefix with

    T >= n - sum_i z_i b_i - O(sqrt(n)).

Use the shared table for b_i, .023 for the mixed private triple
and four-set pair, .305 for the private triple and free pair, and
.587 for the nonisolated white singleton fallback. Set b_i=0 for
all other moves and whenever the actual excess is nonpositive.
This uses the prior pair contraction, mean, layer and packet lemmas.

Indeed the sum H-L is at most the number of remaining slots. Charge
the white premium to disjoint triple positions, the outside premiums
to outside items, the cycle premiums to separate cycle vertices, and
each return premium to its two ports. Even a white triple with a
return has room since 1+e+r<3. Every move changes boundedly many
clauses, slots and premiums even when splitting an arbitrarily long
path. Use J=sqrt(n), so reoptimization costs O(sqrt(n)) in total.
Use the actual exterior for the conditioned mean, changing clauses
by deletions before insertions. With degree at most two the mean
changes by a bounded amount per move. The gap stopping and feasibility
argument of Pair reduction applies with a sufficiently large constant
threshold. Contract pending pairs and apply the probability lemma,
layer bound and packet comparison just as there. No bound on
network size or on the number of path edits is needed.

## A repeat for the basic policy and a repair

The three-triple schedule in Subcubic links now loses its two
surviving triples on the outside singleton misses. But a positive
shared charge can occur linearly. Create four disjoint four-sets.
On one support attach a triple with two fresh items, then a second
triple on one of those fresh items and two more. On each remaining
support attach one triple with two fresh items. Link the three
private positions of the first two triples to one private position
each on the three other triples. Test the direct intersection of
the first two triples together with one free item. The hit exposes three outside ends,
with high excess 3r-2B>.303. No recoloring is needed.

Without that free item the singleton exception pays. Reduce the
first support to a triple retaining the contact, and join paths
with no new outside ends. With the free item the same double
shortening would also work at z=1, with high excess 2B-1. To
make the obstruction robust to that full miss, use **three**
free padding items instead of one. The full miss then has high
excess 4B-1>0. A subset hit on three free items would cost e
at z=1. These observations concern the displayed choices only.

After one initial free singleton hit at z=0, repeat this construction
on fresh labels floor(d/100) times with n=3d. Each repetition uses
at most 29 labels and fixes one defective. No white triples arise. The
slope increases by 2(1-B)+3r per repetition, so z=1 for all but
O(sqrt(n)) repetitions. The assigned mean is bounded by pn plus
the number of touched labels. This leaves linear slack, and the
positive answers can be witnessed by taking the fixed defectives
and all live positions and padding on untouched items. This is a
feasible prefix only. It does not supply a shallow completion.

### A subset hit after strengthening

The preceding repeat can itself be removed. This adapts the
preparation in [Chain prices](CHAIN_PRICES.md) to the present
path premiums. Suppose the tested x occurs in two triples. In
one black triple its two other positions are ports of distinct
paths. Replace this triple by the pair on those ports. The joined
path must not be a return. The old two paths could not themselves
return to the removed triple, since it has only the two ports.
The replacement preserves the outside count, and its positive
pair witnesses the removed triple. Position x is now private to
the surviving triple. If two free padding items were tested, add
a black triple on x and those items, ignoring all further padding.
The combined hit is paid at both endpoints. In the example use
the second triple. Its two paths end at distinct centers.

One can also try a full miss at width two with one free partner,
using the double shortening rule and the actual excess including
the extra good. This pays at z=1 in the example. Use either
modification only if paid, and otherwise retain the basic policy.
These are bounded changes so the same estimate holds.

### A separate gap

Even with these modifications the private triple and free pair
rule itself can give linear loss. Start with one singleton hit,
then repeatedly create a fresh four-set and attach a triple on one
of its positions and two fresh items. Query one of the latter
with a free item. Adding their pair gives a new outside end, with
high excess r. No fixed items are needed after the initial hit.
The slope increases by r each round. The same floor(d/100) rounds
fit with slack since each uses only seven labels.

Here too a different answer helps. At high weight miss both,
shorten the four-set to a triple retaining the shared position,
and require the pair remaining from the old triple. This leaves
one outside end and has high excess 2B-1+r<0 and low excess one.
It pays for (1-z)/z <= 1-2B-r. The example does not exclude a
uniform improvement. A complete argument must also handle intermediate
weights, returns and the other positive rows of the table.

Run `python -B -m unittest test_open_paths test_subcubic_links`.
The finite tests do not certify the earlier asymptotic lemmas.
