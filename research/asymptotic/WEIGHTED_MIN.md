# A minimum over constrained instances

Unreviewed AI-assisted research draft. We strengthen the location
of the exact excess-three result in [Link splice](LINK_SPLICE.md).
This gives a short alternative to the descent proof. It does not
establish exact excess four or the asymptotic cutoff.

## 1. Setup and result

Write F(k,g)=M(k,k+g). For a list P of q disjoint pools of sizes
at least three, let H(P;k,g) be the minimum height on k+q
defectives and g goods subject to positivity of each pool. Write
E for the sum of sizes minus 2q, and h=H-q. Always h>=F(k,g)
by requiring a pair in each pool positive and contracting.
Equality means tightness. Contract any isolated positive pairs
as they arise, dropping one label, one defective and one test
per pair. We use the [paper](../../paper/HHW.typ) for the ordinary
rules and pair lemma, [Star lift](STAR_LIFT.md) for merging,
and [Vertical forests](VERTICAL_FORESTS.md) for cycles.

Assume failure of the fixed-ratio cutoff. As in [Affine](AFFINE.md),
take 0<e<.001 with limsup (3k-1-F(k,2k))/k > 2e. Set

    a=.399,  A=2+a,  B=(1-a)/2-e,  eta=1-3B=.0985+3e.

Minimize

    h - Ak - Bg - aE

over all fitting lists including the empty list, with

    1<=k<=L,   0<=E<=3,   2k+2E<=g<=4k.

Break ties by maximizing E. Write m for the minimum.
For all sufficiently large L, **every such tie-broken minimizer
has E=3 and h=F(k,g)**. Thus the exact list is one of (5),
(4,3), (3,3,3), with g>=2k+6.

Indeed the diagonal empty lists imply m tends to minus infinity,
so k tends to infinity. At g=4k the ordinary lower bound from
counting is k log2(3125/256)-O(log k). Since A+4B<3.6011
is below this coefficient, restoration and h>=F show that 4k-g
at a minimizer is at least linear in k. Thus any bounded shifts
below remain under the upper boundary and have ample labels.
The ordinary saving is linear since F<=h<=Ak+Bg+3a and g>=2k.
For all eligible ordinary cells write

    D(k,g)=F(k,g)-Ak-Bg-m >= 0,     r=g-2k.

## 2. Why smaller excess cannot minimize with the tie rule

For E<=2, h=F since h-F<=aE<1 by comparison with the empty
list. A query meeting a pool twice is impossible. Require the
queried pair positive and contract it after the hit. This lowers
h by at least one while losing at most two excess units, strictly
improving the objective. Here and below a height upper bound
suffices to contradict minimality.

For E=0, the ordinary comparison at (k-1,g-2) gives cost
at least h-2 by A+2B<3. Transfer at the still saving (k,g-2)
forces F(k,g-2)=h. Thus small openings cannot miss within budget.
For E=1,2 a singleton or pair contacting at most one pool could
miss, losing at most one excess unit. If there is no contact
voluntarily shorten one pool by one. Contract any resulting pair.
This keeps the domain g'>=2k+2E' and changes the objective by
at most -1+2B+a=-2e, impossible.

Any query with at least three labels allows a selected triple hit.
Merge through its p contacts by Star lift, reducing the number of
constraints from q+1 to q+1-p. The new base is (k-1,g), the new
excess is E+1 and the new h is at most h-2. The objective changes
by at most -2+A-a=0. The larger excess contradicts the tie rule.

This leaves a pair xy joining two triples P,S at E=2.
Its miss and two contractions give F(k,g-2)<=h-1. The ordinary
minimum at (k,g-4) gives F(k,g-4)>=h-4B-2a>h-2. Consequently

    F(k,g-4)=F(k,g-2)=h-1.

An ordinary optimal opening at (k,g-2) must have size at least
three. Its hit gives a positive triple at (k-1,g-2) in h-2 tests.

After the xy hit there are h+1 tests available. Fixing either
endpoint defective gives the other triple at (k,g) with lower
bound h+1-a, rounded up to h+1. Thus the next query avoids both
endpoints and cannot contact a triple twice. It cannot meet both
triples either. Requiring the four-cycle of positive pairs as in
Affine would retain a lower bound of 1+F(k,g)=h+1 after the hit.
If a query of at most two labels misses, fix the endpoint in
the contacted triple defective, choosing either if untouched.
The opposite triple requires at least h+1-a-2B>h tests by the
minimum, impossible. Hence we may select a triple Q from this
query with at most one contact in total.

Now use the construction in [Link splice, section 3](LINK_SPLICE.md).
With no contact, test xy on P,S,Q at (k-1,g). The hit is solved
in h tests by the preceding two-hit strategy. The miss costs
at most h by the triple strategy at (k-1,g-2) and two positive
pair insertions. With a contact, merge Q with the contacted triple
at its shared label, obtaining (4,3). Test xy on this list.
Star lift on the hit branch gives cost at most h-1, while the
miss uses the same triple strategy plus one pair insertion.
In both cases the new h is at most h-2 at excess three,
contradicting the tie rule. The required lower boundary holds
since g>=2k+4.

## 3. Why the remaining list is tight

At an ordinary cell near the minimizer with r>=2 and D<a,
no optimal opening can have size four or more. A selected
four-hit would give excess two at (k-1,g) with objective
at most m+D-a<m. In particular, with r>=3 an opening of at
most three can miss, giving

    D(k,g-3) <= D(k,g)-eta.

Iterating until r<3 or using D>=a at the start gives

    D(k,g) >= min(a, eta floor(r/3)).                      (1)

We use this only at bounded shifts. Decreasing g while it stays
above 2k keeps the cells eligible.

An E=3 minimizer has h-F<=3a<2. In case of a one-test gap
we would have D=3a-1=.197 and r>=6, contradicting (1) since
2 eta>.197. This proves the theorem.

## 4. Restrictions if exact excess four is missing

At the minimizer write h=F(k,g), so D=3a. Suppose no tight
excess-four list exists in the nearby cells under discussion.
By [horizontal augmentation](LIST_TRANSFER.md) F(k,g+1)=h.
Also F(k,g+3)>=h+1. Otherwise D(k,g+3)=3a-3B=.2955+3e
at reserve at least nine, below both a and 3 eta in (1).
Two more items at (k,g+1) gives the reverse bound, so

    F(k,g+1)=h,   F(k,g+3)=h+1.

The constrained height at (k,g-1) for this same list must still
be h+q. One fewer test would allow enlargement by one on
restoration at (k,g), giving tight excess four. Monotonicity
here follows by padding an outside good.

A singleton or pair touching at most one member in total is
excluded by the same miss argument as in section 2. Two contacts in a single pool are impossible
by tightness, regardless of size. Requiring their pair positive
after a certain hit would still need all h+q tests. Thus every
opening is a pair crossing two pools or contains a selectable
triple with at most one contact per pool.

For any selectable triple, the hit gives excess four at (k-1,g)
with normalized cost at most h-2. The assumed absence of tight
excess four implies F(k-1,g)<=h-3. The lower bound D>=0 gives
equality, since 4a<2. Put j=k-1 and f=h-3. Now D(j,g)=4a-1=.596.
A drop on removing two goods would give D(j,g-2)<=.197-2e at
reserve at least six, contradicting (1). Transfer and D>=0
also give F(j-1,g)=f-2 since .596+a<1. Thus

    F(j,g-2)=F(j,g)=f,   F(j-1,g)=f-2.

We can extend the comparison. The following proposed upper
bounds would each violate (1), using e<.001:

| Cell | Proposed cost at most | D at most | Reserve at least |
|---|---|---|---|
| (j,g+1) | f | .2955+e | 9 |
| (j-1,g-1) | f-3 | .2955-e | 9 |
| (j-1,g+2) | f-2 | .394+2e | 12 |
| (j-2,g) | f-5 | .394 | 12 |

Thus by restoration, monotonicity, two more items and transfer,

    F(j,g+1)=F(j,g+2)=f+1,
    F(j-1,g-1)=f-2,    F(j-1,g+2)=f-1,   F(j-2,g)=f-4.

An optimal ordinary root at (j,g) has size three or four.
A smaller test could miss without lowering cost. A five-hit would give excess
three at (j-1,g) with objective at most m+.596-2a<m.
For a lone five-pool there cannot be a crossing pair. Also
F(k,g+2)=h in this case by the two-good result in [Pool
growth](POOL_GROWTH.md), since a rise would produce a tight
six-pool. These restrictions do not yet eliminate all openings.

Run python -B -m unittest test_weighted test_restart. The
checks concern constants and small families, not the infinite
argument.
