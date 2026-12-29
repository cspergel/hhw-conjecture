# Singleton tests and a choice of projection

Unreviewed AI-assisted research draft. Use the inventory and
comparison of [Two partners](TWO_PARTNERS.md). This removes
all singleton charges except some returns to the original x.
The asymptotic conjecture remains open.

## 1. Rules

A waiting positive triple x,b,c has the trigger x OR y from
an earlier positive pair test. The partner y is assigned.
Call b,c companions. As before, simplify publicly fixed bits
and use positive clauses before imposing the common total.

* **Any singleton b or c earns .060.** No further condition
  on y is needed.
* A singleton x earns .060 if y has at least three private
  neighbors. These are distinct assigned items v, each
  occurring only in its positive pair y,v.
* A test containing x earns .008 if y has a cover as defined
  below. Other tested positions may be ignored.
* On b,t,u as in [Companion miss](COMPANION_MISS.md), suppose
  the negative child tests c alone. The test is paid without
  loss if y has a cover avoiding t,u.

A cover consists of one assigned item or two sets of three
assigned items, excluding y. Every assigned clause containing
y must contain the single item, or in the second version
contain at least one of the two sets in its entirety. The
sets can overlap. There is no bound on the number of clauses
or on the other occurrences of cover items. Such items can
even be partners of other waiting groups. If there are no
other clauses at y, use the optional case in the proof.

Use a rule instead of the previous operation, removing its
old counts and adding just the stated gain. Each rule retires
the selected group. On a guaranteed hit there is no other
charge or gain, even if other groups were touched. As always,
the gains are lower bounds in expectation at each operation.

## 2. A companion alone

Use z,A,B,U,V,L,M,D=B+z A,H=M+z L as in
[Bare returns](BARE_RETURNS.md). For the singleton b
require a negative answer. On that branch x,c is a positive
pair and c occurs nowhere else. Use either of two public
options.

1. Assign x,c subject to the pair and trigger.
2. Delete c and book one defective and one depth using the
   [pendant lemma](PENDANT.md). Assign x, still subject to
   the trigger.

Reconsider y as well. When it is forced defective by the
remaining assigned values, the input mass is A and the
output masses after cancelling the usual z and the forced
partner factor are L and 2M. When both values are possible
the three masses are D, H and 2z L. Indeed at y=0 the
projected mass after cancellation is 2z since x is forced.
The actual singleton depth is still to be counted.

For every z choose a reference probability r of projection
that satisfies both inequalities

    2[(1-r)L + r 2M] >= 2^.060 A,
    2[(1-r)H + r 2z L] >= 2^.060 D.

The choice can depend on z, not on whether y is forced.
The check below verifies these simultaneously.

The real public projection decision can depend statistically
on private data. The same negative child has height at least
each option's depth booking plus the respective remaining
height, hence at least any average of the two. Charge the
information in the decision. Specifically normalize the
output word masses with the indicated reference weights
and the factor two for projection. The negative log of the
reference probability bounds the cost of revealing the
option in expectation, with the entropy of the choice
included in the joint word and option entropy. This is the
log-sum argument of Three labels. Public convexification
then gives the claimed gain at zero mean change. No charge
is taken for a private decision without accounting for its
disclosure. The projection uses the whole reduced logical
family, not a single privately selected subfamily.

## 3. Bounds on the partner odds

Write w for the ratio of exterior masses at y=1 and y=0
including the factor z for y, before multiplying by A or B.
A zero denominator means the forced case. With three private
neighbors, redraw y and these neighbors. A good y requires all
three defective, while at y=1 they are unrestricted. Hence
w>=M^3/z^2, allowing infinity. On an x singleton force a miss,
set y defective and project b,c. Its output with both depth
factors is 4w M against B+w A. The checks use the lower
endpoint and infinity.

For a cover, redraw y and its witness items. On the checked
interval A>=B. Each witness which is itself a partner carries
an additional independent factor B at zero and A at one from
its own unchanged group. Before conditioning on the remaining
assigned clauses, witness bits are thus product bits with
probabilities at least z/M of being defective. Clauses avoiding
y restrict this product to an increasing event. Conditional
on this event, the probability of hitting the witness or
hitting both sets is at least

    s=z/M  or  s=(1-M^(-3))^2,

respectively. This uses positive association of increasing
events for independent bits. For a short proof, condition
on the last bit. The conditional covariance is nonnegative
by induction and the two conditional expectations are
increasing functions of that bit, hence also have nonnegative
covariance. Apply this twice for the two sets and conditioning
event. Hitting the required sets suffices for every clause
at y, so z <= w <= z/s. With no such clauses w=z.

Require a private hit at x, assigning the other two positions.
The comparison reduces to

    2(1+w)V >= 2^.008 (B+w A).

This is affine after moving all terms to one side, so only
the endpoints are needed. No availability of a free or
independent witness under the actual starting law is assumed.

## 4. A later singleton c

In the last rule reconsider t,u as well, neither of them
linked. On a miss require x defective and c good. Consume
the following singleton for a known miss. At t=u=0 use
the w bounds of section 3. Monotonicity ensures each allowed
assignment on y and the witnesses there remains available
for all three other padding patterns. This gives the row

    I=(B+w A)V, J=(V+w U)V-(M+w L), K=2(1+w)

with 2r J+2(1-r)K >= I using a common hit prediction r.
Any remaining patterns have positive padding and require
only 2r U >= A and 2r V >= B. If t=u=0 is impossible
these last comparisons are enough. The actual next query
is used once. No subsequent singleton is assumed unless
specified in the tree.

## 5. Arithmetic and transfer

Run python -B -m unittest test_singleton_projection test_two_partners.
Use the interval argument of Two partners with spacing 1/128
on [-24,4] in log2 odds. After clearing positive denominators
the exponents in a numerator have width at most 11. The
chord factor exp(121 ln(2)^2/(8*128^2)) is below 1.00045.
For the first three rules the numerators have width at most
nine and this factor with 81 replacing 121 is below 1.0003.
The endpoint factors are 1.043, 1.043, 1.0063 and 1.0008
respectively. The downward power errors are below 10^-12
relatively on these positive sums. Strict margins cover
rounding.

Outside the grid, for the companion alone use direct
assignment after a miss. For the cover return force x
defective, retaining old padding. Each of the group masses
is at most 1/8 on the low tail and at most 8 sqrt(z)
on the high tail. These bounds give the required gains
from the respective full masses 2L or 2M and 2V.
For three private neighbors use 4M against A+B z^2/M^3
on both tails. In section 4 on the tails ordinary direct
assignment at prediction one half suffices without using
the extra test, since each full mass already exceeds the
debt factor. Retain all previous height and stopping rules.
The number of changed items and groups per step is bounded
by an absolute constant, so a larger constant buffer if
needed preserves the O(n^(2/3)) error. These tests check
the finite inequalities, not the full comparison.
