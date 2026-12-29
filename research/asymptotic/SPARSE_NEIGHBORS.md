# When a partner has neighbors of low degree

Unreviewed AI-assisted research draft. This refines
[Two originals](TWO_ORIGINALS.md) under its hypotheses. The
asymptotic problem remains open.

## Statement

Use the following public sufficient conditions to replace
the indicated query cost by zero. All other bounds remain
as in Two originals. Each row concerns the entire effective
query. Primes indicate a distinct ordinary group.

| Query | Required root(s) | Neighbors per root |
|---|---|---:|
| fresh position x with unlinked y | y | 1 |
| x | its partner y | 4 |
| x,t or b,t | unlinked t | 2 |
| b,t,u | either unlinked pad | 1 |
| x,b' | partner of b' group | 3 |
| b,b' | both partners | 5 |

The opening row already had zero cost. Here one can always
assign directly on a hit and project the isolated pair on
a miss, still earning .0003 per attempt and creating no
waiting group. Use this rule whenever applicable. Thus an
ordinary charged group must also have failed this check at
birth. For the other rows the condition is evaluated at
the return, not at birth.

Work in the positive clauses on assigned labels after
substituting publicly fixed values, excluding the links
to pending groups priced separately. For a root a select
the indicated number of distinct neighbors v with a
positive pair {a,v}. Each v needs one other label w
as witness common to all its clauses avoiding a, unless
there are no such clauses. Alternatively replace any one
neighbor slot by 17 distinct neighbors each with at most
two witnesses jointly meeting all its clauses avoiding a.
All slots at one root must use disjoint neighbor lists.
Neighbors and witnesses must be unlinked,
not fixed and distinct from every selected root. Witnesses
may be shared or be other counted neighbors. In b,t,u
the other pad can be a neighbor or witness. Choices must
be public. There is no bound here on clauses containing a.

## Exterior mass

Use M=1+z, L=1+M, V=M^2, U=V+L and T,A,B from Two
originals. Reconsider the roots and the union of all
chosen neighbors and witnesses, also including the other
pad in b,t,u. Hold all other assigned values fixed.
These comparisons concern supporting masses before
imposing the public mean. The exterior mass counts z per
defective including the root, omitting selected group
prices.

Fix the other root if present. Given a defective a,
expose the selected neighbors in any order along the
all-defective path. Conditional also on v defective,
a single common witness if needed is defective with probability at
least z/M by monotonicity (or one if already exposed).
Changing v to good is then permitted and divides weight
by z. With no extra clause the change is always allowed.
Thus good mass is at least 1/M times defective mass, and
each conditional defective probability is at most M/L.
All k are defective with probability at most (M/L)^k.
But every assignment with a good forces all k defective,
and flipping a preserves feasibility. Hence the exterior
defective to good odds are at least

    r/s = z L^k / M^k.

For the alternative with two witnesses, expose both as
defective for the comparison only. This event has conditional
probability at least (z/M)^2 by successive conditioning.
Thus each such neighbor contributes a factor at least
1+z/M^2 to the odds multiplier. For z >= 1/16,

    (1+z/M^2)^17 >= 1+17z/M^2 >= 1+1/M = L/M.

Multiply conditional bounds along the neighbor path as
before. Below 1/16 use just r/s=z by monotonicity for
all rows, checked separately. These arguments also cover
a witness that has already been exposed as defective.

The cross-multiplied inequality includes zero masses.
No independence of neighbors or roots is assumed.

## A simpler alternative using leaves

Call a selected neighbor a leaf if every assigned clause
containing it contains the root. As elsewhere we require
the positive pair and an unlinked, unfixed neighbor.
With the root defective the leaf is completely free. Thus
one leaf guarantees exterior odds at least z M/z = M.
Two distinct leaves guarantee at least M^2/z. This holds
also conditional on the other root and permits the other
pad as a leaf under the same conventions as above.

Instead of the neighbor counts in the table, the following
suffice by themselves:

* One leaf at the indicated root for opening, x,t, b,t,
  b,t,u and x,b'.
* Two leaves at y for singleton x, or two at each of y,y'
  for b,b'. Leaves at different roots cannot coincide since
  their required positive pairs would violate the leaf rule.

Use (r,s)=(M,1) or (M^2,z), respectively, on the whole
grid in test_leaves. The same rows and tail arguments
apply, with no increase in polynomial width. These are
sufficient conditions only.

## Comparison rows

As in Two partners use a common hit prediction p and
require 2p J + 2(1-p) K >= I on rows (I,J,K). For one
root test the threshold and the pure defective endpoint,
which generate the cone of allowed masses.

* Opening: (T,U,0) and ((r+s)T,rU+sV,2Ms).
* Singleton x: (A,V,2M) and (rA+sB,(r+s)V,2rM).
  Project the isolated pair on a miss.
* Hold the group's partner fixed in the padded returns.
  The fraction q of exterior mass with all pads good is
  at most s/((r+s) M^e), e the number of additional pads.
  Indeed conditional on the first pad good the other is
  good with probability at most 1/M by monotonicity.
  Check zero and this upper endpoint. At active use
  (A,U-Lq,2Mq) for x and (A,U-Lq,Lq) for b. At forced
  use (B,V,0) for x and (B,V-Mq,Mq) for b.

For the last two rows use the product rule from Two
originals with entries (price,full,miss,projected miss)
equal to (A,U,L,2M) at active and (B,V,M,2z) for a
forced companion. Multiply prices, subtract the product
of misses from the product of full masses for J, and
multiply the chosen miss entries for K.

* For x,b' hold the first partner fixed. Forced x gives
  pure hits. For active x project its remaining pair on
  a miss. Use the second group's active entry or r times
  active plus s times forced. Choose publicly whether to
  project the second pair on a miss.
* For b,b' divide each joint exterior mass by the product
  of weights r per defective root and s per good root.
  By the conditional odds inequalities the result is an
  increasing function of the two bits. Decompose it by
  its positive levels into a nonnegative sum of indicators
  of the five nonempty increasing families. For each
  family sum product rows weighted by the removed factors.
  Use one prediction and one projection choice across
  all five families. Symmetry permits checking just
  neither, second only, or both.

## Verification and scope

Run python -B -m unittest test_sparse_neighbors. The grid
checks a common prediction and projection choice across
each interval of width 1/128 on [-24,4] in log2 odds.
Use the bare odds check through -4 and the neighbor
check starting at -4, including that endpoint in both.
After clearing denominators all outputs expand positively
(nonnegative coefficients), with exponent width at most
16, including the two factors r and two full masses.
By the chord bound of Two originals the factor is at most
exp(256 ln(2)^2/(8*128^2)) < 1.00094. Input sums are
convex in log odds. The endpoint margin 1.001 covers
this and the same power truncation errors as before.
Opening width at most five gives factor below 1.0001,
also covering the .0003 bit gain. On both tails use
equal predictions and full direct assignment as before.
At most 512 exterior labels are redrawn, so the bounded
changes and public mean argument still apply.

These conditions do not force any qualifying neighbors
to exist. A global bound would need to account for the
cost of producing or sustaining the other configurations.
