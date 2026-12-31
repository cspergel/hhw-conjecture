# Distinct mixed hits without a density gap

Unreviewed AI-assisted research draft. The gap identified in
[First contact](FIRST_CONTACT.md) can be bypassed by retaining
the other constraints. This forces mixed hits, not a contradiction.
The queries counted below need not be literal first contacts.

## 1. Weighted matching lemma

Use the b disjoint triples, exterior positive constraints and
feasible smaller problem of First contact. Let H be the minimum
height of the smaller problem with a slot in place of each triple.
In the original tree some path of length L satisfies

    L + J >= 2b + H - 1.                                    (1)

Here J is a maximum matching from triples to distinct queries
on the path. An eligible query

* hits, takes exactly one label of its triple and includes
  at least one outside label,
* is preceded, since entry, only by hits with an outside
  label among earlier queries touching that triple.

No disjointness of outside labels is asserted.

### Pair projection with answer-dependent cost

Use maximum integer path cost L+J. Keep forced tests inside
a tree, since deleting a forced miss might expose new eligible
contacts. Trim only suffixes after identification.

For an isolated positive pair outside the marked triples, with
at least one good and feasible contracted family, every maximum
path in this trimmed tree touches the pair. Otherwise both
members are defective at the leaf by symmetry. For a single
leaf exchange with any good. Otherwise both answers at the
last test are possible. Take any input at the sibling. It has
an exterior defective absent at the first leaf since both
pair members were defective there and the total is fixed.
Add this defective to the first input and remove a pair member.
All earlier answers persist, as do all exterior positive
constraints. This gives a different input at the same parent.

If the last answer was a hit, this new input still hits, a
contradiction even if the sibling was internal. If it was a
miss, the hit sibling must be a leaf since changing that final
miss to a hit cannot decrease J and another test would exceed
the maximum. Both leaves then have both pair members defective
by symmetry. The new input is a third possibility, impossible.

At first touch take a hit, fixing a queried member defective
and using its partner as the slot. Before this touch the naming
is immaterial. Skip that query and any later queries containing
the fixed defective. Leave all other tests, even forced ones.
Matches lift unchanged because every inserted hit has an
outside label for each marked triple it touches. Paths avoiding
the pair already have one unit of slack by integrality. Thus
the contracted tree has maximum cost smaller by at least one.

### Induction

Induct on b and then tree height as in First contact. For b=0
use H. At b>0 a leaf is impossible by rotating the realization
of a slot. Exterior tests use the smaller problem's recurrence
on feasible answers. Delete miss labels from future queries,
keeping even empty tests. On lifting, adding fixed exterior
labels back cannot destroy eligibility.

If the query meets any triple in two or more labels take a
hit requiring a queried pair there positive and fixing the
third label good. For a singleton on one triple member take
a miss, leaving the other two as a positive pair. In either
case project the pair, spending two units including the query
and leaving the slot. Other triples touched by the hit see an
outside label, so their later matches still lift. As before
if G=1 then b=1 and H=0, and the query alone gives (1).

Otherwise the contact is mixed and meets each touched triple
once. Fix a queried triple member defective, another member
of that triple good and use the last as its slot. The hit is
matched to this triple. All inductive matches on other triples
are preserved, since the new hit includes an outside label
for each such triple it touches. This gives the second unit
and proves (1). In these restrictions keep queries with known
defectives as forced hits or skip them, never exposing an
earlier miss. Exterior positives remain exterior.

## 2. Applying the lemma at linear depth

Use [Isolated stars](ISOLATED_STARS.md) at t=(1.38-.32R)k+O(1)
hits, including its mixed-history version with the same price
condition. Write s for the minimum short cover size. Pin that
cover and witnesses for the three initial rows. Drop rows hit
by pins. Among the remaining t-history rows, shorten each
large row meeting an original remaining triple to a triple,
keeping one such contact. Shorten every other large row to
four. Let b count triples intersecting no other row now.
All these are actual residual triple rows, since each newly
made triple meets an original one. They may have intersected
larger rows before shortening.

For sufficiently large k some continuation satisfies

    J >= .087t + .214b - 1.57s - O(log k).                    (2)

Here eligibility starts after the history. Further,

    .185b >= .087t - 1.57s - O(log k).                        (3)

Thus at s=0 the matching has size at least .187t-O(log k),
even though the earlier bound using only fixed exterior
witnesses required a substantially denser supply. The same
lower bound (2) separately holds for the original first-contact
count using First contact, possibly on a different path.

## 3. Counting proof

Apply (1) to the b triples, keeping all other rows as exterior
constraints. One witness per row suffices for feasibility,
since t<=.74k+O(1) and the goods suffice for projection.
Use log2 of the smaller family size to lower-bound H. Split
the exterior nonisolated triples into stars as in Isolated
stars. Split the fours off completely. They need not be part
of the star graph since every triple originally surviving the
pinning and touching a large row has a neighbor if that
contact was retained, and no remaining four touches an
original triple. More explicitly, every new triple has a
triple neighbor, and every triple isolated among triples
is an original one disjoint from the fours. As before fill
unused row slots beyond the s pins with dummy fours. There
is space by 4t<3k with linear slack. Initial pins cost O(1)
in these counts.

For the combined quantity 2b+log2(count), each projected
triple contributes the formal polynomial 4z(1+z) on three
original labels. One defective and one good are removed, one
slot remains, and the factor four pays for the two units in
(1). For (3) count without projection, replacing the polynomial
by 3z+3z^2+z^3. For either calculation subtract the remaining
height rate 2.399+.3005R-t/k from the exponent per k.

The following lower bounds on this difference **per hit**
use pure blocks at R=2,4. The last two columns are trial
odds in thousandths in the convention of Isolated stars.

| block | lower bound | 2 | 4 |
|---|---|---|---|
| edge | .087 | 285 | 235 |
| two leaves | .087 | 284 | 235 |
| three leaves | .087 | 275 | 234 |
| common center | .087 | 346 | 240 |
| four | .087 | 239 | 232 |
| projected triple | .301 | 206 | 231 |
| pin | -1.483 | 210 | 210 |
| ordinary triple | -.098 | 193 | 230 |

Interpolate counts per k by shares of rows, then in R at
fixed shares. As in Isolated stars the free populations are
strictly interior and the entropy expressions concave, with
O(log k) rounding and multinomial loss. Comparing the projected
bound with (1) gives (2). The ordinary count must fit the
remaining height, giving (3).

Run python -B -m unittest test_contact_match. It checks the
16 endpoint bounds and minimax length plus matching number
through six labels for trees without forced tests, without
additional exterior constraints. The general proof is by hand.
