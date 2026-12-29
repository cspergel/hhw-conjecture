# A companion tested with its own partner

Unreviewed AI-assisted research draft. Use [Two partners](TWO_PARTNERS.md).
This uses up to two actual queries in the current tree. It does
not settle the asymptotic conjecture.

## 1. Result

Let x,b,c be waiting, triggered by x OR y. Consider the test
b OR y, with c interchangeable with b. Replace the old charges
and gains of the processed operations by a flat cost of **.014**
in the height comparison. The cost can be replaced by **zero**
under any of the following conditions.

* The assigned partner y has no further clause.
* The negative child tests c alone.
* The positive child tests **any set meeting {x,b,c,y}**.

Use simplified queries after dropping explicitly fixed goods.
A known positive query can be consumed for a hit if actually
present. Require the indicated child query to be in the tree,
without inserting any test. No later contact is assumed. In
particular the last rule does not cover an arbitrary delay.

## 2. Three paths

Reconsider y. Use M=1+z, V=M^2, L=M+1, U=V+L, D=B+z A,
G=V+z U. Use A,B and T as in Two partners, cancelling one z
per group. The input is A if y is forced, D if optional.
A pair of conditional outputs (a,b0) gives a if y is forced,
z a+b0 if optional. This notation conditions on y=1 and y=0
respectively, with the exterior weight of y removed.

Use a reference distribution on three public paths. The
first is the initial miss, yielding (0,M) since y and b are
good, x defective and c free. The others start with a hit.
Include a factor two for the first query on **every** path.
In the following list outputs already include any further
depth factors. A duplicated path just means two alternatives
suffice.

On the initial hit both x OR y and b OR y hold. For y good
both x and b are forced. The basic two hit choices are

    direct      (U,z M)
    project x   (2V,2z M).

For projection use [Star lift](STAR_LIFT.md). The replacement
constraint from x,b,c and x,y is b,c,y, implied by b,y.
Thus b,y remains and c becomes free. This works even with
arbitrary other clauses on y. These rows give the flat rule.
For bare y keep just the optional comparison. If the negative
child tests c alone, on the initial miss require c good and
use (0,2) instead, consuming the second query on that path.

For the positive child inspect its test. Use the following
list in order, consuming that query on each retained hit path.

* Contains y. Require y defective, giving (2U,0).
* Contains at least two of x,b,c. Guarantee a hit on those
  two, giving at least (2(U-1),2z M).
* Tests x or b alone. Use both second answers. A second miss
  forces y defective and leaves an isolated positive pair
  which we project. The two outputs are (4M,0) and (2V,2z M).
* Tests c alone. Require c good, giving (2L,2z).

Remaining cases select one member plus extra items. The
first miss of b,y always keeps its original output (0,M)
in these cases, leaving any additional groups untouched.

## 3. Guaranteed second hits

For extras selected from the second test let (i,j,k) give
input, full output, and an upper bound for missed output on
the extras. Put e=0 for selecting x or b, e=1 for c. Require
a second hit via that selection and the chosen extras. The
conditional hit outputs including second depth are at least

    (2(U j-L k), 2z(M j-e k)).

Multiply both initial input and first miss by i. Any other
items in the second test can be ignored. Assign all selected
groups on this second hit. Write C=max(A,T) and use profiles
(C,U,L) or (B,V,M) for a single other group, with the latter
allowed only for a waiting group. A forced selection can only
lower the miss. Use all applicable rows with one prediction.

For x or b take a single assigned pad (M,M,1) or a member
of another group using its profile. For c the following
choices suffice.

| Extras | Profiles |
|---|---|
| One fresh member | (T,U,L) |
| Two assigned pads | (V,V,1) |
| Two members of one group | (C,U,1) or (B,V,1) |
| Members of different groups | componentwise product of profiles |
| Member and assigned pad other than its own partner | (M i,M j,k) from its profile |
| Waiting member and its own partner | see below |

For ordinary pads, redraw them also. Sum separately at each
y value holding the remaining exterior fixed. A pad that is
another untouched group's partner carries B at zero and A at
one, where A>=B on the checked interval. The fraction with
all pads good is at most M to the negative number of pads,
by monotonicity. The exterior ratio at y defective versus
good is still at least z. Thus the same lower bounds hold
after normalizing the padding sums and testing both endpoints
of the y ratio. No pad in this argument controls a selected
group. When a partner of a selected group is present use
the last row instead if needed.

For the last row redraw y and that other partner y'. Their
allowed patterns form an increasing family. If 00 is possible
all patterns occur and use (D,G,M), since a miss requires
y' good. Otherwise pair 01 with 11 if 01 is present, using
(A,U,0) and optional y. A remaining 11 uses the same profile
and forced y. A remaining 10 needs only the forced y row
with (B,V,M). This accounts for correlated partners.

## 4. A companion c with exactly one extra

For c and one assigned pad t, or c and one other waiting
member, allow both outcomes on the second test. On a second
miss c is good and the triangle of positive pairs x,b and
x,y and b,y remains. Project x by Star lift, leaving b,y.
The conditional outputs are (2M,2z) before the second test
factor. Optionally project b too by the pendant lemma, giving
(4z,4z). No free factor for y is included in those pairs.

With one waiting member hold its partner fixed, using
(i,j,k)=(A,U,L) or (B,V,k), now with the exact missed mass
k=0 for its original position in F or M for its companion
in F. Assign that group on either second answer. Use the
second hit formula of section 3 with e=1. On the second
miss take twice k times the triangle outputs, projecting
once if the other selection is its group's original position
and twice if a companion.

With one assigned pad t, redraw it as in section 3. Write
p1,p0 for its good mass fractions conditional on y defective
or good. Each lies in [0,1/M]. The normalized second miss and
second hit outputs respectively are

    (4M p1,4z p0),
    (2(U-L p1),2z(M-p0)).

Use one projection on the triangle. Test endpoints independently
in both fractions and at forced or optional y. The comparisons
are affine separately after clearing denominators. If t is
another waiting partner now fixed good, retire that F at no
cost as in Distinct partners, without counting another gain.

These cases exhaust extras. If there are at least two, take
two assigned pads, two group members, or one of each. The
first two sections also handle tests that could otherwise
combine y with such extras.

## 5. Arithmetic and height bookkeeping

Run python -B -m unittest test_partner_next test_two_partners.
On [-24,4] in log2 odds with spacing 1/64 the verifier seeks
three reference probabilities by polygon clipping. It checks
their nonnegativity, sum and every inequality at **both**
endpoints with rational arithmetic. The floating search can
fail to find a witness but cannot certify a bad one. Rows
contain the input and the three depth-adjusted outputs.
Apply the interpolation proof of Two partners. Output
exponents have width at most seven, at most four in the flat
case. Hit differences expand with nonnegative coefficients
since they drop missed words. The chord factors are below
1.00072 and 1.00054 respectively. Endpoint factors 1.0013
and .991 cover rounding and the stated guarantees. On the
tails just use the initial query with equal predictions
and full assignment, retaining assigned values and ignoring
any second query.

The public reference path may specify a projection option
as in Singleton projection. Include its disclosure cost,
using the joint entropy of path and assigned words. For
paths following the actual tree take no projection until
after the last used query. A required subset hit restricts
the public family on that path. Leave every unused group
in its old state except for partner changes, so its current
mass is included in the calculation. Resume with an optimal
tree after the block. The paths change boundedly many items
and groups, as required in the public mean comparison. These
checks concern the finite tables only.
