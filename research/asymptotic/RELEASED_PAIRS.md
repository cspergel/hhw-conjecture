# Pairs released by a positive partner

Unreviewed AI-assisted research draft. The obstruction in
[Price conflict](PRICE_CONFLICT.md) allows no projection of
the assigned exterior. Here a change in that exterior buys
further depth. Use [Two partners](TWO_PARTNERS.md) with
its original prices. This does not settle the asymptotic
question.

## 1. Local rules

Take a waiting x,b,c with assigned partner y. Count disjoint
positive pairs on unlinked assigned positions outside the
current query. Require that after imposing y defective they
become isolated, before using the common total. In particular
all other clauses using their positions may contain y. The
positions need not be isolated when y is good. Call these
released pairs. An arm is a released pair v,r with a further
positive pair y,v. Do not count publicly fixed positions.

Use any applicable row in place of the old operation. Remove
its previous counts. The gains are in expectation.

| Operation | Sufficient condition | Gain |
|---|---|---:|
| x alone | one released pair | -.0009 |
| x alone | two released pairs | .070 |
| x with one unlinked assigned pad | two released pairs | .010 |
| b with y | four released pairs | .028 |
| Retire without using any query | four arms | .030 |

In the last row ignore any proposed test when identifying
pairs, retire first, and take a new optimal tree on the
resulting public problem. The same rule applies to c as
to b. Every row retires this waiting group.

Even the first row pays for itself. Increase the opening
credit .0003 in Two partners to .001. Its endpoint factor
1.0009 was checked there on a grid of spacing 1/64. For
the opening alone the largest output exponent width is three
(including direct assignment), so the chord factor is below
1.00014, and 1.0009/1.00014 > 2^.001 with room for rounding.
Other operations do not need this stronger estimate. A
waiting group can spend this credit only once. Equivalently
keep .001 N and subtract .0009 per use of the first row.
This accounting cannot be added to a second use of the same
opening credit.

## 2. Proof

Use M=1+z, V=M^2, L=M+1, U=V+L, D=B+z A. Upon publicly
requiring y defective, each released pair changes its mass
from z L to 2z M by projecting one endpoint. Use the
pendant lemma on the logical family, after the restriction.
Thus write h=2M/L for the factor per pair. It includes
one booked depth and one booked defective. Apply projections
successively, using the same feasibility and good-item buffer
as in Two partners. Assign the remaining endpoints.

Redraw y and the selected pairs. Hold the rest of the
exterior fixed unless specified. The exterior mass ratio w
at y defective versus good is at least z, allowing infinity.
With n arms it is at least z(L/M)^n, since y good forces
each v defective, giving at most z M per pair instead of z L.
No additional clauses at y can reverse this estimate. All
comparisons below are affine in w after clearing the exterior
denominator, so a common prediction at the lower bound and
infinity covers every allowed exterior.

For x alone assign directly on a hit. A miss forces y
defective. Project the remaining b,c and the n released pairs.
In the convention 2r J+2(1-r)K >= factor times I, the row is

    (I,J,K)=(B+w A, (1+w)V, 2w M h^n).

For x with a pad redraw that pad, keeping y at its old value.
A miss again forces y defective. If y is defective, the pairs
are already isolated for every pad pattern at this y value.
Hence if both pad values are allowed use

    (M A, M U-L, 2M h^2).

Otherwise one only needs (A,U,0) or (B,V,0), since y good
forces x defective. The projections are performed only where
the query actually forces y defective, regardless of private
knowledge about y.

For b with y, on a hit impose y defective and project the
four pairs. On a miss y and b are good and x defective.
The row is

    (B+w A, w U h^4, M).

Finally for four arms, with no query, choose publicly between
direct assignment and imposing y defective followed by the
four projections. With reference probability r on the latter
the desired comparison is

    r w U h^4 + (1-r)(V+w U) >= 2^.030 (B+w A).

There is no test factor here. On each restricted family the
old height dominates the new height plus booked depths.
Charge the disclosure of the public option as in Singleton
projection. For all rows the mass comparisons give the
stated expected scores at zero mean change by the same
public convexification. Only boundedly many positions change.
The analysis concerns height on the whole public family.

## 3. Checks

Run python -B -m unittest test_released_pairs test_two_partners.
Use the Two partners interpolation proof with spacing 1/128
on [-24,4] for these new rows. After clearing L powers
the output exponent width is at most four for the first
row, at most seven for all others. The respective chord
factors are below 1.00007 and 1.0003. The endpoint factors
.9995, 1.052, 1.008, 1.021 and 1.022 suffice including
the earlier power tolerances. The test also checks the
mass of up to four arms by summing assignments. On both
tails retain all assigned values and use direct assignment,
with equal predictions for any actual test. No extra
restriction or projection is needed there since the full
group mass ratio is at least eight. These are finite
checks of the calculation, not of the entire height proof.
