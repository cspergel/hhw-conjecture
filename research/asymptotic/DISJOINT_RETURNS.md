# Disjoint positive returns forced by any saving

Unreviewed AI-assisted research draft. This is a path
condition on arbitrary adaptive trees. It has no entropy,
initial batching, exterior law or reset hypothesis. It uses
the pending-pair idea from [Adaptive blocks](ADAPTIVE_BLOCKS.md).
It does not settle the asymptotic conjecture.

## 1. Two necessary conditions

Let 0<d<n<=3d. Suppose a deterministic exact-count OR tree
has height at most n-1-s, s>=0. Then:

1. Some path contains at least s distinct positive tests
   from each of which one may select three labels, disjoint
   across the tests. Each selected triple has exactly one
   defective in the final input on this path.
2. Some path contains at least ceil(s/2) disjoint patterns
   as follows. Choose four distinct labels x,b,c,y and two
   positive tests Q before R. Then

       {x,b,c} subset Q,    R intersects {x,b,c} exactly in x,
       y in R,              x defective, b,c,y good.

   The four-label sets are pairwise disjoint. The two test
   indices per pattern are also disjoint across patterns.
   There may be extra items in either test. In particular
   y need not be outside Q. The tests need not be consecutive.

The paths may differ. In particular the first part proves
the n-1 bound for tests of size at most two throughout this
range. More generally if on every path one can delete at
most k labels to reduce each positive test to size at most
two, then depth is at least n-1-k. The deletion set can be
chosen after the answers. Each disjoint selected triple
must lose at least one label.

## 2. Restricted families

Follow an actual path, maintaining a nonempty subfamily
of inputs consistent with it. Set aside fixed items. Keep
l positions with exactly r ones, initially n,d. Each
position is either an ordinary free item or a slot for
a pair. A slot of value zero means exactly one of the two
items is defective, with both choices allowed. Value one
means both defective. Thus each slot pair also carries one
defective outside the count r. Separately keep binary groups
of two items and ternary groups of three, each with exactly
one defective and every orientation possible. These groups
have no slots. All groups and ordinary items are disjoint.
Allow every combination of the stated choices, subject
only to the r ones. Maintain

    0 <= r < l <= 3r+2.

Write p,B,C for the numbers of slot pairs, binary groups
and ternary groups. For mode j=1 or 2 use potential

    L(l,r) = max(0, min(l-1, floor((l+3r-2)/2))),
    V = L(l,r) + p + B + j C.

Initially V=n-1. Every slot can be zero because r<l, so
a slot pair always has two possible orientations on some
inputs. The same ambiguity holds in every separate group.
If 0<r<l and there are no groups or slots, at least two
ordinary assignments remain. Hence at an identifying leaf
all groups and slots are gone, r=0 and l=1 or 2. In both
cases V=0. The maximum with zero matters at (1,0).

## 3. Common rules

On each actual query apply the first applicable rule. Drop
fixed goods. A fixed defective permits an immediate hit with
no change. Every restriction below describes a subfamily,
not a deduction that the answer logically forces it.

* If a slot pair is touched, fix one queried member defective
  and release its partner as the ordinary item for the slot.
  Take a hit. Both possible slot values are preserved.
* If a binary group is touched, take a hit by fixing one
  queried member defective and the other good. Remove it.
* If at least two members of some ternary group are queried,
  require the defective to lie in two named queried members.
  Take a hit and replace that group by a binary group,
  fixing the remaining item good.

Each of these moves drops V by at most one. Remaining queries
touch at most one member per ternary group. Let U be the set
of queried ordinary items, taken empty if r=0 since all
ordinary items are then good.

* If U is nonempty and l=r+1, fix one of U defective and
  take a hit. Replace (l,r) by (l-1,r-1), retaining all
  slots. This drops L by one, including at (2,1).

If any ternary groups are touched go to section 4.
Otherwise use only U.

* If empty, take a miss without change.
* At size one, take a miss and remove the good item.
* At size at least two with l<=3r, take a hit on two
  selected items of U and make them one slot pair. This
  replaces (l,r) by (l-1,r-1) and adds one to p.
* With l>3r and size two, take a miss and remove both goods.
* With l>3r and size at least three, take a hit by making
  three selected members a ternary group. Replace (l,r)
  by (l-3,r-1). Record the test as its opening.

The last rule is the only one here with an extra cost.
The potential drop is at most 3-j. Indeed for l=3r+1
or 3r+2, L=l-2 and the shortened instance has the same
excess l-3r. For a two-item miss L drops by one in this
range. For a slot creation L drops by at most two before
adding the slot. A single ordinary miss drops L by at most
one. The dense rule prevented removing the last good.
These changes preserve the displayed invariant. In
particular the triple rule has r>=1 and l>=3r+1, leaving
at least one position and at least one good. Positions
used in these rules must be ordinary, not hidden slots.

## 4. Ternary returns

If just one ternary group is touched and U is empty, take
a miss and make the two untested members binary, fixing
the tested one good. This drops V by j-1.

For all other returns choose a touched ternary group,
call its tested member x and the other members b,c.
Take a hit by fixing x defective and b,c good, removing
the group.

* In mode 1 this suffices. The drop is one.
* In mode 2 if U is nonempty choose y in U and also fix
  it good, removing its position. The dense rule has been
  passed so r<l-1. The drop is at most 2+1=3.
* In mode 2 if U is empty another ternary group must be
  touched. Use its tested member as y. Fix y good and
  convert its other two items into a binary group.
  The total drop is 4-1=3.

No answer requires a private inspection. All possible
orientations left by the rules give that answer. In
particular the extra good in mode 2 is a restriction
chosen on a hit, not an additional observation.

## 5. Summation

In mode 1 each real step pays for the potential drop except
for at most one extra unit at each opening. No label placed
in a ternary group can ever return to ordinary use. Its
members eventually become fixed, possibly through a binary
group, with exactly one defective among them. Thus the
openings themselves witness part 1.

In mode 2 only the last two moves in section 4 can cost
extra, at most two units each. Pair each such move with
the opening of the chosen group x,b,c. The fourth label
y either leaves ordinary use forever or ceases to belong
to another ternary group which can no longer be chosen.
It could not have belonged to any earlier counted pattern
since all four labels of such a pattern were permanently
fixed. Opening and return steps use different rules. This
proves both disjointness statements and part 2 by telescoping.

This is a constraint on strategies saving tests. There is
no upper bound here on how many of the patterns may occur.
The argument also does not put them at the same time or
force a common path with [Cross forests](CROSS_FORESTS.md).

## Checks

Run python -B -m unittest test_disjoint_returns. The test
enumerates canonical disjoint group states on at most eight
active labels, every query mask and both modes. It checks
actual input containment, uniformity of the chosen answer,
the potential inequality, terminal condition, and the
four labels at a charged return. It separately checks the
scalar inequalities through 300 residual defectives.
The induction and path extraction are hand proofs.
