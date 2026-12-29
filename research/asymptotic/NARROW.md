# Three ordinary components always suffice

Unreviewed AI-assisted research draft. This revision of
[Pending](PENDING.md) uses the same initial triples, prefix,
cutoff and logical operations as [Collisions](COLLISIONS.md).
The new table has two fewer exceptional states. An ordinary
component here is one in the revised inventory, not an open
gate or a pool already assigned to the entropy calculation.

## Result

Choose this inventory from the start of the terminal comparison.
At any proposed query one can take a private hit whenever
one of the following holds.

* Three distinct ordinary components are touched.
* Two distinct ordinary components and one free item are touched.
* One ordinary component and four free items are touched.

The indicated participants can be assigned immediately with
a credit of .001 in each case. There can be arbitrary additional
positions in the query. For the second and third cases the free
items are distinct and outside the chosen components. Six free
items alone still work by Collisions. All exact single-component
rules with any number of free items remain available in the sense
that every such query has a paid response using the revised table.
The options chosen can differ from the old ones. Premature
assignment costs at most .176 per ordinary component. Only
the original A_0 may use the gate procedures unchanged.

Apply the Pending inequality with Full ports as before, adding
the expected credits on the left and using the new uniform
release bound on the right. Never mix parameters from different
inventories for the same run. In particular old row-specific
discharge costs and scores from Collisions are not asserted here.

## Replacement parameters

Use the following target M and price H. Omit (5,38,56) and
(3,6,20,152,224) altogether. All other entries of Pending
remain unchanged, including A_0, the triangle and the end
of the long arm recursion.

| state | M | H |
|---|---:|---:|
| A_1 | 1.81510 | 2 |
| A_2 | 2.42476 | 3 |
| A_3 | 3.09813 | 4 |
| A_4 | 3.66082 | 5 |
| A_5 | 4.30337 | 6 |
| P_2 | 1.55637 | 2.12671 |
| P_3 | 2.41921 | 3.28175 |
| P_4 | 2.95818 | 4.21715 |
| P_5 | 3.69518 | 5.29910 |
| P_6 | 4.34786 | 6.32250 |
| B = (5,9,14) | 2.32 | 2.987 |

The price of each arm is unchanged. Thus the endpoint extension
payment still cancels exactly, with the mean brackets checked
again. A search using linearized constraints suggested these
parameters. The verification uses only the displayed numbers.

## Product with shared free positions

For a selected position in component i write Z_i and Y_i for the
full and miss masses at tilt t as in Collisions. Let r be the
number of components and j the number of selected free items.
Write Z_f=(q+pt)^j and Y_f=q^j. The homogeneous check uses r
copies of i and **one** set of j free bits. For every positive
t it certifies

    1 + log2(Z_f Z_i^r - Y_f Y_i^r)
      + r H_i - (r M_i + jp) log2 t >= .001.

Use (r,j)=(3,0),(2,1),(1,4). For the mixed test put
u_i=(Y_i/Z_i)(Y_f/Z_f)^(1/r). The weighted product inequality
of Collisions applied to these u_i gives

    Z_f product Z_i - Y_f product Y_i
      >= product (Z_f Z_i^r - Y_f Y_i^r)^(1/r).

Thus averaging the r checks gives the desired mixed inequality.
This accounts for the free positions just once. The two strict
brackets give growth at both ends of the log tilt range, so
minimization gives the required total mean exactly, as in
Collisions. The restriction to a hit of the chosen positions
pays the actual query. At most 177 labels are involved, within
the previous cutoff. No independence is claimed of the final
draw across the components.

## Verification

Run python -B -m unittest test_narrow. This rechecks the mean
bounds, all extensions, 177 small menu rows after containment,
2,460 long rows, the release inequalities, and 6,522 product
rows. The small menu has the same exhaustive submask loop as
Pending with the two obsolete states removed. The changed
table and option caches are isolated for the test. For the
shared-free checks direct convolution gives the whole hit
polynomial before applying the Collisions tangent verifier
with multiplicity one. All parameters and sizes lie within
its error bounds. The proof uses its directed rational checks,
not the search tolerances. As before these are finite checks,
not a verification of the external prefix argument.

See [Two contacts](TWO_CONTACTS.md) for a further reduction.
This leaves interactions with assigned positions and some
two-component tests unresolved.
