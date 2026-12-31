# Which shape is needed after a crossing pair?

Unreviewed AI-assisted research draft. These are restrictions on
the crossing case in [Weighted minimum](WEIGHTED_MIN.md), not
a full exclusion. In particular a mismatch of two small lists
is still possible in the argument.

## 1. Setup

Take a tight minimizing list there of excess three, at (k,g),
h=F(k,g), with q pools. Let xy be an optimal opening crossing
pools X,Y. The list is (4,3) with X of size four, or (3,3,3)
with third pool Z. After the miss, contract pairs. In both
cases exactly one triple R survives, respectively X minus x
or Z. Its height at (k,g-2) is at most h.

For calculations use the constants a=.399, B=.3005-e,
A=2+a and r=g-2k>=6 of Weighted minimum. At (k-i,g-z)
any normalized upper budget h-c for a list of excess E requires

    3a+Ai+Bz-c >= aE                                      (1)

when r+2i-z>=2E. For an ordinary budget the left side must
also be at least min(a, (1-3B) floor((r+2i-z)/3)).
In particular F(k,g-3)>=h-1, since h-2 gives only .0985-3e.
Thus

    F(k,g-2)=F(k,g-3)=h-1,

and R is tight. At (k,g-2) no excess-two list can be tight,
since 3a+2B-1=2a-2e.

Any optimal opening on R touches at most one member, by
tightness. A singleton miss retains a pair and is impossible.
A disjoint pair miss leaves the triple with normalized cost
at most h-2 at (k,g-4), violating (1) since 3a+4B-2=a-4e.
A four-hit, merging at the possible contact, gives excess three
at (k-1,g-2) in normalized cost h-3, also violating (1) since
3a+A+2B-3=3a-2e. Therefore only a touching pair or a triple
can open on R.

## 2. What follows a link hit

Call the next query Q. Fixing either endpoint defective removes
its pool and the link. The remaining q-1 pools at (k,g)
are tight by the budget h+q-1. Therefore Q avoids both
endpoints and meets each pool at most once. It cannot touch
both X and Y since the even four-cycle restriction, contracting
any other pool, would retain the whole budget after the hit.
These are the root rules of [Descent](DESCENT.md).

If Q is a singleton or a pair touching at most one pool, it
must touch R. Otherwise fix the endpoint in the contacted pool,
or in Y if there is no contact. This retains excess two
untouched on a miss, in normalized cost h-1 at g-1 or g-2,
contradicting (1).

Suppose such a Q touches R and misses. For X of size four
the result is two linked triples. In the three-triple case
contract the shortened Z to get the same result. In both
cases the total is k+2 defectives, g-s goods for s=|Q|, and
the budget is h. Fixing a link endpoint gives a triple at
(k,g-s) within h tests, so F(k,g-s)=h-1. These representative
triples are tight. The next test avoids link endpoints and
touches at most one label in the entire linked component.
Consequently we may fix a link endpoint so this same test
opens on a disjoint representative triple, avoiding all its
members.

For s=1 this is impossible. The test must have size at least
three by F(k,g-3)=h-1. A four-hit gives excess three at
(k-1,g-1) with normalized budget h-3, violating (1).
A disjoint triple miss gives a triple at (k,g-4) with
normalized cost h-2, already excluded. **No singleton can
follow the original link hit.**

For s=2 the disjoint opening on R must be a triple by section
1 (up to relabeling). Put j=k-1. Its hit gives (3,3) at
(j,g-2) with height at most h-1. Independently apply two
Star lifts at the link endpoints to the linked triples with
budget h. This gives a four-pool at (j,g-2) with height
at most h-2. Thus both shapes have normalized cost at most
h-3. Moreover F(k,g-4)=h-1 here. Otherwise test xy on two
unlinked triples at (k,g-2). On a hit use the linked budget h.
On a miss use F(k,g-4)+2<=h by two pair insertions. This
would give tight excess two at (k,g-2), excluded above.

## 3. Reassembling an excess-four list

Assume F(j,g)=h-2. Then F(j,g-2)=h-3 by transfer at
(k,g-2) and two more items at (j,g-2). All these instances
still save. If Q has at least three labels choose a triple U
within it. The following condition suffices for exact excess
four at (j,g):

| Contact | Needed tight list at (j,g-2) |
|---|---|
| U meets R | (4) |
| U avoids R | (3,3) |

Indeed add U as a positive triple and merge through its p
contacts with old cores by [Star lift](STAR_LIFT.md). They
are in distinct components, so the link survives. With
q'=q+1-p new cores the strategy after the two certain hits
and p projections has budget h+q-2-p=h-3+q'.

Drop the link constraint and **test xy first** on these cores.
The hit branch just constructed fits. On the miss shorten the
two incident cores and contract resulting isolated pairs. This
leaves exactly the table entry. To see this, shortening X,Y
first leaves one triple R and pairs. Merging U through a
shortened pair only replaces a member of U. Merging it through
R produces a four-pool. These operations commute with removing
x,y since neither is in U and U cannot contact both X and Y.
Thus reinsert any contracted pairs into the indicated strategy
for total miss budget h-3+q'. Including the opening gives
h-2+q', as needed.

A triple opening on R in section 1 supplies the corresponding
table entry by its hit: contact gives a four-pool and no contact
gives two triples. In particular, if Q can select both kinds
and R has a triple opening, the construction works. Also Q
cannot have size four or more under absence of exact excess
four and F(j,g)=h-2: fix the endpoint in a linked triple
of size three. The remaining list has excess two and Q is an
optimal opening there. A four-hit gives tight excess four at j.

One further test applies if R opens with a touching pair.
Its miss forces F(k,g-4)=h-2. Then F(k,g-6)=h-2 because
a further drop violates (1) for E=0, with margin -6e.
Thus a triple hit on the ordinary problem at (k,g-4) gives
a triple at (j,g-4) within h-3 tests. The ordinary value
there is h-4 by transfer and two more items. **If also**
F(j,g-3)=h-4, the [two-good extension](POOL_GROWTH.md)
supplies a tight four-pool at (j,g-2). If the rise has
already happened at g-3, plain augmentation only supplies
the four-pool at g-3. Moving it one more column without
paying another test is not justified.

These rules leave cases including a second crossing, a
two-label follow-up, an unmatched contact choice, and the
alternative vertical drop F(j,g)=h-3. We have not shown
that either small shape can always replace the other.

Run python -B -m unittest test_cross_min. Tests include the
contact patterns of the reassembly and the strict numerical
comparisons. See [Independent four-way choices](FOUR_PRODUCTS.md)
for a related search problem and [Triple prefix model](TRIPLE_PREFIX_MODEL.md)
for a limitation of the numerical method.
