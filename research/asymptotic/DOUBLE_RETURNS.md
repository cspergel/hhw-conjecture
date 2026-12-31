# Disjoint returns with two actual defectives

Unreviewed AI-assisted research draft. This gives a different
path from [Narrow returns](NARROW_RETURNS.md). The asymptotic
conjecture remains open.

## Statement

For sufficiently large S, a tree on 3d items with d defectives
and height at most 3d-S has a path with at least S/2.78
selected opening-return pairs. All test indices are distinct.
Each opening contains a selected positive triple. Its later
return, after deleting items in earlier misses, consists of
exactly two items, **both defective**. One belongs to the
triple, the other is outside it. The original return meets
that triple only once and no intervening miss touches it.
The two-item sets are pairwise disjoint. The opening triples
need not be disjoint.

For comparison the earlier 2.57 S bound forces only one
defective in each reduced pair. Neither theorem requires
its chosen path to be a longest path.

## Score on disjoint marks

Use the setup of [Star returns](STAR_RETURNS.md) and Narrow
returns. On the marked problem we claim a path satisfying

    L + 2.78 J >= 1.834 b + log2 Z - 1,

where J counts assignments with the two-defective property.
As before, earlier touches of an assigned mark must be hits
with an outside item, and earlier assignments avoid the
entire mark. Require that neither endpoint of an assignment
appear in any later assigned query. Since neither defective
can occur in miss padding this implies disjointness.

Keep all the old mass options, including those for wide
hits. Add the following option to the minimum, with
A,H,C = U(b-1,r-i) for i=0,1,2:

    2^(-.834) [1.362 A + 2.191 H + 2.191 C].

At P=.38 the sampling law (.681,.258,.061) has mean P.
Its weighted entropy for the bracket exceeds H(P)+.834.
Here H(P) denotes binary entropy rather than the middle
mass. As in Narrow returns section 2 the strict gap allows
moving a small amount between the first two entries for
nearby densities. The estimate at r nearest Pb therefore
remains b H(P)-O(log(b+2)) in log mass.

### A choice between two restrictions

All previous unassigned cases still work, since their score
requirements per retired mark decreased. In particular, on
a pure pair hit leave the third member free. Only the case
of a marked member x with exactly one exterior item y remains.
Use either of the following restrictions.

* Miss both. Retire the mark, project its residual positive
  pair, and release the slot. For a parent exterior word
  with y=0 the child mass contribution is A+H. Sum over
  such words to give M. Including the projection this spends
  two tests and assigns nothing.
* Fix both x and y defective. Assign the hit to this mark,
  skip later tests containing either bit, and release the
  other two members. A parent exterior word with y=1 gives
  A+2H+C. Sum these to give T. This spends one test and
  earns 2.78 in assignment credit.

The indices use the parent residual for each word. On the
hit, for example, removing two defectives and one mark
and removing y from the exterior word leaves the residual
unchanged before filling the two partners. Deleting any
positive constraints met by y is exact on this restriction.

We show

    .681 (2 M) + .319 (2^2.78 T) >= 2^.834 Z.

Fix all exterior bits other than y. Before the weight
restriction either only y=1 is allowed, both values are
allowed, or neither contributes. Write X for a shift down
by one in the residual index. Round .319 times 2^2.78
down to 2.191. For both values allowed, the weighted sum
on the left has polynomial bounded below by

    1.362(1+X) + 2.191 X(1+X)^2
      = (1+X)(1.362 + 2.191 X + 2.191 X^2).

This covers the new option for each of the two parents.
If only y=1 is allowed, 2.191(1+X)^2 covers the same
option for its own residual. This proves the comparison
coefficient by coefficient, including at support boundaries.
Thus either 2M or 2^2.78 T suffices. Adding the first test
and the induction bound gives the claimed score.

If the miss leaves no good, its positive mass M is at most
one. Indeed the two known goods on that branch exhaust the
goods. Every other bit must be defective, so a contributing
parent has r=2b-1<=b, forcing b=1 and a unique exterior
word with y=0. When 2M suffices, the target is then at most
one, covered by the first test alone. If there are fewer
than two goods, M=0 and only the hit can be selected.

Projection lifting is as in Narrow returns. In the no-touch
exchange the removed bit belongs to the untouched isolated
pair, so neither member of an earlier assignment is lost.
The earlier misses and all assigned queries are unchanged.
Inserting skipped hits cannot change earlier miss padding.

## Returning to the unrestricted tree

Run the [Cross clocks](CROSS_CLOCKS.md) rules with the
thresholds of Star returns, except as follows. On a recorded
crossing of two disjoint rows fix both queried private
members defective. Erase both rows, assign this pair to
one of them and skip further tests containing either endpoint.
For m such crossings the height budget is now

    2.389 K + .3055 G - t - S + 1.778 m + O(1),

since two defectives cost 4.778 and the test plus two
deleted rows pay three. The drift G-2K increases by four.
Stop on m>=.55 S or either old population or row stop.
Before the crossing stop S-1.778m>.022 S, so the feasibility
and bounded-overshoot argument of Star returns still applies.
The crossing stop already suffices for the statement.

Otherwise use the same exterior star comparison with
W=S-1.778m. The old score demanded 1.9 per mark. Subtract
.066 b from that comparison for the new score to obtain

    2.78 J >= W + .0003 b + .0002 t.

Consequently S<=1.778m+2.78J<=2.78(m+J). The earlier
assignments fixed both endpoints, so lifting the later ones
does not reuse them. No surviving row was renamed.

## What this costs on a path

Let h be its number of hits, and suppose at least one good
escapes all misses. For each defective there must be a hit
in which it is the only defective, or swapping it with that
uncovered good preserves the whole transcript. Hence
h>=d+m+J. The total number of goods covered by misses can
therefore exceed the number of misses by a substantial
amount if most goods are covered. When every good is covered
the swap argument no longer applies. No general contradiction
is inferred.

Run python -B -m unittest test_double_returns. The checks
cover the arithmetic, the two exterior pattern families and
splitting trees through six labels without exterior constraints.
These are finite checks of an unreviewed general argument.
