# Paying simultaneous contacts by a product inequality

Unreviewed AI-assisted research draft. This extends the comparison
in [Pending](PENDING.md) with the prefix of [Full ports](FULL_PORTS.md).
It reduces the obstruction to queries meeting at most three pending
components and at most five free items. Previously assigned padding
can still be arbitrary. It does not bound the number of such queries.

## 1. Consequences

Use the inventory in Pending, with triangles cleared immediately.
At a proposed test one may select just a subset guaranteeing a hit
and ignore the rest. In particular the following queries need no
premature discharge, even with arbitrary other padding.

* At least four different pending components.
* Three different pending components plus at least two free items.
* Two different pending components plus at least three free items.
* At least six free items.
* Any three pending components none of which are the three
  nontriangle exceptional mask states in Pending section 2.
* Two pending components satisfying the score test below. For
  example two untouched triples work, as do two paths of lengths
  at least three. An untouched triple also works with any A_m
  except possibly A_1 by this test.

A pending component means one entry in the inventory, not the
individual clauses inside it. Free means unassigned, not just
untested in the latest few queries. All rules are optional, and
they can be applied before the fallback at any stage.

Keep the estimate of Pending with the arm term removed as in
Full ports. Add to the left the expected sum of the nonnegative
credits below on selected moves, counting each test once. For
example a hit chosen from four different components earns at
least .008. It also assigns their remaining slots, so the
subsequent inventory and its risks change.

## 2. A local score

Choose one tested position per participating component. A single
free item may itself participate as a one-slot component. Use
positive integer exponents r_i with sum of 1/r_i equal to one.
The table gives lower scores C_i in thousandths for r=2,3,4.
In a row naming a bit mask, the bit is the selected position,
not the entire tested subset. Use Pending's labeling, with the
path of A_m starting at x (bit 1), and b,c bits 2 and 4.

| Type and selection | 2 | 3 | 4 |
|---|---:|---:|---:|
| A_0 | 194 | 394 | 444 |
| A_m, m>0, other than b,c | 50 | 120 | 350 |
| A_1 at b or c | -405 | 122 | 367 |
| A_2 at b or c | 68 | 342 | 454 |
| A_3 at b or c | -95 | 260 | 416 |
| A_4 at b or c | 12 | 313 | 447 |
| A_m, m>=5 at b or c | -58 | 240 | 380 |
| P_2 endpoint | -608 | 157 | 392 |
| P_2 middle | 800 | 300 | 300 |
| P_m, m>=3 | 145 | 300 | 240 |
| (5,9,14), bit 2 | -193 | -6 | 8 |
| Same, other | 320 | 100 | 100 |
| (5,38,56), bit 2 | -1249 | -336 | 45 |
| Same, other | 120 | 100 | 100 |
| (3,6,20,152,224), bit 8 | -811 | -175 | 145 |
| Same, other | 39 | 100 | 100 |

For a free item use r=6 with score 169, or r=8 with score
zero by the eight-free-item calculation of Pending. A selection
works whenever the sum of C_i/r_i is nonnegative. The credit
is this sum divided by 1000. In particular use four exponents
4, or three 4's and two 8's, or two 4's and three 6's, or
six 6's for the first four cases in section 1. The fifth case
uses three 3's. In the last example 194 exceeds 95, the worst
negative magnitude for the stated A_m.

## 3. From identical copies to arbitrary mixtures

For type i write v_i,M_i,H_i for its size, target mean and
price. Fix t>0. Let Z_i be the sum of

    p^k q^(v_i-k) t^k

over its admissible labeled assignments and Y_i the sum for
those missing the selected position. In r_i copies of this
one type the hit mass, before normalizing, is

    Z_i^r_i - Y_i^r_i.

The numerical certificate in section 4 proves for **every** t

    1 + log2(Z_i^r_i - Y_i^r_i)
      + r_i (H_i - M_i log2 t) >= C_i/1000.                 (1)

Write u_i=Y_i/Z_i. Weighted arithmetic-geometric mean applied
to u_i^r_i and to its complement with weights 1/r_i gives

    product u_i + product (1-u_i^r_i)^(1/r_i) <= 1.

Consequently the mixed mass Z = product Z_i - product Y_i
satisfies

    Z >= product (Z_i^r_i - Y_i^r_i)^(1/r_i).

Take logarithms and sum (1) with weights 1/r_i. The single
unit of earned depth is counted exactly once. Writing M for
the sum of the M_i, we have

    1 + log2 Z - M log2 t + sum H_i >= sum C_i/(1000 r_i).

It remains to realize the mean M. The homogeneous checks
strictly bracket each r_i M_i by means of distributions on
its hit assignments. Their normalized log masses therefore
diverge to positive infinity at both tilt extremes. The same
holds for the mixed expression by the product inequality.
At its interior minimum the derivative in log2 t vanishes,
so the mixed tilted law has mean M. Draw all participating
assignments jointly with this law and require the selected OR
positive. Every option certifies the proposed hit. No miss or
projection is needed. The entropy identity from Pending now
gives the claimed credit.

Only the total target of participating components is used in
the martingale. None survives this move as pending. Use 300
in place of 100 in the cutoff proof of Pending. Every listed
selection involves at most 236 positions (four of the largest
states). If using other exponent combinations, impose the same
size cap. The layer and cumulative error estimates are unchanged.

## 4. Arithmetic

Run python -B -m unittest test_collisions test_pending.
For each of 2,188 single-position choices the test considers
three homogeneous multiplicities. It computes the mass and
weight moment by raising integer polynomials evaluated at a
rational tilt to powers, subtracting the all-miss contribution.
It separately checks six free items. Floating point proposes two
tilts only. The two distributions have means strictly bracketing
the target. Linear interpolation of their log mass minus their
own mean times log tilt, plus the depth and price, gives the
certified lower score. To see (1) for every t, each of the two
log mass tangents is a lower bound by convexity in log2 t.
Interpolate those lines with the same weights. The resulting
slope is exactly r_i M_i.

As in Pending, the product parameter proxy differs by less
than 10^-19. With at most 236 positions the relative product
error is below 2*10^-16, also on the direct sum over the
nonempty hit event. The conditional mean error is below
10^-12 and the logarithm error below 2^-43 before multiplication
by the mean. The absolute coordinate errors are below 10^-10
for the accepted tilts in [.01,100]. The test checks mean
separations exceeding 10^-8 and cross-product margin exceeding
10^-7, with score magnitudes below 10 after
subtracting the desired lower bound. The finite part proves
these numerical inequalities, not the earlier asymptotic
dependencies or sublinear discharge.
