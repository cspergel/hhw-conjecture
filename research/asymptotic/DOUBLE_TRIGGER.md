# Two triggers with one partner

Unreviewed AI-assisted research draft. Use [Two partners](TWO_PARTNERS.md)
with the [fresh pair](FRESH_RETURN.md) and the companion
singleton of [Singleton projection](SINGLETON_PROJECTION.md).
Here is a new policy, independent of any assumption about
the next query. The asymptotic conjecture remains open.

## 1. Result

The query b,y on a waiting triple x,b,c triggered by x,y
can be removed from the charges. After a hit one may
leave the group pending with **both** x,y and b,y positive.
There is no condition on when or how this group is revisited.
Arbitrarily many such groups can coexist. The proof pays
interactions among them and with the earlier groups. This
avoids the restriction on intervening tests in
[Through assigned](THROUGH_ASSIGNED.md).

Use the height lower bound of Two partners unchanged, with
its original opening credit and its treatment of ordinary
charged groups. After fixed bits are simplified the only
remaining charged tests in this policy have these forms.

* The original x of an ordinary waiting triple alone.
* A pair with one ordinary waiting member and an unlinked
  assigned pad, or with one member of each of two ordinary
  waiting triples.
* An ordinary companion with two unlinked assigned pads.

The list is a necessary condition for a charge, not a claim
that each such query must lose. A newly pending group of
the type below incurs no C or R entry. Some earlier optional
improvements use redraws of exterior witnesses or inspect
later tests. We do not require those improvements here.

## 2. Inventory and priority

Call the new group double. Its three members still have
their positive triple. Call x,b pivots and c the tip. The
assigned partner y is distinct across **all** ordinary
waiting and double groups. Unlinked now excludes both kinds
of partners. The new target weight and debt are

| Condition | Target | Debt |
|---|---:|---:|
| y defective | 1.28 | 2.37976 |
| y good, forcing both pivots | 2.12 | 1.16081 |

Retain the old A,B,T,U,V,L,M,D,G notation of Two partners
and Partner next. Thus M=1+z, L=M+1, V=M^2, U=V+L,
D=B+z A, G=V+z U. Set

    a=2^2.37976 z^.28, h=2^1.16081 z^.12, R=a+h, S=U+M.

A double group in either state has the usual common z removed.
When reconsidering y too, cancel **another** z. For y defective
it comes from y. For y good it comes from the second forced
defective. The normalized inputs are then a and h, and full
word sums U and M. Outside restrictions on assigned bits
are still positive clauses with fixed bits. Thus when
redrawing y, we need only the defective row alone and the
sum of the two rows. Write these as the active and optional
rows. For several y use the actual increasing family on them.
Never assume that partners are independent after conditioning.

Apply the double rules before any ordinary rule, including
when only the partner is tested. Outside these rules leave
all double partners fixed in private redraws. In particular
an assigned observation avoiding them can change their
posterior without changing their values. No new public
condition forces a double partner good in a retained group.
A test including that partner is handled by a hit rule
retiring the group. A guaranteed hit on a subset consumes
the query without processing other items. On ordinary
queries avoiding every double group and partner the old
bounds apply conditional on the retained values. Recheck
the priority if processing a query in stages.

## 3. Creating the group

On b,y reconsider y. Use the rows

    (A,X,0), (D,Y,M)

with 2r times the hit entry plus 2(1-r) times the miss
entry against the input, as in Two partners. A miss forces
x defective and leaves c free. The three choices of (X,Y) are

    (a,z R), (U,G-M), (2V,2z L M).

These are deferral, full assignment, and projection of x
then assignment as in [Partner next](PARTNER_NEXT.md).
Only the first creates a double group. The same choice
must work on both rows at the given z. The projection uses
[Star lift](STAR_LIFT.md). The constraint b,c,y left by
deleting x is implied by b,y.

## 4. Next touch of any double group

Retire every selected double group, assigning all its
remaining positions after any projections. Reconsider its
partner. Assign other selected groups in full. Use the
following order.

1. If a double partner is present, force a hit through it.
   The doubled output is 2U on both active and optional
   rows. This pays even if other groups are also touched.
2. If two members of one double group are present, guarantee
   a hit on them. The hit outputs before depth are at least
   U-1 and U-1+M on the two rows.
3. If a pivot is present, use the pivot rules below.
4. Otherwise select tips. Three or more need only three.
   The cases of one and two tips are below.

A pivot alone has rows (a,V,2M) and (R,V+M,2M). A miss
forces y defective and permits projection of the isolated
remaining pair. With another double member use just the
pivot and the other member for a guaranteed hit. With no
other double member but an extra item, require a hit on
the pivot and one assigned pad or one other group member.

Here are conventions for all guaranteed hits. For selected
extras let (i,j,k) give their input, full output and an
upper bound on their miss. For one pivot or tip use

    (a i, U j-L k, 0), (R i, S j-(L+e) k, 0)

with prediction one, e=0 for a pivot and e=1 for a tip.
For one ordinary waiting or fresh member use (C,U,L) or
(B,V,M), where C=max(A,T). For two ordinary groups multiply
profiles. For one assigned pad use (M,M,1). When redrawing
such a pad hold the rest fixed. Conditional on y its good
fraction is at most 1/M even with an untouched ordinary
group on that pad, since A>=B on the grid. The weight
of the exterior at y defective, excluding the y factor,
is at least that at y good. Thus one may use the same
miss bound in each state and then compare the active
and optional sums. A pad linked to a selected ordinary
group needs separate treatment below.

## 5. A single tip

For a singleton tip require a miss, giving L and L+1.
On a tip miss the pivots and partner form a positive
triangle. Project one pivot as in Partner next or project
both in succession. In the two individual states (active,
forced), the replacements for the miss masses (L,1) are

    (l,m)=(2M,2) or (4z,4).

For an exact query, meaning all items are accounted for,
use both answers. For extras with exact profile (i,j,k)
the rows are

    (a i,U j-L k,l k), (R i,S j-(L+1) k,(l+m) k).

If all extras are assigned, redraw one pad and hold the
others fixed. Include all the pads in the answer. With
p,q the conditional all-good fractions at y defective
and good, the active hit and miss are U-L p and 2M p.
The optional hit and miss are S-L p-q and 2M p+2q.
Here we project once. Check p,q in [0,1/M] at their
endpoints independently. If another pad hits both fractions
are zero. No matter how many pads occur only one is redrawn.

With a fresh member select it for a guaranteed hit together
with the tip, using (T,U,L). With members in two other
groups select one in each and guarantee a hit with the tip.
For a whole other triple just answer positive on that
triple, leaving the double group alone and counting nothing.

This leaves one ordinary waiting group with one or two
members tested and possibly assigned padding.

* For just one member without padding, use the exact rows
  with (A,U,L), and (B,V,0) for its original position or
  (B,V,M) for a companion. The public position determines
  which simultaneous comparison is needed. Either projection
  count is allowed, common across the rows.
* For the other cases when log2 z <= -336/128, keep all
  assigned pads fixed and use the exact rows, projecting
  once. If a pad hits, the missed mass is zero. For two
  members the group's missed mass is one or zero. The
  checker uses C in place of A as a conservative input.
* Above that cutoff, two members use a guaranteed hit on
  the tip and these two, with (C,U,1) or (B,V,1). One
  member plus a pad other than its partner uses the same
  hit rule with (M i,M j,k) from the single-member profile.
* If the pad is that group's partner y', reconsider both
  y,y'. When all four patterns are allowed use (D,G,M)
  on the optional row, with M an upper bound since a miss
  requires y' good. Otherwise pair 01 with 11 if possible
  in order y,y', using (A,U,0) on the optional row.
  A remaining 11 uses that profile on the active row.
  A remaining 10 uses (B,V,M) on the active row. This
  case too uses a guaranteed hit. Other pads can be ignored.

## 6. Two or three double groups

For a tip record (input, full, miss, projected miss) in the
individual states as (a,U,L,2M) and (h,M,1,2), using one
projection. For a pivot the miss entries before projection
are L and 0. For a specified partner pattern multiply
the entries over groups and sum over allowed patterns.
For two partners there are five nonempty increasing families.
The two asymmetric cases agree for two tips. For three
partners there are 19 families. The common z cancellation
of section 2 holds pattern by pattern.

For a pivot with another member from a second group, bound
the second miss by the tip miss and require a hit. Also
require a hit on three tips if available. For two tips
and members of at least two ordinary or fresh groups use
one member from each of two such groups and the tips for
a guaranteed hit. Multiply by the ordinary profiles before
subtracting the joint miss.

Otherwise on two tips keep all assigned padding fixed and
use exact answers. Project once in each triangle on a miss.
Write (u,v,w,l) for the summed two-tip profile. Use

    (u i,v j-w k,l k)

for the remaining extras. For pads alone (possibly none)
use i=j=1, k=0 if a pad hits and 1 otherwise. With one
further group use the profiles of section 4, replacing
the miss entry by its actual value, including zero for a
hit on padding. With two tested members of that group
the missed mass is one or zero. The code uses C whenever
either A or T suffices. A whole further group again gives
a known hit.

## 7. Checks and transfer

Run python -B -m unittest test_double_trigger test_partner_next
test_two_partners. In test_double_trigger each interval in
log2 odds of width 1/128 in [-24,4] has one common prediction
per query type at its endpoints. The endpoint factor is
1.00065. For the opening and the exact single-member returns
one public option suffices across each interval. After
expansion, outputs are sums of powers with nonnegative
coefficients of exponent width at most eight. For example
the two-tip plus two-group hit is full minus a coefficientwise
subset and has degree at most eight. The chord factor in
Two partners is below 1.00024 here. Its power tolerance
applies as before. In the deferral output a and h occur
with positive signs. Upper bounds C on the input remain
maxima of log convex functions.

On either tail direct assignment suffices at creation with
equal predictions as in Two partners. At a later double
contact one may silently assign just one double group at
its old partner value and resume before using the query.
Indeed U>=a and M>=h on both tails. Below 2^-24 both
prices are below one. From z=16 upwards a<6 sqrt(z) and
h<3 sqrt(z), so the full masses suffice. Silent retirement
does not force any new good partner. This is a separate
public option in the supporting calculation.

Apply the entropy and public mean argument of Two partners.
On a miss with many assigned pads, a possibly long list
of ordinary partners may be revealed good. Keep their
assigned records and private F states, then retire those
groups one by one at zero cost using the .21 law as in
Through assigned. No such public fixing affects a retained
double group. Each operation changes boundedly many values
and targets. Each deferral advances one ordinary group
to double at most once. Both new targets are strictly
inside their feasible weight intervals, with bounded debts.
Hence the same constant-buffer and report proof gives
O(n^(2/3)) error. No entropy comparison needs the tree
to return by a particular time or even before stop.

The finite checks include word enumeration for the two
states and all three-tip partner families. They do not
certify the global entropy comparison or control the
remaining single, pair and three-item charges.
