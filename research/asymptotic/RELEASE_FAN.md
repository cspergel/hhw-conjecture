# One hub releasing several leaves

Unreviewed AI-assisted research draft. This extends
[Center lock](CENTER_LOCK.md). Under the new policy one hub
can release at most three branches of the direct persistent
kind defined below. Other kinds of release remain open.
The asymptotic conjecture is not settled.

## 1. Two more ways to restrict an answer

Write 1 for defective. Use assigned, unlinked, publicly
unfixed vertices, all distinct. All displayed edges are
positive pairs. A hub d supports k branches

    d - u_i - v_i - w_i.

The centers v_i may be subject to arbitrary additional
positive clauses. On setting d=1, the only remaining
constraints involving u_i,w_i must be their displayed pairs
with v_i, ignoring redundant supersets. In particular we
allow other clauses through d. Use the explicit positive
clauses before imposing the one total.

* With k=2 or 3, a test containing d can be answered by
  restricting d to 1. The net gains are at least log2(6/5)
  and log2(11/7) respectively.
* With k=3 also allow a partial branch d-c-b, with c subject
  to the same condition as u_i and arbitrary extra clauses
  on b consistent with those conditions. A test containing
  **b** can be answered by restricting **b** to 1 at no loss.
  This test need not touch d or the three complete branches.

As in Center lock, use one applicable restriction per real
test after skipping known answers, before ordinary processing.
Choose publicly, for example preferring largest guaranteed
gain with fixed tie breaking. Do not also claim the gain of
a displaced operation. Only the selected defective is fixed.
Other tested positions and pending groups may be ignored.
Use these moves whenever applicable along with Center lock.
No swap of a pending partner is allowed.

## 2. Layer proof

Hold all other values and the exact weight on the displayed
vertices fixed. Write P,Q for the numbers of words with
the selected bit one and zero. A uniform redraw among P
words earns at least log2(2P/(P+Q)) as in Center lock.
This changes at most twelve assigned positions and preserves
the discrepancy identically. We show the ratios on every
nonempty layer. It is enough to check linear inequalities
in P,Q, so lower bounds on P and upper bounds on Q suffice.

For the hub rule let F be the permitted center vectors when
d=1, taking all u_i,w_i to be 1. This is an increasing
family on k bits. At d=1 the pair conditions alone on the
remaining positions suffice once the center vector is in F.
At d=0 each u_i must be 1 and the vector must still belong
to F by monotonicity. Relax all remaining restrictions there
except the displayed pairs and membership in F.

For the remote rule instead define F with d=1, b=0 and
all connectors and leaves (including c) set to 1. At b=0
the same argument bounds the count above by using F and
the displayed pairs alone, for either d. At b=1 use only
d=1 and center vectors in F. Every such vector permits all
connector and leaf choices satisfying the displayed pairs:
raising b preserves the exterior constraints, and c can
now be either bit. Discarding d=0 successes is intentional.
An empty F means Q=0.

These bounds are sums over F whose summands at a given
weight depend only on the number of defective centers.
The fraction f_j of j-subsets in F is nondecreasing by
taking prefixes of a random permutation. Therefore the
counts after relaxation are nonnegative combinations of
the counts for thresholds "at least j defective centers",
with coefficients f_j - f_(j-1), starting at f_(-1)=0.
This handles dependence between centers, including clauses
that cross several branches.

The finite enumeration in test_release_fan.py loops over
all binary words, retains the pairs, omits d=0 successes
in the remote rule and checks the minimum fraction 2P/(P+Q)
over all thresholds and nonempty layers. The minima are
6/5, 11/7 and 1 respectively. For an algebraic check of
the remote row, with variable z counting defectives put

    A_j = sum over i>=j of C(3,i) [z(1+z)^2]^i [z^2]^(3-i)
    B_j = sum over i>=j of C(3,i) [z^2(1+z)]^i [z^2]^(3-i).

These are the complete branch sums for d=1 and d=0
excluding the hub. The difference P-Q has polynomial
z^3 A_j - z B_j. Indeed d=1 contributes z times the
difference z(1+z)-z on b,c. At d=0 only c=1,b=0
is counted. All coefficients are nonnegative.

Two branches do not suffice for this remote restriction.
With just the displayed pairs at weight five there are
ten words with b=0 and seven with b=1. No success was
omitted since d=0,b=1 would require at least six ones.
For uniform input a depth unit cannot cover this entropy
loss while holding the outside and weight fixed. This is
a limitation of the specified restriction only.

## 3. Optional improvement for two branches

Under the additional [Public mean](PUBLIC_MEAN.md) transfer
one can earn log2(4/3) > .415 instead of log2(6/5) for
the two-branch hub rule. Use this only in the buffered
phase where that argument applies. There is no change
to the history restriction.

Hold the outside word fixed and give each local word mass
z to its weight, for arbitrary z>0. Put M=1+z and L=2+z.
In the relaxed hub calculation of section 2, each branch
at d=1 has mass z M^2 + z^2, and at d=0 has mass z^2 L,
before imposing F. Imposing F can only increase their
joint defective-hub to good-hub ratio. Indeed the center
bits before imposing F are independent in either product.
Their respective one-bit odds are M^2/z and M. Coupling
with common uniform draws proves the assertion since F
is increasing. The actual good-hub mass can only be lower.
Thus the ratio for two branches including the hub is at
least

    (1+3z+z^2)^2 / (z(2+z)^2) > 2,

since subtracting twice the denominator from the numerator
gives z^4+4z^3+2z^2+(z-1)^2. Hence restricting to d=1
retains at least two thirds of the supporting mass.

In detail, maximize output entropy plus log2(z) times
output mean on this restriction, using normalized masses.
The analogous input quantity is at most the log of the
unrestricted mass. Their difference plus one depth unit
is at least log2(4/3) for every z. This also gives a
redraw preserving the input conditional mean: choose z
so the restricted Gibbs law has that mean, taking limits
at the endpoints. The desired mean lies in range by the
exact layer result, and the mean varies continuously from
minimum to maximum. No tilt or outside word is announced.
Thus changes are bounded by seven with zero expected
weight change, and the public mean report and feasibility
argument applies with unchanged pending statuses. Unlike
the layer rule, individual words may change weight.

## 4. A bound independent of introduction order

Immediately before fixing d defective, consider disjoint
branches off d as above, disjoint except at d. Such a
fixing can leave u_i as a new leaf of v_i next to w_i.
Call a branch direct and persistent here if all three edges
were introduced separately by actual tests of just those
pairs on assigned unlinked labels, and the following hold
from the first of its introductions to the snapshot:

* Its labels including d remain assigned, unlinked and
  unfixed, and introduced edges persist.
* As soon as v_i-w_i is present, w_i is a leaf of v_i.
* Once d-u_i and u_i-v_i are present, setting d=1 leaves
  no other requirement on u_i beyond u_i-v_i.

Here introduction means a pair actually recorded by the
policy. A test consumed by fixing a different tested item
does not introduce a pair. These temporal assumptions are
stronger than just seeing the final graph.

Suppose four such branches exist. Look at the latest of
their twelve introductions. Three branches are already
complete. If the last edge touches d, the hub rule applies.
If it is u_i-v_i, the old leaf w_i blocks v_i by Center
lock. If it is v_i-w_i, the remote rule applies to v_i
via d-u_i-v_i. In every case a restriction consumes the
test instead of adding that edge. Hence at most three
such branches can coexist. The proof works at any snapshot
with these conditions, irrespective of when d is fixed.

In particular R such branch releases across a history need
at least ceil(R/3) distinct hub fixings when counted in
disjoint branch collections per fixing. At a fixing selected
by the three-branch hub rule the gain exceeds .65 bits,
enough for three costs of .151 if charged just once. The
exact two-branch guarantee is only about .263 bits, but
section 3 covers two such costs in the buffered phase. There is
no claim every fixing earns the three-branch gain, or
every later loss can be matched to a distinct release.
Edges inherited from the initial state, temporary constraints
on leaves, shortened clauses and other indirect sources
still prevent an unrestricted count.

Run python -B -m unittest test_release_fan test_center_lock.
The order test explores a relaxation allowing all edge orders
except the three stated blocks. The general temporal argument
does not assume these relaxed orders can all occur.
