# Reducing padded branch creation to finite mixed links

**Correction.** The width-three table below does not cover all the stated
inputs. A private miss on E(1,1) leaves P3, so its high price change is
+ .065 instead of -.324. With two free items the displayed hit fails to
overlap the actual miss. Two separate E(1,1) inputs with one free item
even have positive high miss excess. The width-two E input uses the
separate Third arm calculation. Treat the table as comparisons for the
listed lines only. See [Pair reduction](PAIR_REDUCTION.md) for the
regression and an independent alternative.

Unreviewed research draft with AI assistance.  This follows
[Branch networks](BRANCH_NETWORKS.md).  It removes unbounded padding from
the branch-creation obstruction.  It does not pay every later contact with
the mixed links introduced below.

## 1. Normalized difficult query

Consider a real, nonforced query after the priorities of Smooth paths and
Branch networks.  Suppose it contains a private position of a skeleton
degree-two triple and a free item.  A positive pair on these two items would
create a branch.  Before using that pair, apply the following priorities.

* A tested position already in two active clauses can be fixed defective by
  the paid degree-two rule.
* A tested path leaf can be joined to the queried free item by a paid pair
  extension.  Earlier unpaid private contacts on one-arm components remain
  outside this reduction.
* Pending pairs and previously listed isolated T/Q operations retain their
  earlier priorities.

Focus on the subfamily in which every remaining queried item is either free
or a private position of a skeleton degree-two triple.  Let f and r be their
respective counts.  The difficult case has `f,r >= 1`.  A query containing
an entire active clause was forced positive and was already skipped, so none
of the links below is redundant.  This is a reduction of the new branching
padding obstruction; it does not remove the older one-arm fallback types.

## 2. Four positions of one kind

If `f >= 4`, require a positive four-set on four free queried items.  This is
the old isolated Q state with `(H,L)=(1,1)`, so the real test pays it at both
endpoints.

If `r >= 4`, require a positive four-set on four branch positions.  Keep this
four-set as an overlay clause with the same price `(1,1)`.  Under independent
p-bits its mass is `1-q^4 > 1/2`.  Its event and the old network events are
increasing, so Harris association proves the additive terminal price.  Each
selected position is now in its old triple and in the overlay, hence has
active degree two.  A later contact there uses the paid degree-two hit; the
deletion of both the triple and overlay supplies more credit than required.
The clause size and active degree remain within the layer assumptions.

Therefore an unresolved mixed query has

    1 <= r <= 3,    1 <= f <= 3,

and width at most six.

## 3. Width two and three

At `(r,f)=(1,1)`, use the exact branch pair from Branch networks.  Its hit
and miss endpoint lines are `(-.670,.412)` and `(.900,-.712)`.

If `r+f=3`, put one positive triple on the whole query.  Treat it as an
overlay with

    H = 1.210,    L = 0.                              (1)

because `1-q^3 > 2^(-1.210)`.  Harris association again permits addition
to the old terminal price.  The deliberately raised H stores more credit
for a later contact.  The hit line is `(-1,.210)`.  Suppressing each
queried branch position and setting every queried free item good gives the
following conservative full-miss endpoints:

| `(r,f)` | low | high |
|---|---:|---:|
| `(1,2)` | 1.900 | -0.406 |
| `(2,1)` | 1.370 | -0.341 |

Both miss intervals overlap the hit interval.  In the first row the roots
are `1000/1210` and `1900/2306`, leaving a small positive margin.  The second row includes the
worst `h=2` boundary in which both triples disappear into an ordinary path,
plus the additional free good.  The generic network endpoints are cheaper.

For the remaining pairs with `r,f <= 3` and `r+f >= 4`, a four-item subset
can be made positive at the paid Q price.  If it contains both free and
branch positions, call it a mixed Q link.  This pays the current padded
query, but unlike the all-branch overlay it can leave members that occur in
only the new clause.

## 4. What the reduction does not pay

The tempting assertion that every new link is now harmless is false.  If a
free member of the triple overlay (1) is later fixed defective, deleting only
that overlay, the high endpoint excess is

    (3-2B) - 1.210 - 1 = .178... .

For a free member of a mixed Q link the analogous excess is `.388...`.
Their low endpoint excesses are zero and `-1`, respectively.  The regression
test preserves both positive high costs.

A miss can shrink Q to a triple or a triple to a pair, but the residual link
may still overlap an old component and is not a disjoint booked pair.  Even
without that overlap, arbitrary old padding can make the full miss expensive.
Thus this note replaces an unbounded first padding pool with one of finitely
many links of arity at most four.  It does not prove that their later padded
contacts are sublinear.

## 5. Verification and next target

Run

    python -B -m unittest test_padding_reduction test_branch_networks \
        test_linked_chains test_double_arms test_third_arm

The test checks the product masses, all nine `(r,f)` classes through the
wide reductions, the two three-item overlaps, and the two deferred-contact
regressions.  [The mixed-link barrier](MIXED_LINK_BARRIER.md) shows why a
static two-endpoint price cannot erase the remaining `.178` or `.388`
high-end debt.  The next useful target is a lineage or omission argument
that spends it only once and remains valid under arbitrary padding.
