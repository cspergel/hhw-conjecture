# A conflict between three price requirements

Unreviewed AI-assisted research draft. This concerns an
attempt to add the last singleton case to the paid tests
of [Two partners](TWO_PARTNERS.md). It does not show a
loss in actual decision-tree height. The asymptotic question
remains open.

## 1. Scope

Keep the fresh triple mass T of Two partners. Try to price
a waiting triple x,b,c triggered by x OR y by two universal
positive masses A,B according as the assigned partner y is
defective or good. Multiply prices for several groups. Even
allow arbitrary functions of odds z, and a menu of such
prices. Ask that each available price work in **all** old
assigned exteriors, and with two copies of itself.

Use the supporting mass inequalities of Two partners. Allow
all assigned items to be redrawn. Use these moves:

* Open a fresh group with x,y. On a hit choose a price or
  assign outright. On a miss keep the pair or project it.
* Test x alone on a waiting group. Assign the group. On
  a miss allow projection of the remaining pair.
* Test b,b',t on two waiting groups, with t unlinked. Assign
  both groups. On a miss allow projection of either or both
  companion pairs by deleting the private endpoints c,c'.

There are no other reductions in this calculation. Allow
arbitrary reference probabilities on answers and on public
choices. The requirement is that reference-averaged output
mass (including depth) be at least input mass divided by
C=1.00004. This even allows just over .00005 bits of loss
per query. **No nonempty menu works.** In fact direct
opening alone fails too. The obstruction uses three different
local inputs. It does not require these inputs to occur in
one tree, nor show that they can. This qualification matters
for approaches pricing groups by the surrounding clauses,
restricting reachable states, or keeping groups after these
tests.

## 2. Calculation at a single odds value

Set z=.1838254, M=1+z, V=M^2, L=M+1, U=V+L, G=V+z U,
H=M+z L. Cancel one z per triple throughout. Write D=B+z A.
A reference average never exceeds its largest possible term.
We use this necessary condition only, so no common prediction
across exterior values is needed in this proof when comparing
whole mass sums.

First give both waiting groups bare partners and take t free.
The input for b,b',t is M D^2. Before the depth factor, the
hit and miss outputs are M G^2-H^2 and H^2. Projecting on
a miss replaces H by 2z L < H per selected group. Hence

    D^2 <= 2 C max(G^2-H^2/M, H^2/M) < d^2,
    d=2.06055.

For an exterior with mass ratio w at y defective versus good,
divide out the good exterior mass. At a return to x the input
is B+w A. The hit gives 2(1+w)V. The miss forces y defective
and gives at most 4w M since 2M>L. Consequently

    B+w A <= R = C max(2(1+w)V,4w M).

Take w=1.45032923... as constructed below. Finally open a
fresh triple against y with ratio v=.26467427... . Since
z<v<w, setting theta=(v-z)/(w-z) gives for **every** price

    B+v A = (1-theta)D + theta(B+w A)
          <= (1-theta)d + theta R.

The opening input is (1+v)T. A miss forces y good. Including
the query depth, even the best public choice satisfies

    C max(4M, 2(V+v U), 2[(1-theta)d+theta R]) < (1+v)T.

This contradicts the requirement at the opening. The argument
also excludes mixing types in advance by public randomness,
provided each type has the two universal return guarantees.
The check uses only T>3.744455 at these odds.

## 3. Finite exteriors

Attach y by a positive pair to a center. Give the center a
list of neighbors with respectively k_i private leaves. All
edges are positive pairs. With the center removed each neighbor
is defective with tilted probability z/(z+(z/M)^k_i). Write
P for their product. The center is defective with probability
z/(z+P) before attaching y. The ratio at y is z+P, multiplied
by M/z if y also has one private leaf. Use these lists.

| Ratio | Leaf counts | Extra leaf at y |
|---|---|---|
| w | 1,1,1,1,1,2 | yes |
| v | 0,1,3,3 | no |

Run python -B -m unittest test_price_conflict. It enumerates
both exterior trees and the two-group test, checks the exact
rational inequalities and uses the earlier interval logs for
T and C. In particular no root finding or extrapolation in z
is needed. Unlike [Two-test limit](TWO_TEST_LIMIT.md), none
of these tests is the three-item query with one companion
and two unlinked pads. That earlier obstruction is separate.
